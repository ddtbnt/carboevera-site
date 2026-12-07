"""Create resumable chapter narration from a CarboEvera URL or UTF-8 file."""
import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


class ChapterPage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_chapter = False
        self.paragraph = None
        self.paragraphs = []
        self.revision = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "article" and attrs.get("id") == "scrollReader":
            self.in_chapter = True
        if self.in_chapter and tag == "p":
            self.paragraph = []
        if tag == "input" and attrs.get("name") == "text_hash":
            self.revision = attrs.get("value")

    def handle_data(self, data):
        if self.paragraph is not None:
            self.paragraph.append(data)

    def handle_endtag(self, tag):
        if self.in_chapter and tag == "p" and self.paragraph is not None:
            paragraph = "".join(self.paragraph).strip()
            if paragraph:
                self.paragraphs.append(paragraph)
            self.paragraph = None
        if tag == "article":
            self.in_chapter = False


def load_source(source):
    url = urlsplit(source)
    if url.scheme == "https" and url.hostname == "carboevera.com":
        request = Request(source, headers={"User-Agent": "Mozilla/5.0 CarboEvera Audio"})
        with urlopen(request, timeout=30) as response:
            effective = urlsplit(response.geturl())
            if effective.scheme != "https" or effective.hostname != "carboevera.com":
                raise ValueError("Chapter URL must stay on carboevera.com")
            page = ChapterPage()
            page.feed(response.read().decode("utf-8"))
        if not page.paragraphs or not re.fullmatch(r"[0-9a-f]{12}", page.revision or ""):
            raise ValueError("Expected the published chapter page with manuscript revision")
        return page.paragraphs, page.revision
    path = Path(source)
    raw = path.read_bytes()
    prose = "\n".join(line for line in raw.decode("utf-8-sig").splitlines()
                      if not re.match(r"^\s*(?:#{1,6}\s|---\s*$)", line))
    return [part.strip() for part in re.split(r"\n\s*\n", prose) if part.strip()], hashlib.sha256(raw).hexdigest()[:12]


def group_paragraphs(paragraphs):
    group = []
    length = 0
    for paragraph in paragraphs:
        if group and length + len(paragraph) > 1800:
            yield "\n\n".join(group)
            group = []
            length = 0
        group.append(paragraph)
        length += len(paragraph) + 2
    if group:
        yield "\n\n".join(group)


def verify_audio(path):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(path),
                    "-f", "null", "-"], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="Published CarboEvera chapter URL, Markdown or text file")
    parser.add_argument("--reference", required=True, type=Path, help="Local voice audio or video")
    parser.add_argument("--model", required=True, type=Path, help="Local XTTS-v2 model folder")
    parser.add_argument("--output-dir", default=Path("audio-output"), type=Path)
    parser.add_argument("--language", choices=("en", "fr"), default="en")
    parser.add_argument("--start", type=float, default=12)
    parser.add_argument("--duration", type=float, default=13)
    parser.add_argument("--speed", type=float, default=0.90)
    args = parser.parse_args()
    paragraphs, revision = load_source(args.source)
    chunks = list(group_paragraphs(paragraphs))
    if not chunks:
        parser.error("Source has no narration text")

    with args.reference.open("rb") as reference:
        reference_hash = hashlib.file_digest(reference, "sha256").hexdigest()
    config = {"revision": revision, "language": args.language, "start": args.start,
              "duration": args.duration, "speed": args.speed,
              "reference_hash": reference_hash}
    key = hashlib.sha256(json.dumps(config, sort_keys=True).encode()).hexdigest()[:12]
    folder = args.output_dir.resolve() / f"{args.language}-{revision}-{key}"
    folder.mkdir(parents=True, exist_ok=True)
    final = folder / f"{args.language}-{revision}.mp3"
    renderer = Path(__file__).with_name("render_chapter.py")
    files = []
    for index, chunk in enumerate(chunks, 1):
        part = folder / f"part-{index:03}.mp3"
        temporary = part.with_suffix(".part.mp3")
        if part.exists():
            verify_audio(part)
            print(f"Using saved part {index}/{len(chunks)}", flush=True)
        else:
            temporary.unlink(missing_ok=True)
            textfile = part.with_suffix(".txt")
            textfile.write_text(chunk, encoding="utf-8")
            print(f"Rendering part {index}/{len(chunks)}", flush=True)
            subprocess.run([sys.executable, str(renderer), str(textfile), str(args.reference),
                            str(args.model), str(temporary), "--language", args.language,
                            "--start", str(args.start), "--duration", str(args.duration),
                            "--speed", str(args.speed)], check=True)
            verify_audio(temporary)
            temporary.replace(part)
        files.append(part)

    if not final.exists():
        playlist = folder / "parts.txt"
        playlist.write_text("".join(f"file '{part.name}'\n" for part in files), encoding="ascii")
        temporary = final.with_suffix(".part.mp3")
        temporary.unlink(missing_ok=True)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-f", "concat",
                        "-safe", "1", "-i", str(playlist), "-c", "copy", "-metadata",
                        "comment=XTTS-v2 license: https://huggingface.co/coqui/XTTS-v2/blob/main/LICENSE.txt",
                        str(temporary)], check=True)
        verify_audio(temporary)
        temporary.replace(final)
    verify_audio(final)
    print(f"Ready for review: {final}", flush=True)


if __name__ == "__main__":
    main()

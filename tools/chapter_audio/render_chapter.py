"""Render an English or French chapter offline using local XTTS-v2 weights."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile
import time
import textwrap


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text", type=Path, help="UTF-8 Markdown or plain text")
    parser.add_argument("reference", type=Path, help="Local audio or video reference")
    parser.add_argument("model", type=Path, help="Folder with config.json, vocab.json and model.pth")
    parser.add_argument("output", type=Path, help="Output MP3")
    parser.add_argument("--language", choices=("en", "fr"), default="en")
    parser.add_argument("--start", type=float, default=0, help="Reference start in seconds")
    parser.add_argument("--duration", type=float, default=13, help="Reference duration in seconds")
    parser.add_argument("--speed", type=float, default=0.90)
    args = parser.parse_args()

    if args.output.suffix.lower() != ".mp3" or args.output.exists():
        parser.error("Choose a new path ending in .mp3")
    if args.start < 0 or args.duration <= 0 or not 0.5 <= args.speed <= 1.5:
        parser.error("Check reference timing and speed")
    source = args.text.read_text(encoding="utf-8-sig")
    prose = "\n".join(line for line in source.splitlines()
                      if not re.match(r"^\s*(?:#{1,6}\s|---\s*$)", line))
    if not prose.strip():
        parser.error("The text file has no prose")
    for filename in ("config.json", "vocab.json", "model.pth"):
        if not (args.model / filename).is_file():
            parser.error(f"Missing {filename} in model folder")

    import numpy as np
    import pysbd
    import soundfile as sf
    import torch
    from TTS.tts.configs.xtts_config import XttsConfig
    from TTS.tts.models.xtts import Xtts

    started = time.monotonic()
    torch.set_num_threads(min(torch.get_num_threads(), 4))
    config = XttsConfig()
    config.load_json(str(args.model / "config.json"))
    model = Xtts.init_from_config(config)
    model.load_checkpoint(config, checkpoint_dir=str(args.model), use_deepspeed=False)
    model.eval()

    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        reference = work / "reference.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-ss", str(args.start), "-i",
                        str(args.reference), "-t", str(args.duration), "-vn", "-ac", "1",
                        "-ar", "24000", str(reference)], check=True)
        wav = work / "narration.wav"
        sentences = pysbd.Segmenter(language=args.language, clean=False).segment(prose)
        chunks = [part for sentence in sentences for part in textwrap.wrap(
            sentence, width=model.tokenizer.char_limits[args.language] - 10)]
        with sf.SoundFile(wav, "w", samplerate=24000, channels=1) as track:
            with torch.inference_mode():
                latent, embedding = model.get_conditioning_latents(audio_path=str(reference))
                for index, chunk in enumerate(chunks):
                    if index:
                        track.write(np.zeros(2400, dtype=np.float32))
                    result = model.inference(chunk, args.language, latent, embedding,
                                             speed=args.speed)
                    track.write(result["wav"])
            seconds = track.frames / track.samplerate
        subprocess.run(["ffmpeg", "-v", "error", "-n", "-i", str(wav),
                        "-c:a", "libmp3lame", "-b:a", "96k", str(args.output)], check=True)

    print(f"{seconds:.1f} seconds of audio in {time.monotonic() - started:.1f} seconds")


if __name__ == "__main__":
    main()

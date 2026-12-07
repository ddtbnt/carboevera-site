# CarboEvera · Tạo audio chương truyện trên Windows

Chạy công cụ trên máy giữ bản thu giọng. Cài Python 3.12 và FFmpeg, rồi chạy PowerShell tại thư mục chứa repository.

## Cài một lần

```powershell
py -3.12 -m venv .venv-audio
& .\.venv-audio\Scripts\python.exe -m pip install torch==2.5.1 torchaudio==2.5.1 --index-url https://download.pytorch.org/whl/cpu
& .\.venv-audio\Scripts\python.exe -m pip install coqui-tts==0.27.5 transformers==4.57.6 six
New-Item -ItemType Directory -Force .\xtts-v2 | Out-Null
foreach ($name in 'config.json', 'vocab.json', 'model.pth', 'LICENSE.txt') {
    curl.exe --fail --location "https://huggingface.co/coqui/XTTS-v2/resolve/main/$name" --output ".\xtts-v2\$name"
    if ($LASTEXITCODE -ne 0) { throw "Tải thất bại: $name" }
}
```

Giữ bản thu và mô hình ngoài các thư mục sẽ commit. Đọc [giấy phép XTTS-v2](https://huggingface.co/coqui/XTTS-v2/blob/main/LICENSE.txt) trước khi phát hành. Giấy phép mặc định giới hạn cả mô hình và audio đầu ra ở mục đích phi thương mại.

## Tạo audio

```powershell
& .\.venv-audio\Scripts\python.exe .\tools\chapter_audio\prepare_audio.py `
  "https://carboevera.com/en/read/before-the-light/#chapter-audio-heading" `
  --reference "D:\CarboEvera-Private\voice.mp4" --model .\xtts-v2 `
  --output-dir "D:\CarboEvera-Private\renders" --start 12 --duration 13
```

Đổi đường dẫn bản thu và thư mục đầu ra cho đúng máy. Cửa sổ 12–25 giây là thiết lập đã dùng cho mẫu Chương 1. Nếu dùng bản thu khác, chọn thời điểm và thời lượng phù hợp.

Thay URL bằng đường dẫn file `.md` hoặc `.txt` UTF-8 nếu muốn tạo từ văn bản. Cách dùng file chạy ngoại tuyến sau khi cài và tải mô hình. Với URL, công cụ chỉ đọc phần truyện trong trang xuất bản, sau đó xử lý bản thu trên máy. Bản mẫu, điều khiển trình phát, chú giải và biểu mẫu góp ý không được đưa vào lời đọc. Dùng `--language fr` khi thử tiếng Pháp. XTTS-v2 chưa hỗ trợ đầu ra tiếng Việt.

Công cụ lưu MP3 đã xác minh theo từng phần. Nếu bị ngắt, chạy lại đúng lệnh để tiếp tục. Khi xong sẽ in đường dẫn MP3 đã ghép. Nghe kiểm tra đoạn đầu, đoạn cuối, các điểm nối và tên riêng trước khi phát hành.

## Đưa lên web

- Với Chương 1 tiếng Anh, ưu tiên đầu vào URL. Tên MP3 được tạo theo mã bản thảo trên trang. Tên cho ấn bản hiện tại là `en-2e97fb25cb83.mp3`.
- Chép MP3 thành phẩm vào `site/audio/before-the-light/` trong repo `ddtbnt/carboevera-site`, rồi đưa lên qua quy trình PR và Pages. Trình phát Chương 1 tự chọn bản đầy đủ khi tên MP3 khớp mã bản thảo hiện hành.
- Nếu tạo từ text tự dán, tên file dùng mã của chính text đó. Đối chiếu nội dung với ấn bản hiện hành trước khi gắn MP3 vào trang. Với chương mới, cấu hình trình phát và thư mục trang tương ứng.
- Kiểm tra trang công khai có nút **Listen to Chapter 1** và MP3 trả về đúng thời lượng.

## Khi giao việc cho AI

Cho AI quyền chạy lệnh trong repo trên máy Windows, cung cấp URL hoặc file nguồn và đường dẫn cục bộ tới bản thu. Yêu cầu chạy `prepare_audio.py`, chờ MP3 ghép hoàn tất và báo đường dẫn để nghe duyệt. Chỉ đưa MP3 thành phẩm vào PR sau khi bạn duyệt. Bản thu gốc và mô hình ở lại trên máy.

# YouTube Music Downloader

Tool tự động tải nhạc MP3 từ YouTube với các tính năng:

## ✨ Tính năng

- 🎵 Tải nhạc từ YouTube và tự động chuyển đổi sang MP3
- 📁 Tổ chức theo thể loại (Nhac_Remix, Nhac_Tre, Dam_Vinh_Hung, Nhac_Do, Nhac_Bolero)
- 💾 Giới hạn dung lượng 600MB mỗi thể loại
- 🚀 Sử dụng Deno để giải quyết JavaScript challenges của YouTube
- ⏭️ Tự động bỏ qua video lỗi và tiếp tục tải

## 📋 Yêu cầu

- Python 3.7+
- FFmpeg
- Deno (JavaScript runtime)
- yt-dlp

## 🚀 Cài đặt

1. Cài đặt các dependencies:
```bash
pip install -r requirements.txt
```

2. Tải FFmpeg và đặt vào thư mục project

3. Tải Deno (script sẽ tự động tải nếu chưa có)

4. Chuẩn bị file `cookies.txt` từ trình duyệt (tùy chọn)

## 💻 Sử dụng

Chạy script:
```bash
python download_music.py
```

Hoặc sử dụng file batch:
```bash
run_downloader.bat
```

## 📁 Cấu trúc thư mục

```
Nhac/
├── download_music.py       # Script chính
├── requirements.txt        # Python dependencies
├── run_downloader.bat     # File batch để chạy
├── cookies.txt            # Cookies từ trình duyệt (tùy chọn)
├── ffmpeg.exe             # FFmpeg binary
├── deno.exe               # Deno runtime
├── Nhac_Remix/            # Thư mục nhạc Remix
├── Nhac_Tre/              # Thư mục nhạc trẻ
├── Dam_Vinh_Hung/         # Thư mục Đàm Vĩnh Hưng
├── Nhac_Do/               # Thư mục nhạc đỏ
└── Nhac_Bolero/           # Thư mục nhạc Bolero
```

## ⚙️ Cấu hình

Chỉnh sửa file `download_music.py` để thay đổi:
- Từ khóa tìm kiếm cho mỗi thể loại
- Giới hạn dung lượng (mặc định 600MB/thể loại)
- Số lượng video tải tối đa

## 🔧 Troubleshooting

### Lỗi "Signature solving failed"
- Đảm bảo đã cài Deno
- Thêm option `--remote-components ejs:github` (script đã tự động thêm)

### Video "Only images available"
- Một số video YouTube chỉ có hình ảnh tĩnh, không có audio track
- Script sẽ tự động bỏ qua và tiếp tục

## 📝 Ghi chú

- File nhạc MP3 không được đẩy lên Git (đã thêm vào .gitignore)
- Cần cookies.txt để tránh bị YouTube block
- Script tự động kiểm tra dung lượng và dừng khi đạt giới hạn

## 📄 License

MIT License

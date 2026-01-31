import os
import shutil
import yt_dlp

# Cấu hình các thể loại và từ khóa tìm kiếm
GENRES = {
    # ytsearch200: Tìm 200 kết quả đầu tiên cho mỗi từ khóa
    "Nhac_Remix": "ytsearch200:nhạc remix sung cực căng hay nhất 2024 2025 nonstop",
    "Nhac_Tre": "ytsearch200:nhạc trẻ hot tiktok hiện nay 2025",
    "Dam_Vinh_Hung": "ytsearch200:Đàm Vĩnh Hưng những bài hát hay nhất tuyển chọn",
    "Nhac_Do": "ytsearch200:nhạc đỏ cách mạng hào hùng tuyển chọn hay nhất",
    "Nhac_Bolero": "ytsearch200:nhạc bolero trữ tình hay nhất tuyển chọn 2025"
}

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Đường dẫn file ffmpeg.exe (đã tải về để cùng thư mục)
FFMPEG_PATH = os.path.join(BASE_DIR, 'ffmpeg.exe')

# Giới hạn dung lượng mỗi thể loại (600MB = 600 * 1024 * 1024 bytes)
MAX_SIZE_PER_GENRE = 600 * 1024 * 1024  # 600MB

def get_folder_size(folder_path):
    """Tính tổng dung lượng của thư mục (MB)"""
    total_size = 0
    if os.path.exists(folder_path):
        for dirpath, dirnames, filenames in os.walk(folder_path):
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                if os.path.exists(filepath):
                    total_size += os.path.getsize(filepath)
    return total_size

def download_genre(folder_name, search_query):
    genre_path = os.path.join(BASE_DIR, folder_name)
    if not os.path.exists(genre_path):
        os.makedirs(genre_path)
    
    print(f"\nDang xu ly the loai: {folder_name}...")
    
    # Kiểm tra dung lượng hiện tại trước khi bắt đầu
    current_size = get_folder_size(genre_path)
    size_mb = current_size / (1024 * 1024)
    print(f"   Dung luong hien tai: {size_mb:.1f}MB / 600MB")
    
    if current_size >= MAX_SIZE_PER_GENRE:
        print(f"-> Da dat gioi han 600MB. Bo qua {folder_name}...")
        return
    
    # Biến để theo dõi trạng thái
    class DownloadState:
        should_stop = False
        last_check_size = 0
        current_file = None
    
    state = DownloadState()
    
    # Hook để kiểm tra dung lượng TRONG KHI tải
    def progress_hook(d):
        # Kiểm tra mỗi 5MB đã tải
        if d['status'] == 'downloading':
            downloaded = d.get('downloaded_bytes', 0)
            
            # Kiểm tra định kỳ mỗi 5MB
            if downloaded > 0 and downloaded % (5 * 1024 * 1024) < 100000:
                current_size = get_folder_size(genre_path)
                
                if current_size >= MAX_SIZE_PER_GENRE:
                    size_mb = current_size / (1024 * 1024)
                    print(f"\n-> Da dat {size_mb:.1f}MB cho {folder_name}! Dung lai...")
                    state.should_stop = True
                    raise yt_dlp.utils.DownloadError("REACHED_SIZE_LIMIT")
        
        # Kiểm tra SAU KHI tải xong mỗi file
        elif d['status'] == 'finished':
            current_size = get_folder_size(genre_path)
            size_mb = current_size / (1024 * 1024)
            print(f"   Tong: {size_mb:.1f}MB / 600MB")
            
            # Nếu đã vượt quá giới hạn, đánh dấu dừng
            if current_size >= MAX_SIZE_PER_GENRE:
                state.should_stop = True
                print(f"\n-> Da dat gioi han 600MB! Dung lai...")
                raise yt_dlp.utils.DownloadError("REACHED_SIZE_LIMIT")
    
    # Custom match filter để kết hợp cả size limit và video filter
    def custom_match_filter(info):
        # Kiểm tra dung lượng TRƯỚC KHI bắt đầu tải video mới
        current_size = get_folder_size(genre_path)
        if current_size >= MAX_SIZE_PER_GENRE or state.should_stop:
            state.should_stop = True
            return "Size limit reached - 600MB"
        # Bỏ qua livestream và video quá ngắn
        if info.get('is_live'):
            return "Livestream - skipped"
        if info.get('duration', 0) < 30:
            return "Video too short - skipped"
        return None
    
    # Cấu hình ép buộc tải MP3
    ydl_opts = {
        'format': 'bestaudio[ext=m4a]/bestaudio[ext=webm]/bestaudio/best',  # Chọn audio tốt nhất
        'outtmpl': f'{genre_path}/%(title)s.%(ext)s',
        # Chỉ định đường dẫn ffmpeg rõ ràng
        'ffmpeg_location': BASE_DIR,
        # SỬ DỤNG cookies để bypass bot detection
        'cookiefile': os.path.join(BASE_DIR, 'cookies.txt'),
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'ignoreerrors': True,  # Bỏ qua lỗi và tiếp tục tải video khác
        'quiet': False,
        'no_warnings': False,
        'nocheckcertificate': True,  # Bỏ qua lỗi SSL
        'progress_hooks': [progress_hook],
        # Giới hạn số lượng video tải để tránh tải mãi
        'playlistend': 100,  # Chỉ tải tối đa 100 video đầu tiên
        # Thêm option để dừng nhanh hơn
        'break_on_reject': True,
        'match_filter': custom_match_filter,  # Sử dụng custom filter
        # Retry khi gặp lỗi
        'retries': 3,
        'fragment_retries': 3,
        # Bỏ qua video không có audio hoặc chỉ có ảnh
        'skip_unavailable_fragments': True,
        # Cho phép tải EJS components từ GitHub để giải quyết JS challenges
        'remote_components': ['ejs:github'],
        # Cấu hình YouTube client - không dùng cookies với ios
        'extractor_args': {
            'youtube': {
                'player_client': ['web'],  # Chỉ dùng web client
                'skip': ['hls', 'dash'],  # Bỏ qua các format streaming
            }
        },
    }
    
    # Thêm đường dẫn deno vào PATH nếu có
    deno_path = os.path.join(BASE_DIR, 'deno.exe')
    if os.path.exists(deno_path):
        os.environ['PATH'] = BASE_DIR + os.pathsep + os.environ.get('PATH', '')

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([search_query])
    except Exception as e:
        if "REACHED_SIZE_LIMIT" not in str(e) and "Size limit reached" not in str(e):
            print(f"Loi: {e}")
        else:
            final_size = get_folder_size(genre_path) / (1024 * 1024)
            print(f"-> Hoan thanh {folder_name}: {final_size:.1f}MB")

def main():
    print("--- Tool Tai Nhac Full MP3 (Da fix loi) ---")
    print(f"Kiem tra FFmpeg: {FFMPEG_PATH}")
    
    if os.path.exists(FFMPEG_PATH):
        print("-> OK: Da tim thay FFmpeg. Se chuyen doi sang MP3.")
    else:
        print("-> CANH BAO: Khong thay file ffmpeg.exe! Vui long doi tool tai xong.")

    print("---------------------------------------------")
    
    for i, (folder, query) in enumerate(GENRES.items(), 1):
        print(f"[{i}/{len(GENRES)}] Dang tai danh sach: {folder}")
        download_genre(folder, query)
        
    print("\n--- Hoan tat! ---")

if __name__ == "__main__":
    main()

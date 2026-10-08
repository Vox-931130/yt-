import shutil
from pathlib import Path
from urllib.parse import urlparse
from yt_dlp import YoutubeDL

# =========================
# Configuration
# =========================
OUTPUT_DIR = Path(r"C:\AI\05_Yt_to_mp3\music_storage") #更改為mp3檔案存放位置
ARCHIVE_FILE = OUTPUT_DIR / "download_archive.txt"

AUDIO_FORMAT = "mp3"
AUDIO_QUALITY = "192"

# 請確保這個資料夾路徑正確對應到你的 bin 資料夾
FFMPEG_PATH = r"C:\AI\05_Yt_to_mp3\ffmpeg-master-latest-win64-gpl-shared\bin" #更改為ffmpeg解壓縮檔案存放位置

# =========================
# Utility Functions
# =========================

def check_dependencies():
    """直接回傳 True，改由 yt-dlp 的 ffmpeg_location 指定路徑"""
    return True

def validate_url(url):
    """基本網址驗證"""
    try:
        parsed = urlparse(url)
        return parsed.scheme in ("http", "https") and bool(parsed.netloc)
    except Exception:
        return False

# =========================
# Download Function
# =========================

def download_mp3(url):
    """下載音訊並轉檔為 MP3"""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    ydl_opts = {
        "format": "bestaudio/best",
        "ffmpeg_location": FFMPEG_PATH,  # 直接指定 FFmpeg 路徑
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": AUDIO_FORMAT,
            "preferredquality": AUDIO_QUALITY,
        }],
        "outtmpl": str(OUTPUT_DIR / "%(title)s.%(ext)s"),
        "noplaylist": True,
        "download_archive": str(ARCHIVE_FILE),
    }

    print(f"\n[準備中] 網址：{url}")
    print(f"[輸出目錄] {OUTPUT_DIR}")
    print("-" * 50)

    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("-" * 50)
        print("【完成】任務成功。")
        return True
    except Exception as e:
        print("-" * 50)
        print(f"【失敗】錯誤訊息：{e}")
        return False

# =========================
# Main
# =========================

def main():
    print("=" * 50)
    print(" YouTube MP3 Downloader (Continuous Mode) ")
    print(" 提示：隨時可以按下 Ctrl + C 結束程式 ")
    print("=" * 50)

    if not check_dependencies():
        input("\n按 Enter 鍵結束程式...")
        return

    # 使用無窮迴圈讓你可以一直下載
    while True:
        print("\n" + "=" * 30)
        target_url = input("請輸入 YouTube 網址 (或直接按 Enter 重新輸入)：").strip()

        if not target_url:
            print("【提示】未輸入網址，請重新輸入。")
            continue

        if not validate_url(target_url):
            print("【錯誤】網址格式無效，請檢查後重新輸入。")
            continue

        # 執行下載
        download_mp3(target_url)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n【程式已安全關閉】再見！")

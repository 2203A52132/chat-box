import yt_dlp

url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

ydl_opts = {}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(url, download=False)

    print("Title:", info.get("title"))
    print("Channel:", info.get("channel"))
    print("Views:", info.get("view_count"))
    print("Duration:", info.get("duration"))
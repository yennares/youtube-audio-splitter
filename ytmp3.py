import yt_dlp

def download_youtube_audio(youtube_url):
    output_template = "%(title)s.%(ext)s"  # Save as video title
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': output_template,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([youtube_url])

# Example usage
youtube_url = input("Enter YouTube video URL: ")
download_youtube_audio(youtube_url)

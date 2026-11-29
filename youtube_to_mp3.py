import os
import yt_dlp

MP3_DIR = os.path.join('data', 'mp3')

def download_audio(url, progress_hook=None):
    """Downloads a single YouTube video or entire playlist as tagged MP3s."""
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(MP3_DIR, '%(title)s.%(ext)s'),
        'restrictfilenames': True,  # Removes characters that break MP3 players
        'writethumbnail': True,     # Embeds album art for iPods
        'postprocessors': [
            {
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            },
            {'key': 'FFmpegMetadata'},  # Adds Title/Artist ID3 tags
            {'key': 'EmbedThumbnail'},
        ],
        'ignoreerrors': True,  # Skips deleted/private videos in a playlist
    }
    if progress_hook:
        ydl_opts['progress_hooks'] = [progress_hook]

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        # Handle both playlists and single videos
        entries = info['entries'] if 'entries' in info else [info]
        downloaded_files = []
        for entry in entries:
            if entry:
                filename = ydl.prepare_filename(entry)
                mp3_filename = os.path.splitext(os.path.basename(filename))[0] + '.mp3'
                downloaded_files.append(mp3_filename)
        return downloaded_files

# adding 'noplaylist' safeguard to youtube_to_mp3.py 
# so pasting a single song URL that contain a &list=RD... 
# radio mix doesn't queue a download of 300+ songs as presented in test case 1.

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(MP3_DIR, '%(title)s.%(ext)s'),
        'restrictfilenames': True,
        'noplaylist': 'playlist?' not in url,  # Downloads single track unless URL is an explicit playlist
        'writethumbnail': True,
        'postprocessors': [
            {
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            },
            {'key': 'FFmpegMetadata'},
            {'key': 'EmbedThumbnail'},
        ],
        'ignoreerrors': True,
    }

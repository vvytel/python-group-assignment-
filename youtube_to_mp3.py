# youtube_to_mp3.py: downloads YouTube videos or playlists as MP3 files. The
# real work is done by the yt-dlp library (downloading) and FFmpeg (converting).

# os builds file paths that work on any operating system.
import os
# yt_dlp is the external library that fetches audio from YouTube.
import yt_dlp
# imageio_ffmpeg supplies a bundled FFmpeg program, used to convert the audio to MP3.
import imageio_ffmpeg

# Folder where downloaded MP3s are saved: data/mp3 (relative to the folder you run from).
MP3_DIR = os.path.join('data', 'mp3')


# BLOCK: download_audio(url) downloads one YouTube video, or a whole playlist,
# converts each to a 192 kbps MP3 with tags and cover art, and returns the MP3 filenames.
def download_audio(url, progress_hook=None):
    """Downloads a single YouTube video or entire playlist as tagged MP3s."""
    # BLOCK: ydl_opts is the settings dictionary passed to yt-dlp. Each key is one setting.
    ydl_opts = {
        # Ask YouTube for the best available audio-only stream.
        'format': 'bestaudio/best',
        # Where to save: data/mp3/<video title>.<extension>.
        'outtmpl': os.path.join(MP3_DIR, '%(title)s.%(ext)s'),
        # Replace characters that break file names or MP3 players with safe ones.
        'restrictfilenames': True,  # Removes characters that break MP3 players
        # Treat the link as a single video unless it contains "playlist?" (an explicit playlist link).
        'noplaylist': 'playlist?' not in url,  # Downloads single track unless URL is an explicit playlist
        # Also download the video's thumbnail image so it can be used as cover art.
        'writethumbnail': True,     # Embeds album art for iPods
        # Turn off SSL certificate checking. This makes downloads less secure, and was
        # added for macOS compatibility.
        'nocheckcertificate': True,
        # Tell yt-dlp where the bundled FFmpeg program is.
        'ffmpeg_location': imageio_ffmpeg.get_ffmpeg_exe(),
        # Steps that run after the download, in order.
        'postprocessors': [
            # Step 1: convert the downloaded audio to MP3 at 192 kbps.
            {
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            },
            # Step 2: write the title and other tags into the MP3.
            {'key': 'FFmpegMetadata'},  # Adds Title/Artist ID3 tags
            # Step 3: embed the thumbnail into the MP3 as cover art.
            {'key': 'EmbedThumbnail'},
        ],
        # If one video in a playlist fails (deleted, private), skip it and keep going.
        'ignoreerrors': True,  # Skips deleted/private videos in a playlist
    }
    # If a progress callback was passed in, add it so the caller can track download progress.
    if progress_hook:
        ydl_opts['progress_hooks'] = [progress_hook]

    # Create the yt-dlp downloader with these settings. "with" closes it cleanly when done.
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        # Download the link. info holds the details (title, entries, etc.) of what was downloaded.
        info = ydl.extract_info(url, download=True)
        # Handle both playlists and single videos
        # A playlist has an 'entries' list of videos. A single video is wrapped in a list
        # so the loop below works the same way for both.
        entries = info['entries'] if 'entries' in info else [info]
        # Will hold the MP3 filenames as they are produced.
        downloaded_files = []
        # Go through each video that was downloaded.
        for entry in entries:
            # Skip entries that are empty (for example, a video that failed and was ignored).
            if entry:
                # The filename yt-dlp saved the file under, e.g. "data/mp3/Song.webm".
                filename = ydl.prepare_filename(entry)
                # Keep just the name, swap the extension to .mp3, and store it.
                # Only the filename is kept, not the folder, because playlist_manager adds the folder.
                mp3_filename = os.path.splitext(os.path.basename(filename))[0] + '.mp3'
                downloaded_files.append(mp3_filename)
        # Give the list of MP3 filenames back to main.py.
        return downloaded_files

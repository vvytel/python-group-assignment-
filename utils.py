import os

def ensure_directories():
    for directory in ['data', 'data/playlists', 'data/mp3']:
        os.makedirs(directory, exist_ok=True)

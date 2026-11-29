import os

PLAYLIST_DIR = os.path.join('data', 'playlists')

def create_playlist(name):
    path = os.path.join(PLAYLIST_DIR, f'{name}.m3u')
    if os.path.exists(path):
        raise FileExistsError(f"Playlist '{name}' already exists.")
    with open(path, 'w', encoding='utf-8') as f:
        f.write('#EXTM3U\n')
    return path

def list_playlists():
    if not os.path.exists(PLAYLIST_DIR):
        return []
    return [f[:-4] for f in os.listdir(PLAYLIST_DIR) if f.endswith('.m3u')]

def get_playlist_tracks(name):
    path = os.path.join(PLAYLIST_DIR, f'{name}.m3u')
    if not os.path.exists(path):
        raise FileNotFoundError(f"Playlist '{name}' does not exist.")
    with open(path, 'r', encoding='utf-8') as f:
        return [line.strip() for line in f if line.strip() and not line.startswith('#')]

def add_to_playlist(name, mp3_filename):
    path = os.path.join(PLAYLIST_DIR, f'{name}.m3u')
    if not os.path.exists(path):
        raise FileNotFoundError(f"Playlist '{name}' does not exist.")
    # Stores relative path so copying 'data/' to an MP3 player works out of the box
    entry = f"../mp3/{mp3_filename}"
    tracks = get_playlist_tracks(name)
    if entry not in tracks:
        with open(path, 'a', encoding='utf-8') as f:
            f.write(entry + '\n')

def remove_from_playlist(name, mp3_filename):
    path = os.path.join(PLAYLIST_DIR, f'{name}.m3u')
    tracks = get_playlist_tracks(name)
    target = f"../mp3/{mp3_filename}"
    updated = [t for t in tracks if t != target and t != mp3_filename]
    with open(path, 'w', encoding='utf-8') as f:
        f.write('#EXTM3U\n')
        for track in updated:
            f.write(track + '\n')

def delete_playlist(name):
    path = os.path.join(PLAYLIST_DIR, f'{name}.m3u')
    if os.path.exists(path):
        os.remove(path)
    else:
        raise FileNotFoundError(f"Playlist '{name}' does not exist.")

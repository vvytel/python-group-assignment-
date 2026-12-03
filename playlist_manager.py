# playlist_manager.py: creates, reads and edits playlists. A playlist is a plain
# text file (.m3u) in data/playlists/ that lists the MP3 files it contains.

# os builds file paths and checks whether files exist.
import os

# Folder where playlist files are stored: data/playlists (relative to the folder you run from).
PLAYLIST_DIR = os.path.join('data', 'playlists')

# BLOCK: create_playlist makes a new playlist file that holds only the header line.
def create_playlist(name):
    # Full path to the playlist, e.g. data/playlists/dance.m3u.
    path = os.path.join(PLAYLIST_DIR, f'{name}.m3u')
    # Refuse to overwrite a playlist that already exists.
    if os.path.exists(path):
        raise FileExistsError(f"Playlist '{name}' already exists.")
    # Create the file and write the M3U header line, which marks it as a valid M3U playlist.
    with open(path, 'w', encoding='utf-8') as f:
        f.write('#EXTM3U\n')
    # Give back the path of the new file.
    return path

# BLOCK: list_playlists returns the names of all playlists (file names without ".m3u").
def list_playlists():
    # If the playlists folder doesn't exist yet, there are no playlists.
    if not os.path.exists(PLAYLIST_DIR):
        return []
    # Look at every file in the folder, keep the .m3u ones, and drop the 4-character ".m3u" ending.
    return [f[:-4] for f in os.listdir(PLAYLIST_DIR) if f.endswith('.m3u')]

# BLOCK: get_playlist_tracks reads a playlist and returns its track lines as a list.
def get_playlist_tracks(name):
    # Full path to the playlist file.
    path = os.path.join(PLAYLIST_DIR, f'{name}.m3u')
    # Stop with an error if the playlist doesn't exist.
    if not os.path.exists(path):
        raise FileNotFoundError(f"Playlist '{name}' does not exist.")
    # Open the file and read it line by line.
    with open(path, 'r', encoding='utf-8') as f:
        # Keep each line with its spaces and newline removed, but skip blank lines
        # and lines starting with "#" (the header and any comments).
        return [line.strip() for line in f if line.strip() and not line.startswith('#')]

# BLOCK: add_to_playlist appends one MP3 to the end of a playlist, unless it is already there.
def add_to_playlist(name, mp3_filename):
    # Full path to the playlist file.
    path = os.path.join(PLAYLIST_DIR, f'{name}.m3u')
    # Stop with an error if the playlist doesn't exist.
    if not os.path.exists(path):
        raise FileNotFoundError(f"Playlist '{name}' does not exist.")
    # Stores relative path so copying 'data/' to an MP3 player works out of the box
    # "../mp3/" goes up one folder from playlists/ and into mp3/, so the path still works after data/ is copied.
    entry = f"../mp3/{mp3_filename}"
    # Read the tracks already in the playlist so we don't add duplicates.
    tracks = get_playlist_tracks(name)
    # Only write the track if it isn't already listed.
    if entry not in tracks:
        # Open the file in append mode ('a') so the new track goes on the end.
        with open(path, 'a', encoding='utf-8') as f:
            f.write(entry + '\n')

# BLOCK: remove_from_playlist deletes one track from a playlist and rewrites the file.
def remove_from_playlist(name, mp3_filename):
    # Full path to the playlist file.
    path = os.path.join(PLAYLIST_DIR, f'{name}.m3u')
    # Read the current tracks.
    tracks = get_playlist_tracks(name)
    # The stored form of the track, e.g. "../mp3/Song.mp3".
    target = f"../mp3/{mp3_filename}"
    # Keep every track except the target. It accepts either the full stored form or the bare filename.
    updated = [t for t in tracks if t != target and t != mp3_filename]
    # Rewrite the file ('w' replaces everything), starting again with the header line.
    with open(path, 'w', encoding='utf-8') as f:
        f.write('#EXTM3U\n')
        # Write back each remaining track on its own line.
        for track in updated:
            f.write(track + '\n')

# BLOCK: delete_playlist removes a playlist file. The MP3 files it pointed to are not touched.
def delete_playlist(name):
    # Full path to the playlist file.
    path = os.path.join(PLAYLIST_DIR, f'{name}.m3u')
    # Delete the file if it exists.
    if os.path.exists(path):
        os.remove(path)
    # Otherwise report that there was nothing to delete.
    else:
        raise FileNotFoundError(f"Playlist '{name}' does not exist.")

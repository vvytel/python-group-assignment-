# utils.py: small helper functions shared by the rest of the program.

# os lets us create folders on disk.
import os

# BLOCK: ensure_directories creates the folders the program stores files in.
# Nothing is deleted, and folders that already exist are left alone.
def ensure_directories():
    # Go through the three folders the program needs: the data folder, the playlists folder and the MP3 folder.
    for directory in ['data', 'data/playlists', 'data/mp3']:
        # makedirs creates the folder (and any missing parent), and exist_ok=True
        # means no error is raised if it's already there.
        os.makedirs(directory, exist_ok=True)

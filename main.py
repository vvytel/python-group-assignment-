# main.py: the command-line entry point. It reads the command you type after
# "python main.py", then runs the matching function from the other modules.

# sys gives us sys.argv, the list of words typed on the command line.
import sys
# utils creates the data/ folders the program needs.
import utils
# youtube_to_mp3 downloads YouTube audio and converts it to MP3.
import youtube_to_mp3
# playlist_manager creates, reads and edits the .m3u playlist files.
import playlist_manager

# BLOCK: main() runs the whole program. It is called at the bottom of this file.
def main():
    # Make sure data/, data/playlists/ and data/mp3/ exist before doing anything.
    utils.ensure_directories()

    # If no command was typed (sys.argv has only the script name), show the
    # list of commands and exit with error code 1.
    if len(sys.argv) < 2:
        print("Commands: create, list, view, add, remove, delete, download")
        sys.exit(1)

    # sys.argv[0] is "main.py" and sys.argv[1] is the command word, e.g. "create".
    command = sys.argv[1]

    # BLOCK: the if/elif chain below picks one action based on the command word.
    # Everything is inside try so that a mistake prints a message instead of crashing.
    try:
        # "create <name>": make a new, empty playlist.
        if command == 'create':
            playlist_manager.create_playlist(sys.argv[2])
            print(f"Created playlist '{sys.argv[2]}'.")

        # "list": print the names of all saved playlists.
        elif command == 'list':
            playlists = playlist_manager.list_playlists()
            print("Playlists:", playlists if playlists else "None found.")

        # "view <name>": print every track stored in that playlist.
        elif command == 'view':
            tracks = playlist_manager.get_playlist_tracks(sys.argv[2])
            print(f"Tracks in '{sys.argv[2]}':")
            for t in tracks:
                print(" -", t)

        # "add <name> <file.mp3>": add an MP3 that is already in data/mp3/ to a playlist.
        elif command == 'add':
            playlist_manager.add_to_playlist(sys.argv[2], sys.argv[3])
            print(f"Added '{sys.argv[3]}' to '{sys.argv[2]}'.")

        # "remove <name> <file.mp3>": take one track out of a playlist. The MP3 file itself stays.
        elif command == 'remove':
            playlist_manager.remove_from_playlist(sys.argv[2], sys.argv[3])
            print(f"Removed '{sys.argv[3]}' from '{sys.argv[2]}'.")

        # "delete <name>": delete the whole playlist file. The MP3 files stay.
        elif command == 'delete':
            playlist_manager.delete_playlist(sys.argv[2])
            print(f"Deleted playlist '{sys.argv[2]}'.")

        # "download <url> [playlist]": download YouTube audio as MP3, and add the
        # results to a playlist if one was named.
        elif command == 'download':
            # The YouTube link is the third word typed.
            url = sys.argv[2]
            # The optional playlist name is the fourth word. None if it wasn't typed.
            target_playlist = sys.argv[3] if len(sys.argv) > 3 else None

            print("Downloading and converting to MP3...")
            # Hand the link to youtube_to_mp3, which returns the list of MP3 filenames.
            files = youtube_to_mp3.download_audio(url)
            print(f"Downloaded {len(files)} file(s):", files)

            # If a playlist name was given, add every downloaded file to it.
            if target_playlist:
                # Create the playlist first if it doesn't exist yet.
                if target_playlist not in playlist_manager.list_playlists():
                    playlist_manager.create_playlist(target_playlist)
                # Add each new MP3 to the playlist, one at a time.
                for f in files:
                    playlist_manager.add_to_playlist(target_playlist, f)
                print(f"Added all tracks to '{target_playlist}'.")

        # Any word that isn't one of the commands above.
        else:
            print("Unknown command.")

    # IndexError happens when a command is missing a word, e.g. "add dance" with no filename.
    except IndexError:
        print("Missing arguments for that command.")
    # Any other error (missing playlist, failed download, etc.) prints its message.
    except Exception as e:
        print(f"Error: {e}")

# Run main() only when this file is started directly (python main.py ...),
# not when another file imports it.
if __name__ == "__main__":
    main()

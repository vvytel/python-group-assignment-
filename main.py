import sys
import utils
import youtube_to_mp3
import playlist_manager

def main():
    utils.ensure_directories()

    if len(sys.argv) < 2:
        print("Commands: create, list, view, add, remove, delete, download")
        sys.exit(1)

    command = sys.argv[1]

    try:
        if command == 'create':
            playlist_manager.create_playlist(sys.argv[2])
            print(f"Created playlist '{sys.argv[2]}'.")

        elif command == 'list':
            playlists = playlist_manager.list_playlists()
            print("Playlists:", playlists if playlists else "None found.")

        elif command == 'view':
            tracks = playlist_manager.get_playlist_tracks(sys.argv[2])
            print(f"Tracks in '{sys.argv[2]}':")
            for t in tracks:
                print(" -", t)

        elif command == 'add':
            playlist_manager.add_to_playlist(sys.argv[2], sys.argv[3])
            print(f"Added '{sys.argv[3]}' to '{sys.argv[2]}'.")

        elif command == 'remove':
            playlist_manager.remove_from_playlist(sys.argv[2], sys.argv[3])
            print(f"Removed '{sys.argv[3]}' from '{sys.argv[2]}'.")

        elif command == 'delete':
            playlist_manager.delete_playlist(sys.argv[2])
            print(f"Deleted playlist '{sys.argv[2]}'.")

        elif command == 'download':
            url = sys.argv[2]
            target_playlist = sys.argv[3] if len(sys.argv) > 3 else None

            print("Downloading and converting to MP3...")
            files = youtube_to_mp3.download_audio(url)
            print(f"Downloaded {len(files)} file(s):", files)

            if target_playlist:
                if target_playlist not in playlist_manager.list_playlists():
                    playlist_manager.create_playlist(target_playlist)
                for f in files:
                    playlist_manager.add_to_playlist(target_playlist, f)
                print(f"Added all tracks to '{target_playlist}'.")

        else:
            print("Unknown command.")

    except IndexError:
        print("Missing arguments for that command.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()

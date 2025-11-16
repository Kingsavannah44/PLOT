import pygame.mixer
import os
import time


def display_help():
    """
   
    print("\n-------------------------------------------------")
    print("Welcome to the Python MP3 Player!")
    print("Available commands:")
    print("  'p' or 'pause'    -> Pause the current song")
    print("  'u' or 'unpause'  -> Unpause the song")
    print("  's' or 'stop'     -> Stop the song and quit the player")
    print("  'v' or 'volume'   -> Change the volume (e.g., 'v 0.5' for 50%)")
    print("  'q' or 'quit'     -> Quit the application")
    print("-------------------------------------------------")

# The main function to run the MP3 player.
def main():
    """
    Initializes the mixer, loads the song, and enters a command loop.
    """
    # Initialize the pygame mixer. The default settings are usually sufficient.
    pygame.mixer.init()

    # The name of the MP3 file you want to play.
    # Make sure this file is in the same directory as the script.
    # Replace 'song.mp3' with the actual name of your file.
    song_file = "song.mp3"

    # Check if the song file exists before trying to load it.
    if not os.path.exists(song_file):
        print(f"Error: The file '{song_file}' was not found.")
        return

    # Load the song into the mixer.
    try:
        pygame.mixer.music.load(song_file)
        print(f"Loaded '{song_file}' successfully.")
    except pygame.error as e:
        print(f"Error loading song: {e}")
        return

    # Start playing the loaded song.
    pygame.mixer.music.play()
    print("Now playing...")
    
    # Set the initial volume to a default value (e.g., 0.7 or 70%).
    # The volume can be a float between 0.0 and 1.0.
    pygame.mixer.music.set_volume(0.7)
    print(f"Volume is set to 70%. Use 'v' to change it.")

    # Display the list of commands for the user.
    display_help()

    # Main loop to listen for user input.
    while True:
        try:
            # Get user input.
            command = input("Enter a command: ").strip().lower()

            # Handle the commands.
            if command == 'p' or command == 'pause':
                # Pause the music.
                pygame.mixer.music.pause()
                print("Song paused.")
            elif command == 'u' or command == 'unpause':
                # Unpause the music.
                pygame.mixer.music.unpause()
                print("Song unpaused.")
            elif command == 's' or command == 'stop':
                # Stop the music and exit the loop.
                pygame.mixer.music.stop()
                print("Song stopped. Exiting.")
                break
            elif command.startswith('v') or command.startswith('volume'):
                # Handle volume change.
                try:
                    # The command should be in the format "v 0.5".
                    parts = command.split()
                    volume = float(parts[1])
                    if 0.0 <= volume <= 1.0:
                        pygame.mixer.music.set_volume(volume)
                        print(f"Volume set to {volume * 100:.0f}%.")
                    else:
                        print("Invalid volume. Please enter a value between 0.0 and 1.0.")
                except (IndexError, ValueError):
                    print("Invalid volume command. Use format 'v 0.5'.")
            elif command == 'q' or command == 'quit':
                # Stop the music and exit gracefully.
                pygame.mixer.music.stop()
                print("Exiting.")
                break
            else:
                # Handle unrecognized commands.
                print("Invalid command. Please enter a valid command or 'h' for help.")
        except Exception as e:
            # Catch any unexpected errors and print them.
            print(f"An unexpected error occurred: {e}")
            break

# This block ensures the main function is called when the script is executed.
if __name__ == "__main__":
    main()

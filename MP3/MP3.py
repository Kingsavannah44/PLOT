import pygame.mixer
import os
import time


def display_help():
    print("\n-------------------------------------------------")
    print("Welcome to the Python MP3 Player!")
    print("Available commands:")
    print("  'p' or 'pause'    -> Pause the current song")
    print("  'u' or 'unpause'  -> Unpause the song")
    print("  's' or 'stop'     -> Stop the song and quit the player")
    print("  'v' or 'volume'   -> Change the volume (e.g., 'v 0.5' for 50%)")
    print("  'q' or 'quit'     -> Quit the application")
    print("-------------------------------------------------")


def main():
    pygame.mixer.init()

    song_file = "song.mp3"
    song_file= "new.mp3"

    if not os.path.exists(song_file):
        print(f"Error: The file '{song_file}' was not found.")
        return

   
    try:
        pygame.mixer.music.load(song_file)
        print(f"Loaded '{song_file}' successfully.")
    except pygame.error as e:
        print(f"Error loading song: {e}")
        return

   
    pygame.mixer.music.play()
    print("Now playing...")
    
   
    pygame.mixer.music.set_volume(0.7)
    print(f"Volume is set to 70%. Use 'v' to change it.")

  
    display_help()


    while True:
        try:
            
            command = input("Enter a command: ").strip().lower()

            
            if command == 'p' or command == 'pause':
               
                pygame.mixer.music.pause()
                print("Song paused.")
            elif command == 'u' or command == 'unpause':
             
                pygame.mixer.music.unpause()
                print("Song unpaused.")
            elif command == 's' or command == 'stop':
                
                pygame.mixer.music.stop()
                print("Song stopped. Exiting.")
                break
            elif command.startswith('v') or command.startswith('volume'):
               
                try:
                   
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
              
                pygame.mixer.music.stop()
                print("Exiting.")
                break
            else:
                
                print("Invalid command. Please enter a valid command or 'h' for help.")
        except Exception as e:
         
            print(f"An unexpected error occurred: {e}")
            break

if __name__ == "__main__":
    main()

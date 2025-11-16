with open('example.txt', 'w') as file:
    file.write("Hello, Python File Handling!\n")
    file.write("This is our first file operation.\n")
    file.write("Adding a third line for demonstration.\n")

print("File 'example.txt' created and written successfully!")


with open('example.txt', 'r') as file:
    content = file.read()
    print("File content:\n", content)


with open('example.txt', 'r') as file:
    for line in file:
        print(line.strip())  


with open('example.txt', 'a') as file:
    file.write("\nThis line was appended later.\n")
    file.write("Another appended line.\n")

print("Content appended successfully!")


file_name = "my_file.txt"
try:
    file = open(file_name, "r")
    content = file.read() 
    print(content)
except FileNotFoundError:
    print(f"File '{file_name}' not found.")
except Exception as e:
    print(f"An error occurred: {e}")
finally:
    if 'file' in locals() and not file.closed:
        file.close()
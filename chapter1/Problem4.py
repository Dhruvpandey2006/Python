import os

# Specify the path of the directory you want to list
directory_path = '.'  # '.' means current directory

try:
    # Get the list of all files and directories
    contents = os.listdir('/' )

    print(f"Contents of directory '{directory_path}':")
    for item in contents:
        print(item)
except FileNotFoundError:
    print("The specified directory does not exist.")
except PermissionError:
    print("You do not have the permissions to access this directory.")

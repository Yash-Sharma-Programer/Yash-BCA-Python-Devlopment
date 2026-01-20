import os

# Specify the directory you want to list
directory_path = "/"

try:
    # Get the contents of the directory
    contents = os.listdir(directory_path)

    # Print each item
    print(f"Contents of '{directory_path}':")
    for item in contents:
        print(item)

except FileNotFoundError:
    print(f"Error: The directory '{directory_path}' does not exist.")
except PermissionError:
    print(f"Error: Permission denied for directory '{directory_path}'.")

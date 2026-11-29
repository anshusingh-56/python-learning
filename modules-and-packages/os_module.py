import os

# Current working directory
print(os.getcwd())

# List files and folders
print(os.listdir())

# Create folder
# os.mkdir("MyFolder")

# Check file exists
print(os.path.exists("test.txt"))

# Check directory
print(os.path.isdir("MyFolder"))

# Check file
print(os.path.isfile("test.txt"))

# Join paths
path = os.path.join("MyFolder", "test.txt")
print(path)

# Rename folder
# os.rename("MyFolder", "NewFolder")

# Remove empty folder
# os.rmdir("NewFolder")

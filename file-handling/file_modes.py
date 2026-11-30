
# FILE HANDLING MODES

# File handling is used to access and manage files.
# Syntax: open("filename", "mode")

# r  - Read: File must already exist.
# w  - Write: Creates file or deletes old data.
# a  - Append: Adds data without deleting old data.
# x  - Create: Creates a new file; error if it exists.

# w+ - Write and Read.
# a+ - Append and Read.
# r+ - Read and Write; previous data remains.

# Always close a file after using it.
# Recommended: use "with open()" because it closes automatically.

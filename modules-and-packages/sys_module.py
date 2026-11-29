import sys

# Python Version
print("Python Version:", sys.version)
print("Version Info:", sys.version_info)

# Platform Information
print("Platform:", sys.platform)

# Command Line Arguments
print("Arguments:", sys.argv)

# Number of Arguments
print("Argument Count:", len(sys.argv))

# Python Module Search Path
print("Python Path:", sys.path)

# Maximum Integer Size
print("Max Integer Size:", sys.maxsize)

# Recursion Limit
print("Recursion Limit:", sys.getrecursionlimit())

# Change Recursion Limit
sys.setrecursionlimit(2000)
print("New Limit:", sys.getrecursionlimit())

# Size of Object in Bytes
a = 100
print("Object Size:", sys.getsizeof(a))

# Standard Output
sys.stdout.write("Hello Python\n")

# Standard Input
name = sys.stdin.readline()
print("Name:", name)

# Python Executable Location
print("Python Executable:", sys.executable)

# Program Name
print("Program Name:", sys.argv[0])

# Display command line arguments
if len(sys.argv) > 1:
    for i in sys.argv:
        print(i)

# Exit Program
# sys.exit()

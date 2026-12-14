numbers = {10, 20, 30, 40, 50}

# remove() - Remove an existing element
numbers.remove(20)
print("After remove:", numbers)

# remove() - Trying to remove a non-existing element
try:
    numbers.remove(100)
except KeyError:
    print("remove(): Element not found, KeyError occurred")

# discard() - Remove an existing element
numbers.discard(30)
print("After discard:", numbers)

# discard() - Trying to remove a non-existing element
numbers.discard(100)
print("After discard of non-existing element:", numbers)

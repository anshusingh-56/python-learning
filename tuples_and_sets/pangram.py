import string

sentence = "The quick brown fox jumps over the lazy dog"

s1 = set(sentence.lower())
s2 = set(string.ascii_lowercase)

if s2.issubset(s1):
    print("Pangram")
else:
    print("Not pangram")
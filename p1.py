names = ["Alice", "Bob", "Emily", "David", "Oliver", "Sarah"]
count = 0
vowels = ("A", "E", "I", "O", "U")
for name in names:
    if name.startswith(vowels):
        count += 1
print("Name starting with a vowel:", count)
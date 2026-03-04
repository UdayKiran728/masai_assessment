numbers = [5, 2, 8, 2, 9, 2, 1, 2]
target = 2
positions = []
for index, value in enumerate(numbers):
    if value == target:
        positions.append(index)     
print("Value 2 found at positions:", positions)


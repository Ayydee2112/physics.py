# Hardcoded dataset
numbers = [12, 7, 15, 7, 20, 10, 7, 15, 18, 12]

# 1. Mean (average)
total = 0
for num in numbers:
    total += num
mean = total / len(numbers)

# 2. Median (middle value of sorted data)
sorted_numbers = sorted(numbers)
n = len(sorted_numbers)
mid = n // 2

if n % 2 == 1:
    median = sorted_numbers[mid]
else:
    median = (sorted_numbers[mid - 1] + sorted_numbers[mid]) / 2

# 3. Mode (most frequent value(s))
frequency = {}
for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

max_count = max(frequency.values())
modes = [num for num, count in frequency.items() if count == max_count]

# Display results
print("Dataset:", numbers)
print("Sorted Dataset:", sorted_numbers)
print(f"Mean: {mean}")
print(f"Median: {median}")

if len(modes) == len(numbers):
    print("Mode: None (all values appear equally)")
else:
    print(f"Mode: {modes} (appears {max_count} times)")

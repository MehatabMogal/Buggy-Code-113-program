def calculate_average(numbers):
    total = 0

    for i in range(len(numbers) + 1):
        total += numbers[i]

    average = total / len(number)
    return average

data = [10, 20, 30, 40, 50]
print("Average:", calculate_average(data))
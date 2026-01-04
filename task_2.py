def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    iterations = 0
    upper_bound = None

    while left <= right:
        iterations += 1
        mid = (left + right) // 2

        if arr[mid] == target:
            return iterations, arr[mid]
        elif arr[mid] < target:
            left = mid + 1
        else:
            upper_bound = arr[mid]
            right = mid - 1

    return iterations, upper_bound
# Тестуємо бінарний пошук:
arr = [1.1, 2.3, 3.5, 4.7, 5.9, 7.2, 8.8]

print(binary_search(arr, 3.5))  # точне значення
print(binary_search(arr, 4.0))  # між елементами
print(binary_search(arr, 9.0))  # більше за всі

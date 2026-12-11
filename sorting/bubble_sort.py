numbers = [5, 3, 8, 1, 4]

def bubble_sort(x):
    for start in range(len(x) - 1):
        for i in range(len(x) - 1, start, -1):
            if x[i] < x[i - 1]:
                x[i], x[i - 1] = x[i - 1], x[i]
    return x

print(bubble_sort(numbers))

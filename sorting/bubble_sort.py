numbers = [5, 3, 8, 1, 4]

def bubble_sort(x):
    for end in range(len(x) - 1, 0, -1):
        for i in range(end):
            if x[i] > x[i + 1]:
                x[i], x[i + 1] = x[i + 1], x[i]
    return x

print(bubble_sort(numbers))

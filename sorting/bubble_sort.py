table = [2, 1, 6, 5, 8, 15, 32, 44]


def bubble_sort(x):
    for end in range(len(x) - 1, 0, -1):
        for i in range(end):
            if x[i] > x[i + 1]:
                x[i], x[i + 1] = x[i + 1], x[i]
    return x


if __name__ == "__main__":
    print(bubble_sort(table))

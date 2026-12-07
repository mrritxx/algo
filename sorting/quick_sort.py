table = [2,1,6,5,8,15,32,44]

def quick_sort(x):
    if len(x) <= 1:
        return x

    result = []
    pending = [(x, False)]
    while pending:
        group, already_sorted = pending.pop()
        if already_sorted or len(group) <= 1:
            result.extend(group)
            continue

        pivot = group[len(group) // 2]
        left, equal, right = [], [], []
        for value in group:
            if value < pivot:
                left.append(value)
            elif pivot < value:
                right.append(value)
            else:
                equal.append(value)

        # Стек отдаёт группы в обратном порядке: сначала меньшие, затем равные и большие.
        pending.append((right, False))
        pending.append((equal, True))
        pending.append((left, False))
    return result


if __name__ == "__main__":
    print(quick_sort(table))

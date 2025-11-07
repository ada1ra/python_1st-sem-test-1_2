def bin_search(xs: list[int], x: int):
    # Проверка типов
    if not isinstance(xs, list):
        raise TypeError("xs должен быть списком")
    if not isinstance(x, int):
        raise TypeError("x должен быть целым числом")

    # Проверка отсортированности
    if xs != sorted(xs):
        raise ValueError("Список должен быть отсортирован")

    if len(xs) == 0:
        return -1

    left, right = 0, len(xs) - 1

    while left <= right:
        mid = (left + right) // 2
        if xs[mid] == x:
            return mid
        if xs[mid] < x:
            left = mid + 1
        else:
            right = mid - 1

    return -1

def modulo_11_checksum(isbn_number: str):

    # Проверяем тип входных данных
    if not isinstance(isbn_number, str):
       raise TypeError("ISBN должен быть строкой")

    digits = [char for char in isbn_number if (char.isdigit() or (char == 'X'))]

    if 'X' in isbn_number:
        if digits[-1] == 'X':
            digits[-1] = '10'
        else:
            raise ValueError("X может быть только последней цифрой")

    digits = [int(num) for num in digits]

    # Проверка длины
    if len(digits) != 10:
        raise ValueError("ISBN должен содержать 10 символов")

    check_digit = digits[-1]

    weight = 10
    total = 0
    for i in range(len(digits) - 1):
        digit = digits[i]
        total += digit * (weight - i)

    checksum = total + check_digit
    return checksum % 11 == 0



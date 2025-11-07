def modulo_11_checksum(isbn_number: str):

    # Проверяем тип входных данных
    if not isinstance(isbn_number, str):
       raise TypeError("ISBN должен быть строкой")

    digits = [char for char in isbn_number if (char.isdigit() or char == 'X')]

    check_digit = digits[-1]

    total = 0
    for i in range(len(digits) - 1):
        weight = 10
        digit = digits[i]
        total += digit * weight

    checksum = total + check_digit
    return checksum % 11 == 0

def modulo_11_checksum(isbn_number: str):
    try:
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
    except Exception: # любая ошибка означает false
        return False


def isbn_validator():
    print("Введите ISBN-10 номер для проверки или '-1' для выхода: ")

    while True:
        try:
            # Получаем ввод от пользователя
            user_input = input("ISBN: ").strip()

            # Проверяем условие выхода
            if user_input == "-1":
                print("Выход из программы.")
                break

            # Проверяем, что ввод не пустой
            if not user_input:
                print("Ошибка: Введите ISBN номер")
                continue

            # Проверяем валидность ISBN
            if modulo_11_checksum(user_input):
                print("correct")
            else:
                print("incorrect")

        except KeyboardInterrupt:
            # Обрабатываем Ctrl+C
            print("\nПрограмма прервана пользователем")
            break
        except Exception as e:
            # Обрабатываем любые другие исключения
            print(f"Ошибка: {e}")
            print("Пожалуйста, попробуйте еще раз")


def main():
    """Точка входа в программу"""
    isbn_validator()

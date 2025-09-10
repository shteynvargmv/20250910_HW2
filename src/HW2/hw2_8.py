"""Исключения."""
def main_program():
    """Напишите программу, которая делит число 10 на ввод пользователя."""
    try:
        number = int(input('Введите число: '))
        result = 10/number
        print('10/', number, '=', result)

    # Обработайте случай, если введена строка вместо числа.
    except ValueError as e: 
        print('Ошибка ввода:', e)

    # Обработайте случай, если введен 0.
    except ZeroDivisionError as e:
        print('Ошибка деления на 0:', e)

    # finally для вывода "Программа завершена".
    finally:
        print('Программа завершена')

    
if __name__ == '__main__':
    main_program()

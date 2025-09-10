"""Условный оператор и булева логика."""
def main_function(number):
    """Функция, которая принимает число и выводит.

    "positive" — если больше нуля
    "zero" — если равно нулю
    "negative" — если меньше нуля
    """
    if number > 0:
        result = 'positive'
    elif number == 0:
        result = 'zero'
    else:
        result = 'negative'
    
    return result


def main_program():
    """Напишите программу, которая принимает число и выводит: positive, zero, negative."""
    try:
        number = int(input('Введите число: '))

    except ValueError as e:
        print('Ошибка ввода: ', e)

    else:
        print(main_function(number))
        """Дополнительно: реализуйте проверку 
        "делится ли число на 2 и на 3 одновременно" с помощью and.
        """
        print('делится' if (number % 2 == 0 and number % 3 == 0) else 'не делится', 
            'на 2 и 3 одновременно')
        

if __name__ == '__main__':
    main_program()






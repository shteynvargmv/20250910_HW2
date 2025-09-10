"""Операции сравнения."""
def main_function(number):
    """Функция, которая получает число и проверяет, входит ли оно в диапазон."""
    result = 'входит в диапазон от 10 до 20'
    if not (10 <= number <= 20) :
        result = 'не ' + result    
    return result


def main_program():
    """Напишите программу, которая спрашивает число и проверяет, входит ли оно в диапазон."""
    number = None
    try:
        number = int(input('Введите число: '))

    except ValueError as e:
        print('Ошибка ввода: ', e)

    else:
        print(main_function(number))
        
    #Дополнительно: напишите проверку x is None для переменной, 
    # в которую может записаться None."""
    if number is None: 
        print('number is None')


if __name__ == '__main__':
    main_program()






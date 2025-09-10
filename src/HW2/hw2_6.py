"""match/case."""
def main_program():
    """Напишите программу.

    которая принимает от пользователя строку: "start", "stop", "pause".
    """
    comm_str = input('Введите строку команд: ')
    commands = comm_str.split(',')
    for command in commands:
        """Используйте match/case, чтобы напечатать:
        • "Запуск"
        • "Остановка"
        • "Пауза"
        • "Неизвестная команда" (если введено что-то другое).
        """
        command = command.strip()
        match command:
            case '"start"':
                result = 'Запуск'
            case '"stop"':
                result = 'Оcтановка'
            case '"pause"':
                result = 'Пауза'
            case _:
                result = 'Неизвестная команда'

        print(result)


if __name__ == '__main__':
    main_program()      


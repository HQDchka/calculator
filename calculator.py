'''
Программа-калькулятор с базовыми математическими операциями
Поддерживает: сложение, вычитание, умножение, деление, возведение в степень, извлечение корня
'''

import math


def show_menu():
    '''
    Функция для отображения меню доступных операций
    '''
    print("\n" + "="*50)
    print("      КАЛЬКУЛЯТОР")
    print("="*50)
    print("1. Сложение (+)")
    print("2. Вычитание (-)")
    print("3. Умножение (*)")
    print("4. Деление (/)")
    print("5. Возведение в степень (^)")
    print("6. Квадратный корень (√)")
    print("7. Выход")
    print("="*50)


def get_number(prompt):
    '''
    Функция для безопасного ввода числа с обработкой ошибок
    
    Args:
        prompt (str): Подсказка для пользователя
    
    Returns:
        float: Введенное пользователем число
    '''
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Ошибка! Пожалуйста, введите число.")


# === ПАРАМЕТРИЧЕСКИЕ РАСЧЁТНЫЕ ФУНКЦИИ ===

def addition(a, b):
    '''
    Сложение двух чисел
    
    Args:
        a (float): Первое слагаемое
        b (float): Второе слагаемое
    
    Returns:
        float: Сумма a + b
    '''
    return a + b


def subtraction(a, b):
    '''
    Вычитание второго числа из первого
    
    Args:
        a (float): Уменьшаемое
        b (float): Вычитаемое
    
    Returns:
        float: Разность a - b
    '''
    return a - b


def multiplication(a, b):
    '''
    Умножение двух чисел
    
    Args:
        a (float): Первый множитель
        b (float): Второй множитель
    
    Returns:
        float: Произведение a * b
    '''
    return a * b


def division(a, b):
    '''
    Деление первого числа на второе
    
    Args:
        a (float): Делимое
        b (float): Делитель
    
    Returns:
        float: Частное a / b
    
    Raises:
        ValueError: Если делитель равен нулю
    '''
    if b == 0:
        raise ValueError("Деление на ноль невозможно.")
    return a / b


def exponentiation(base, exponent):
    '''
    Возведение числа в степень
    
    Args:
        base (float): Основание
        exponent (float): Показатель степени
    
    Returns:
        float: Результат base ** exponent
    '''
    return base ** exponent


def square_root(number):
    '''
    Извлечение квадратного корня из неотрицательного числа
    
    Args:
        number (float): Число, из которого извлекается корень
    
    Returns:
        float: Квадратный корень из number
    
    Raises:
        ValueError: Если число отрицательное
    '''
    if number < 0:
        raise ValueError("Квадратный корень из отрицательного числа не определён в вещественных числах.")
    return math.sqrt(number)


# === ФУНКЦИИ ДЛЯ ВЗАИМОДЕЙСТВИЯ С ПОЛЬЗОВАТЕЛЕМ ===

def handle_addition():
    print("\n--- СЛОЖЕНИЕ ---")
    num1 = get_number("Введите первое число: ")
    num2 = get_number("Введите второе число: ")
    result = addition(num1, num2)
    print(f"Результат: {num1} + {num2} = {result}")


def handle_subtraction():
    print("\n--- ВЫЧИТАНИЕ ---")
    num1 = get_number("Введите первое число: ")
    num2 = get_number("Введите второе число: ")
    result = subtraction(num1, num2)
    print(f"Результат: {num1} - {num2} = {result}")


def handle_multiplication():
    print("\n--- УМНОЖЕНИЕ ---")
    num1 = get_number("Введите первое число: ")
    num2 = get_number("Введите второе число: ")
    result = multiplication(num1, num2)
    print(f"Результат: {num1} × {num2} = {result}")


def handle_division():
    print("\n--- ДЕЛЕНИЕ ---")
    num1 = get_number("Введите делимое: ")
    while True:
        num2 = get_number("Введите делитель: ")
        try:
            result = division(num1, num2)
            break
        except ValueError as e:
            print(f"Ошибка! {e}")
    print(f"Результат: {num1} ÷ {num2} = {result}")


def handle_exponentiation():
    print("\n--- ВОЗВЕДЕНИЕ В СТЕПЕНЬ ---")
    base = get_number("Введите основание: ")
    exponent = get_number("Введите степень: ")
    result = exponentiation(base, exponent)
    print(f"Результат: {base} ^ {exponent} = {result}")


def handle_square_root():
    print("\n--- КВАДРАТНЫЙ КОРЕНЬ ---")
    while True:
        number = get_number("Введите число: ")
        try:
            result = square_root(number)
            break
        except ValueError as e:
            print(f"Ошибка! {e}")
            print("Пожалуйста, введите неотрицательное число.")
    print(f"Результат: √{number} = {result}")


def main():
    '''
    Основная функция программы, содержащая главный цикл калькулятора
    '''
    print("Добро пожаловать в калькулятор!")
    
    while True:
        show_menu()
        choice = input("Выберите операцию (1-7): ")
        
        if choice == '1':
            handle_addition()
        elif choice == '2':
            handle_subtraction()
        elif choice == '3':
            handle_multiplication()
        elif choice == '4':
            handle_division()
        elif choice == '5':
            handle_exponentiation()
        elif choice == '6':
            handle_square_root()
        elif choice == '7':
            print("Спасибо за использование калькулятора! До свидания!")
            break
        else:
            print("Неверный выбор! Пожалуйста, выберите операцию от 1 до 7.")
        
        input("\nНажмите Enter для продолжения...")


if __name__ == "__main__":
    main()

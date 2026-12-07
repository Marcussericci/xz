def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def show_menu():
    """Выводит главное меню калькулятора."""
    print("=== КАЛЬКУЛЯТОР ===")
    print("1. Сложение")
    print("2. Вычитание")
    print("0. Выход")

def main():
    print("Калькулятор v0.1.0")
    show_menu()
    choice = input("Выберите пункт: ")
    print(f"Вы выбрали: {choice}")

if __name__ == "__main__":
    main()
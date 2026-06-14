from logic import Controller
from exceptions import MinistryError


def print_menu():
    print("\n--- МИНИСТЕРСТВО ЛИЦЕНЗИЙ ---")
    print("1. Назначить главного чиновника")
    print("2. Добавить подчиненного чиновника")
    print("3. Рассчитать минимальную взятку и маршрут")
    print("0. Выход из программы")
    print("-----------------------------")


def read_float(prompt: str) -> float:
    """Считывание числа с плавающей точкой."""
    result: float = 0.0

    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Ошибка: Сумма взятки не может быть отрицательной.")
                continue

            result = value
            break

        except ValueError:
            print("Ошибка: Введите корректное число.")

    return result


def main():
    """Главный цикл приложения."""
    controller = Controller()

    while True:
        print_menu()
        choice = input("Выберите действие (введите номер): ").strip()

        if choice == '1':
            name = input("Введите имя главного чиновника: ").strip()
            if not name:
                print("Ошибка: Имя не может быть пустым.")
                continue
            bribe = read_float("Введите размер взятки для главного: ")

            try:
                controller.add_chief(name, bribe)
                print(f"Главный чиновник '{name}' успешно назначен.")
            except MinistryError as e:
                print(f"Ошибка логики: {e}")

        elif choice == '2':
            name = input("Введите имя нового чиновника: ").strip()
            boss_name = input("Введите имя его непосредственного начальника: ").strip()
            if not name or not boss_name:
                print("Ошибка: Имена не могут быть пустыми.")
                continue
            bribe = read_float(f"Введите размер взятки для '{name}': ")

            try:
                controller.add_official(name, bribe, boss_name)
                print(f"Чиновник '{name}' успешно добавлен в подчинение к '{boss_name}'.")
            except MinistryError as e:
                print(f"Ошибка логики: {e}")

        elif choice == '3':
            try:
                cost, path = controller.get_license_strategy()
                print("\n=== РЕЗУЛЬТАТЫ РАСЧЕТА ===")
                print(f"Минимальная сумма взятки: {cost} у.е.")
                print(f"Порядок сбора подписей: {path}")
                print("==========================")
            except MinistryError as e:
                print(f"Ошибка расчета: {e}")

        elif choice == '0':
            print("Завершение работы программы.")
            break

        else:
            print("Неверный ввод. Пожалуйста, выберите существующий пункт меню.")


if __name__ == '__main__':
    main()

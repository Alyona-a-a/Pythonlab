#Класс цветы 
#название 
#наследники виды цветов Роза Страна происхождения цвет длина Хризантемы кустовые и тд 
#Добавить в букет метод убрать из букета цена каждого цветка подрезать списать (выбросить)
#пользователь создает количество цветков и составляет букет и сумма букета выводится 

class CvetokError(Exception):
    pass

class Svyal(CvetokError):
    pass

class Cvetok:
    def __init__(self, name, price, length, color, country):
        if price <= 0:
            raise ValueError("Цена должна быть больше нуля")
        self.name = name
        self.price = price
        self._length = length
        self.color = color
        self.country = country 
        self._alive = True

    def podrezat(self):
        if not self._alive:
            raise Svyal("Цветок уже списан")
        print(f"{self.name} подрезан")

    def svyat(self):
        if not self._alive:
            raise Svyal("Цветок уже списан")
        self._alive = False
        print("Цветок списан")

    def get_info(self):
        if self._alive:
            status = "свежий" 
        else:
            status = "списан"
        return f"{self.name}, {self.color}, {self._length}см, {self.price}руб, {self.country} — {status}"

class Roza(Cvetok):
    def __init__(self, price, length, color, country):
        super().__init__("Роза", price, length, color, country)

    def get_info(self):
        base = super().get_info()
        return f"{base} (чайная)"

class Hrizantema(Cvetok):
    def __init__(self, price, length, color, country, kustovaya):
        super().__init__("Хризантема", price, length, color, country)
        self.kustovaya = kustovaya

    def get_info(self):
        base = super().get_info()
        if self.kustovaya:
            tip = "кустовая" 
        else:
            tip = "обычная"
        return f"{base} ({tip})"

class Buket:
    def __init__(self):
        self._cvety = []

    def add(self, cvetok):
        if not cvetok._alive:
            raise Svyal("Нельзя добавить списанный цветок")
        self._cvety.append(cvetok)

    def find(self, name):
        for c in self._cvety:
            if c.name == name:
                return c
        return None

    def podrezat_one(self, name):
        cvetok = self.find(name)
        if cvetok == None:
            print("Цветок не найден")
        else:
            try:
                cvetok.podrezat()
            except Svyal as e:
                print("Ошибка:", e)

    def podrezat_all(self):
        if len(self._cvety) == 0:
            print("Букет пуст")
            return
        print("\nПодрезаем все цветы:")
        for c in self._cvety:
            try:
                c.podrezat()
            except Svyal:
                pass

    def svyat_one(self, name):
        cvetok = self.find(name)
        if cvetok == None:
            print("Цветок не найден")
        else:
            try:
                cvetok.svyat()
            except Svyal as e:
                print("Ошибка:", e)

    def total_price(self):
        total = 0
        for c in self._cvety:
            if c._alive:
                total += c.price
        return total

    def get_info(self):
        if not self._cvety:
            return "Букет пуст"
        result = "Букет\n"
        for c in self._cvety:
            result += c.get_info() + "\n"
        result += f"Итого: {self.total_price()} руб"
        return result

if __name__ == "__main__":
    buket = Buket()

    while True:
        print("Меню")
        print("1 Добавить цветок")
        print("2 Показать букет")
        print("3 Сумма букета")
        print("4 Подрезать один цветок")
        print("5 Подрезать все цветы")
        print("6 Списать цветок")
        print("0 Выход")
        choice = input("Выбор: ")

        if choice == "1":
            print("1. Роза  2. Хризантема")
            t = input("Тип: ")
            try:
                price = int(input("Цена: "))
                length = int(input("Длина см: "))
                color = input("Цвет: ")
                country = input("Страна происхождения: ")

                if t == "1":
                    cvetok = Roza(price, length, color, country)
                elif t == "2":
                    k = input("Кустовая? (д/н): ")
                    cvetok = Hrizantema(price, length, color, country, k == "д")
                else:
                    print("Неверный тип")
                    continue

                buket.add(cvetok)
                print("Добавлен:", cvetok.get_info())
            except ValueError as e:
                print("Ошибка:", e)

        elif choice == "2":
            print(buket.get_info())

        elif choice == "3":
            print(f"Сумма букета: {buket.total_price()} руб")

        elif choice == "4":
            name = input("Название цветка: ")
            buket.podrezat_one(name)

        elif choice == "5":
            buket.podrezat_all()

        elif choice == "6":
            name = input("Название цветка: ")
            buket.svyat_one(name)

        elif choice == "0":
            print("Выход")
            break

        else:
            print("Неверный пункт")
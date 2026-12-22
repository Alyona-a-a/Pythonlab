#счётчик калорий ввод что съел сколько калорий ввод физ упражнений декоратор выводит сообщение норма калорий 2500 либо добрать либо скинуть 
#вывод в файл
def fil(filename):
    def k(func):
        def wrapper(*args):
            result = func(*args)
            with open(filename,'a',encoding= 'utf-8') as f:
                f.write(f'Калории:{result}\n')
            return result
        return wrapper
    return k

def calories(func):
    def wrapper(*args):
        eat, soggl = func(*args)
        balance = eat - soggl
        if balance > 2500:
            m = f'Перебор. Нужно употреблять меньше калорий'
        elif balance < 2500:
            m = f'Мало. Надо добрать!'
        else:
            m = f'Норма!'
        print (m)
        return balance,m  
    return wrapper

@fil('calories.txt')
@calories
def sledit():
    eat = 0
    soggl = 0
    print("Еда")
    while True:
        food = input("Что съел (стоп для выхода): ")
        if food == 'стоп':
            break
        cal = int(input("Сколько калорий: "))
        eat += cal
        print("Введите число")
    print("Упражнения ")
    while True:
        upragnenia = input("Какое упражнение (стоп для выхода): ")
        if upragnenia == 'стоп':
            break
        so = int(input("Сколько калорий сожжено: "))
        soggl += so
        print("Введите число:")
    return eat,soggl

sledit()
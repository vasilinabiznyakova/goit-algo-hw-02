from queue import Queue
import random


class Request:
    def __init__(self):
        self.id = random.randint(1000, 9999)
        self.operations = random.randint(1, 5)

    def __str__(self):
        return f"Заявка #{self.id} ({self.operations} операцій)"


# Створити чергу заявок
queue = Queue()

# Функція generate_request():
#     Створити нову заявку
#     Додати заявку до черги
def generate_request():
    req = Request()
    queue.put(req)
    print(f"➕ Додано {req}")


# Функція process_request():
#     Якщо черга не пуста:
#         Видалити заявку з черги
#         Обробити заявку
#     Інакше:
#         Вивести повідомлення, що черга пуста
def process_request():
    if not queue.empty():
        req = queue.get()
        print(f"🛠 Обробляю {req}")
        queue.task_done()
    else:
        print("ℹ️ Черга порожня")


# Головний цикл програми:
#     Поки користувач не вийде з програми:
#         Виконати generate_request() для створення нових заявок
#         Виконати process_request() для обробки заявок
if __name__ == "__main__":
    try:
        while True:
            generate_request()
            process_request()
    except KeyboardInterrupt:
        print("\nВихід із програми.")

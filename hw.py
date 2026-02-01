n = int(input())
print("Четное" if n % 2 == 0 else "Нечетное")

name = input()
print(f"Привет, {name}!")

n = int(input())
print(f"Квадрат числа {n} равен {n*n}")

age = int(input())
print("Доступ разрешен" if age >= 18 else "Маловат еще")

word = input()
n = int(input())
for i in range(n):
    print(word, end=" ")

a = int(input())
b = int(input())
print(max(a, b))

n = int(input())
if n > 0:
    print("Плюс")
elif n < 0:
    print("Минус")
else:
    print("Ноль")

s = input()
print("Верно" if s == "python123" else "Ошибка")

i = 1
while i <= 5:
    print(i, end=" ")
    i += 1

a = int(input())
b = int(input())
print(f"Сумма {a} и {b} равна {a+b}")

n = int(input())
if 10 <= n <= 20:
    print("В диапазоне")

word = input()
print("Длинное" if len(word) > 5 else "Короткое")

n = int(input())
while n < 100:
    n *= 2
print(n)

n = int(input())
if not n:
    print("Это ноль")

for i in range(1, 11):
    print(2 * i, end=" ")

price = float(input())
if price > 1000:
    print(price * 0.9)
else:
    print(price)

score = int(input())
if score == 5:
    print("Отлично")
elif score == 4:
    print("Хорошо")
else:
    print("Старайся")

for i in range(5, 0, -1):
    print(i, end=" ")

day = input()
if day == "суббота" or day == "воскресенье":
    print("Выходной")
else:
    print("Работа")

n = int(input())
if n % 3 == 0:
    print("Да")

n = int(input())
s = 0
for i in range(1, n+1):
    s += i
print(s)

for i in range(2, 11, 2):
    print(i, end=" ")

word = input()
if "а" in word:
    print("Найдена")

while True:
    text = input()
    if text == "стоп":
        break

n = int(input())
print(f"Результат: {n*10}")

text = input()
print("Пусто" if text == "" else "Текст есть")

a = int(input())
b = int(input())
if a > 0 and b > 0:
    print(a * b)

n = int(input())
while n >= 0:
    print(n, end=" ")
    n -= 1

a = int(input())
b = int(input())
print((a + b) / 2)

login = input()
if login != "admin":
    print("Доступ запрещен")

for i in range(1, 5):
    print(i*i, end=" ")

t = int(input())
if t < 0:
    print("Мороз")
elif t > 25:
    print("Жара")
else:
    print("Нормально")

s = input()
print(f"{s}{s}")

a = int(input())
b = int(input())
c = int(input())
if a == 7 or b == 7 or c == 7:
    print("Все ок")

n = int(input())
if n % 2 == 0 and n % 5 == 0:
    print("Подходит")

word = input()
print(f"Первая буква: {word[0]}")

word = input()
if word.startswith("а"):
    print("Начинается на А")

n = int(input())
print("Счастливое число!" if n == 7 else "Обычное число")

a = int(input())
b = int(input())
print(abs(a - b))

name = input()
job = input()
print(f"{name} — это отличный {job}!")

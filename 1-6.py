import matplotlib.pyplot as plt
import numpy as np

# 1. Основи роботи з Matplotlib
plt.figure(figsize=(10, 6))

# Створення масиву X від -10 до 10 з кроком 0.1
x1 = np.arange(-10, 10, 0.1)

# Обчислення значень функцій
y_sq = x1**2
y_sin = np.sin(x1)
y_exp = np.exp(x1) # Для наочності графіку e^x будуємо на вісі Y

# Побудова графіків функцій
plt.plot(x1, y_sq, color='blue', linestyle='-', label='y = x^2')
plt.plot(x1, y_sin, color='green', linestyle='--', label='y = sin(x)')
plt.plot(x1, y_exp, color='red', linestyle='-.', label='y = e^x')

# Налаштування графіка
plt.title('Графіки кількох функцій на одному полі')
plt.xlabel('Ось X')
plt.ylabel('Ось Y')
plt.ylim(-10, 100) # Обмежуємо Y, щоб графік e^x не "зламав" масштаб
plt.legend()
plt.grid(True)
plt.show()

# 2. Робота з графіками
plt.figure(figsize=(8, 4))

# Інтервал [-2π, 2π]
x2 = np.linspace(-2 * np.pi, 2 * np.pi, 100)
y_cos = np.cos(x2)

# Побудова графіка з налаштуваннями
plt.plot(x2, y_cos, color='purple', linestyle=':',
          linewidth=2, label='y = cos(x)')
plt.title('Графік функції y = cos(x)')
plt.xlabel('x (радіани)')
plt.ylabel('cos(x)')

# Додавання сітки та обмежень осей
plt.grid(True)
plt.xlim(-2 * np.pi, 2 * np.pi)
plt.ylim(-1.5, 1.5)
plt.legend()
plt.show()

# 3. Побудова декількох графіків на одній фігурі
plt.figure(figsize=(10, 5))

# Перший графік (y = sin(x))
plt.subplot(1, 2, 1) # 1 рядок, 2 колонки, 1-й графік
plt.plot(x2, np.sin(x2), color='blue')
plt.title('Графік y = sin(x)')
plt.grid(True)

# Другий графік (y = cos(x))
plt.subplot(1, 2, 2) # 1 рядок, 2 колонки, 2-й графік
plt.plot(x2, np.cos(x2), color='orange')
plt.title('Графік y = cos(x)')
plt.grid(True)

# Коригування розташування графіків
plt.subplots_adjust(wspace=0.3)
plt.show()

# 4. Побудова гістограми
plt.figure(figsize=(8, 5))

# Генерація 1000 випадкових чисел нормального розподілу
random_data = np.random.randn(1000)

# Побудова гістограми
plt.hist(random_data, bins=20, color='skyblue', edgecolor='black')

# Налаштування
plt.title('Гістограма нормального розподілу')
plt.xlabel('Значення')
plt.ylabel('Частота')
plt.grid(axis='y', alpha=0.75)
plt.show()

# 5. Побудова стовпчикової діаграми
plt.figure(figsize=(8, 5))

# Дані
cities = ['Київ', 'Харків', 'Одеса', 'Дніпро', 'Львів']
population = [2952301, 1421125, 1010537, 968502, 717273] # Приблизне населення

# Стовпчикова діаграма
plt.bar(cities, population, color=['gold', 'lightblue',
                                    'lightgreen', 'pink', 'violet'])
plt.title('Населення найбільших міст України')
plt.xlabel('Міста')
plt.ylabel('Кількість населення (млн)')
plt.show()

# 6. Побудова кругової діаграми
plt.figure(figsize=(7, 7))

# Кругова діаграма
plt.pie(population, labels=cities, autopct='%1.1f%%', startangle=140, 
        colors=['gold', 'lightblue', 'lightgreen', 'pink', 'violet'])

# Додавання легенди
plt.title('Частка населення у вибраних містах')
plt.legend(title="Міста", loc="upper left", bbox_to_anchor=(1, 1))
plt.show()
# задание 1
import matplotlib.pyplot as plt
x_values = list(range(1, 6))
y_values = [x**3 for x in x_values]
fig, ax = plt.subplots()
ax.scatter(x_values, y_values)
ax.set_title('первые пять кубов')
ax.set_xlabel('число')
ax.set_ylabel('куб числа')

plt.show()

x_values = range(1, 5001)
y_values = [x**3 for x in x_values]
fig, ax = plt.subplots()
ax.scatter(x_values, y_values)
ax.set_title('первые 5000 кубов')
ax.set_xlabel('число')
ax.set_ylabel('куб числа')

plt.show()

# задание 2 
x_values = range(1, 5001)
y_values = [x**3 for x in x_values]
fig, ax = plt.subplots()
ax.scatter(x_values, y_values, c=y_values, cmap=plt.cm.viridis, s=10)
ax.set_title('первые 5000 кубов')
ax.set_xlabel('число')
ax.set_ylabel('куб числа')

plt.show()

# задание 3
from random import choice
import matplotlib.pyplot as plt

class RandomWalk:
    """Класс для генерирования случайных блужданий."""
    def __init__(self, num_points=5000):
        self.num_points = num_points
        self.x_values = [0]
        self.y_values = [0]
    def fill_walk(self):
        while len(self.x_values) < self.num_points:
            x_direction = choice([1, -1])
            x_distance = choice([0, 1, 2, 3, 4])
            x_step = x_direction * x_distance
            y_direction = choice([1, -1])
            y_distance = choice([0, 1, 2, 3, 4])
            y_step = y_direction * y_distance

            if x_step == 0 and y_step == 0:
                continue

            x = self.x_values[-1] + x_step
            y = self.y_values[-1] + y_step
            self.x_values.append(x)
            self.y_values.append(y)

while True:
    rw = RandomWalk(5000)
    rw.fill_walk()

    plt.figure()
    plt.plot(rw.x_values, rw.y_values, linewidth=1)
    plt.title('молекулярное движение')
    plt.show()
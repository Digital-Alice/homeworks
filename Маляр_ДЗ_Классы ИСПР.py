# задание 1
class Book: # создаю класс 
    def __init__(self, title, author, year): # с атрибутами указанными в задании
        self.title = title 
        self.author = author
        self.year = year
    def get_age(self): # добавляю метод возвращающий кол-во лет с момента публикации...
       return 2026 - self.year # вычисляя его вот так

book1 = Book('AI Aesthetics', 'Lev Manovich', 2018) # создаю экземпляры класса
book2 = Book('Дробь', 'Collective of authors', 2025)

for book in [book1, book2]: # перебираю каждую книгу 
    print(book.title, book.author, book.year) # вывожу данные об экземплярах 
    print('this is how many years have passed since the release:', book.get_age()) # вызываю метод возраста

# задание 2
class Restaurant: # создаю класс
    def __init__(self, restaurant_name, cuisine_type): # передаю название и тип кухни как по заданию
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
    def describe_restaurant(self): # создаю метод
        print(self.restaurant_name, self.cuisine_type) # который выводит два атрибута 
    def open_restaurant(self): # еще один метод из задания 
        print('restaurant is open!') # который выводит сообщение 
        
# задание 3
class Shape: # создаю класс 
    def area(self): # с методом для площади
        pass # теперь содержит pass в качестве заглушки, площадь будет рассчитываться в классах, наследующих Shape
class Rectangle(Shape): # класс прямоугольникв наследующий Shape
    def __init__(self, height, width): # высота и ширина
        self.height = height
        self.width = width
    def area(self): # метод расчета
        return self.width * self.height # сам расчет
    
class Circle(Shape): # класс кругов с наследованием от Shape
    def __init__(self, radius): # пришлось погуглить что требуется от круга для расчета его площади
        self.radius = radius
    def area(self): # метод расчета 
        return 3.14 * self.radius * self.radius # пришлось погуглить как считается сама площадь круга

rectangle1 = Rectangle(8, 15) # два экземпляра класса
rectangle2 = Rectangle(7, 3)

circle1 = Circle(6) # два экземпляра класса
circle2 = Circle(3)

for rectangle in [rectangle1, rectangle2]: # по очереди беру каждый прямоугольник
    print(rectangle.area()) # вызываю метод и вывожу площадь
for circle in [circle1, circle2]:
    print(circle.area())
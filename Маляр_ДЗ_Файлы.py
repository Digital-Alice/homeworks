# задание 1
file = open("Numbers.txt", "w") # создаю текстовый файл в режиме записи
newRecord='1,2,3,4,5\n' # строка из пяти чисел разделенных запятыми в переменной
file.write(newRecord) # записываю переменную в файл
file.close() # закрываю файл после записи

# задание 2
import csv # делаю это для работы с csv форматом
new = ['books','author','year'] # соаздю список с названями столбцов
books_data = 'AI Aesthetics', 'Lev Manovich', '2018' # создаю кортеж с данными о книге которые потом надо будет внести
with open('Books.csv', 'w', newline='') as file: # создаю csv файл в режиме записи
    writer = csv.writer(file) # создаю объект для записи данных
    writer.writerow(new) # записываю список с названиями
    writer.writerow(books_data) # записываю книгу 

# задание 3
import csv
title = input('please enter book title: ') # пользовательский ввод названия
author = input('now enter the author: ') # автора
year = input('and year: ') # и года
user_data = [title, author, year] # объединяю это в список
with open('Books.csv', 'a', newline='') as file: # открываю файл в режиме добавления данных в конец
    writer = csv.writer(file) 
    writer.writerow(user_data) # запись списка в файл
with open('Books.csv', 'r', newline='') as file: # режим чтения
    reader = csv.reader(file) # для чтения строк файла
    for row in reader: # перебирая все строки файла, вывожу их
        print(row)
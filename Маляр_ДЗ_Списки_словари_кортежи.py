# задание 1
sports_list = ['chess', 'ballet'] # два вида спорта
new = input('what is your favourite sport?') # просим пользователя ввести его любимый
sports_list.append(new) # добавляем в конец списка
sports_list.sort() #сортируем
print(sports_list) # выводим

# задание 2
cities_tuple = ('Chelyabinsk: population 1,176,770 people; area 500.91 square kilometers',
'Saint Petersburg: population 5,652,922 people; area 1439 square kilometers',
'Moscow: population 13,274,285 people; area 2561.5 square kilometers') # создаем один кортеж 
print(cities_tuple[0]) # здесь и далее выводим информацию о городах через print
print(cities_tuple[1])
print(cities_tuple[2])

# задание 3 
one = input('what is your top favorite meal?') # здесь прошу ввести блюда
two = input('what is your second favorite meal?')
three = input('what is your third favorite meal?')
four = input('what is your last favourite meal?')

food_dict = {1: one, 2: two, 3: three, 4: four} # сохраняю их в словаре
print(food_dict) # вывожу словарь 

least = (input('which meal do you want to exclude?')) # cпрашиваю, что он хочет удалить
if food_dict[1] == least: # здесь и до вывода делаю так, чтобы можно было удалить именно по элементу, а не по индексу
    del food_dict[1]
elif food_dict[2] == least:
    del food_dict[2]
elif food_dict[3] == least:
    del food_dict[3]
elif food_dict[4] == least:
    del food_dict[4]
print(food_dict) # вывожу словарь 

food_list = [] # завожу пустой список для сортировки
for i in food_dict: # перебираю элементы словаря
    food_list.append(food_dict[i]) # добавляю блюда из словаря в этот спиок
food_list.sort() # сортирую этот список
print(food_list) # вывожу его

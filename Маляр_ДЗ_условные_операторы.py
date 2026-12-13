# задача 1 
one = int(input('please enter a number')) # просим ввести числа
two = int(input('now enter a second one'))
if one > two: # если первое число больше второго
    print(two, one) # выводим второе, а потом первое
else: # в противном случае...
    print(one, two)  # выводим первое, потом второе

# задача 2
color = input('please enter your favorite color: ').lower() # просим ввести цвет и переводим в нижний регистр
if color == 'red':
    print('i like red too!')
else: # в противном случае...
    print('i dont like', color, 'i prefer red') # выводим сообщение
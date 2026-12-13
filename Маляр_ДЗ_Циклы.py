# задача 1  
number = int(input('please enter a number from 1 to 12')) # делаем пользовательский ввод целого числа
n = 1 # выставляем с чего будет начинаться умножение
while n <= 12: # пока n не больше 12, строки будут выполняться
    print(number*n) # собственно так будет делаться сама таблица умножения
    n = n + 1 # увеличиваем множитель на 1, чтобы в итоге условие n<=12 перестало выполняться

# задача 2
c = input('forward or backward count?') # спрашиваем счет
if c == 'forward':
 number = int(input('please enter a number'))
 for n in range (1, number+1): # делаем так, чтобы счет был от 1 до введенного числа ВКЛЮЧИТЕЛЬНО, за этим и нужен +1
     print(n)
elif c == 'backward':
    count = int(input('please enter a number less than 20: '))
    if count >= 20: # по условиям должно быть меньше 20, поэтому ставим "=" в том числе чтобы захватывалось и 20 как неправильное
        print ('i dont understand')
    else:
        for i in range (20, count-1, -1): # шаг -1: идём вниз от 20, каждый раз уменьшая число на 1
            print (i) # принтим текущее число
else: # на случай если пользователь ввел не forward и не backward
    print ('i dont understand')
    
# задача 3
number = int(input('please enter a number starting from 1')) # просим ввести число
while number <= 5: # пока введенное число будет меньше ИЛИ РАВНО 5... 
    number = int(input('please enter a number starting from 1')) # продолжаем запрашивать число
if number > 5: # когда число стало больше 5...
    print('the last entered number was a', number) # выводим последнее введенное число
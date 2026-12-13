# задание 1
import tkinter as tk

root = tk.Tk() # создаю главное окно
root.title('counter') # заголовок окна

label = tk.Label(root, text = '0') #создаю метку 
label.pack()

clicks = {'clicks': 0} # завожу словарь кликов с нулевым значением

def button_clicks(): # создаю функцию, в которой будут записываться клики
    result = clicks['clicks'] + 1
    clicks['clicks'] = result
    label.config(text = 'clicks: ' + str(result))

button = tk.Button(root, text = 'click me!', command=button_clicks) # создаю кнопку для кликов
button.pack()

root.mainloop() # запускаю главный цикл приложения

# задание 2
import tkinter as tk

root = tk.Tk() # главное окно
root.title('Converter') # заголовок окна
    
entry = tk.Entry(root) # создаю текстовое поле для ввода текста
entry.pack()

def convert(): # делаю функцию самой конвертации 
    cel = entry.get() # получаю значение из поля
    cel = float(cel) # преобразую результат в вещественное значение
    far = cel*9/5+32 # делаю переменную в которой заключаю формулу перевода цельсиев в фаренгейты
    result_label.config(text = str(far) + '°F') # меняю текст метки на результат

button = tk.Button(root, text="Convert from Cel to F", command = convert) # делаю кнопку преобразования и привязываю ее к соотв функции
button.pack()

result_label = tk.Label(root, text = 'result: ') # создаю метку исхода преобразования
result_label.pack()

root.mainloop() # запускаю главный цикл приложения
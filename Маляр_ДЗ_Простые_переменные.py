#задача 1
name = input('what is your first and last name?')
print('hello,', name)
#задача 2
number = int(input('please enter the number of days'))
hours = number * 24
minutes = hours * 60
seconds = minutes * 60
print ('this is how many hours, minutes and seconds are in the span of',number,'days:', hours,'hrs', minutes, 'min', seconds, 'sec')
#задача 3    
line = (input('please enter a line from a poem'))
length = len(line)
print ('length of the line is:',length, 'characters')
begin = int(input('please enter the first position'))
end = int(input('and now enter the last'))
print(line[begin-1:end])

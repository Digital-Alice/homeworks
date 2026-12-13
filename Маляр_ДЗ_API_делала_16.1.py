import csv
from datetime import datetime
from matplotlib import pyplot as plt

filename = 'sitka_weather_07-2018_simple (1).csv'
with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    dates = []
    precips = []
    for row in reader:
        current_date = datetime.strptime(row[2], '%Y-%m-%d')
        precip = float(row[3])
        dates.append(current_date)
        precips.append(precip)

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(dates, precips, c='red') 

plt.title("Daily precipitation amount in Sitka, 2018", fontsize=24) #2
plt.xlabel('', fontsize=16) 
fig.autofmt_xdate()
plt.ylabel("Precipitation amount", fontsize=16)
plt.tick_params(axis='both', which='major', labelsize=16)
plt.show()
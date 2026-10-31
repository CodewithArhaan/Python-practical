# c. Write a program using the calendar module to print the weekday of the first day of a given month and year

import calendar

month=8
year=2026

day=calendar.weekday(year,month,1)
print(calendar.day_name[day])

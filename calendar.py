import calendar
year=input("Enter year: ")
month=input("Enter month: ")
cal=calendar.month(int(year),int(month))
print(cal)
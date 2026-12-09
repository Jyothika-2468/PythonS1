import datetime as dt
import calendar as c

now=dt.datetime.now()
print(f"The current date and time : {dt.datetime.now()}")
print(f"The current year : {dt.datetime.now().year}")
print(f"The month of the year : {dt.datetime.now().month}")
print(f"The week number of the year : {now.strftime('%W')}")
print(f"The weekday of the week : {now.strftime('%W')}")
print(f"The day of year : {now.strftime('%j')}")
print(f"The day of the month : {now.strftime('%d')}")
print(f"The day of the week : {now.strftime('%A')}")




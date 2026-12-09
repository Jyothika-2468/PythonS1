import datetime as dt

print(f"YESTERDAY : {dt.date.today() - dt.timedelta(days=1)}")
print(f"TODAY : {dt.date.today()}")
print(f"TOMORROW : {dt.date.today() + dt.timedelta(days=1)}")

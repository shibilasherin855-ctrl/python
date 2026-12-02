import time
import datetime

now = datetime.datetime.now()

print("Current Date and Time:",now)
print("Current Year:", now.year)
print("Month:", now.month)
print("Week Number:", now.strftime("%U"))
print("Weekday:", now.strftime("%A"))
print("Day of Year:", now.strftime("%j"))
print("Day of Month:", now.day)
print("Day of Week:", now.weekday()) 

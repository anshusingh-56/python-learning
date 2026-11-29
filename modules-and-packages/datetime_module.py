import datetime

# Current date and time
now = datetime.datetime.now()
print(now)

# Current date
today = datetime.date.today()
print(today)

# Current time
current_time = datetime.datetime.now().time()
print(current_time)

# Create custom date
d = datetime.date(2026, 11, 22)
print(d)

# Extract date components
print("Year:", today.year)
print("Month:", today.month)
print("Day:", today.day)

# Format date
print(now.strftime("%d-%m-%Y"))
print(now.strftime("%H:%M:%S"))

# Date difference
date1 = datetime.date(2026, 11, 22)
date2 = datetime.date(2026, 12, 1)

print("Difference:", date2 - date1)

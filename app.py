print("Welcome to my Python Project!")
weekly_hours = input("How many hours did you study this week? ")
weekly_hours = float(weekly_hours)
hours_per_day = weekly_hours/7
print(f"You studied {hours_per_day} on average per day!")
try:
    weekly_hours = float(weekly_hours)
except ValueError:
    print("Please enter a valid number.")
    exit()

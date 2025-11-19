# Prints a welcome message
print("Welcome to my Python Project!")
# Allow users to input the number of hours studied per week
weekly_hours = input("How many hours did you study this week? ")
# try/except block to prevent crashing if user enters non-numerical value
try:
    weekly_hours = float(weekly_hours)
except ValueError:
    print("Please enter a valid number.")
    exit()
# Converts user input into float
weekly_hours = float(weekly_hours)
# Divides weekly hour sby 7 to get the average amount of time studied daily across the week
hours_per_day = weekly_hours/7
# Prints the result cleanly
print(f"You studied {hours_per_day} on average per day!")
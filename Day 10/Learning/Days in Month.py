def is_leap(year):
    # Leap year has 29 days in February
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return 29
            else:
                return 28
        else:
            return 29
    else:
        return 28


def days_in_month(year, month):
    month_days = [31, is_leap(year), 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    selected_month = month_days[month - 1]
    return selected_month

# 🚨 Do NOT change any of the code below
year = int(input("Enter a year: "))
month = int(input("Enter a month: "))
days = days_in_month(year, month)
print(days)

month_number = int(input("Enter a number (1-12) for the day of the week: "))

month = {
    1: "january", 2: "february", 3: "march", 4: "april",
    5: "may", 6: "june", 7: "july", 8: "august", 9: "september", 10: "october", 11: "november",
    12: "december"
}

if 1 <= month_number <= 12:
    print("month of the year:", month[month_number])
else:
    print("Invalid number! Please enter a number from 1 to 12.")

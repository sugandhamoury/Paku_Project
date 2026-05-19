import calendar

year = int(input("Enter Year: "))
start_month = int(input("Enter Starting Month: "))
count = int(input("How many months to print: "))

for i in range(count):
    month = start_month + i

    # year change handle korar jonno
    if month > 12:
        month = month % 12
        year += 1

    print("\n")
    print(calendar.month(year, month))
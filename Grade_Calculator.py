one = float(input("Enter Q1 Grade: "))
two = float(input("Enter Q2 Grade: "))
three = float(input("Enter desired Grade: "))
average = (one + two)/2
Final = (three - average * 0.7) / 0.3
print(f"You need a {Final:.1f} on your final")
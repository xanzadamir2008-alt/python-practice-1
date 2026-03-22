# a) Input & Variables
customer = input("Enter customer name: ")
item1 = input("Enter name of item 1: ")
price1 = float(input("Enter price of item 1 (KZT): "))
item2 = input("Enter name of item 2: ")
price2 = float(input("Enter price of item 2 (KZT): "))
people = int(input("Enter number of people: "))

# b) Calculations
subtotal = price1 + price2
tip = 0.10 * subtotal
total = subtotal + tip
per_person = total / people

# c) Formatted Output
print("=" * 30)
print("          CAFE BILL")
print("=" * 30)
print(f"Customer : {customer}")
print(f"{item1} : {price1:.1f} KZT")
print(f"{item2} : {price2:.1f} KZT")
print("-" * 30)
print(f"Subtotal : {subtotal:.1f} KZT")
print(f"Tip (10%) : {tip:.1f} KZT")
print(f"Total : {total:.1f} KZT")
print(f"Per person : {per_person:.1f} KZT")
print("=" * 30)

# d) Comparison
print("Tip included:", tip > 0)
print("Bill over 5000 KZT:", total > 5000)

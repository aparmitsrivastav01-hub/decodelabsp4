meal = str(input("Meal name: "))
number = int(input("Number of plates: "))
rate = float(input("Rate per plate in rupees: "))
subsidy = float(input("Resident subsidy rate in percent: "))

sub_total = number * rate
resident_sub = sub_total * (subsidy / 100)
final_amount = sub_total - resident_sub

print(f"Meal: {meal}")
print(f"Plates: {number}")
print(f"Rate: ₹{rate:.2f}")
print(f"Gross: ₹{sub_total:.2f}")
print(f"Resident Subsidy @ {subsidy:.2f}%: ₹{resident_sub:.2f}")
print(f"Net Payable: ₹{final_amount:.2f}")
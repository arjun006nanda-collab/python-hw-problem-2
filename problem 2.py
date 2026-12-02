#water tank monitoring
water = int(input("Enter water level percentage: "))
if water == 0:
    print("Empty Tank")
elif water <= 25:
    print("Low Water")
elif water <= 75:
    print("Medium Water")
elif water < 100:
    print("High Water")
elif water == 100:
    print("Tank Full")
else:
    print("Invalid Percentage")
    
#parking fee
hours = int(input("Enter parking hours: "))

if hours <= 2:
    fee = hours * 30
elif hours <= 5:
    fee = (2 * 30) + (hours - 2) * 50
else:
    fee = (2 * 30) + (3 * 50) + (hours - 5) * 40

print("Total Parking Fee:", fee)
#insurance
age = int(input("Enter your age: "))

if age < 18:
    print("Not Eligible")
elif age <= 30:
    print("Premium: Rs.5000")
elif age <= 45:
    print("Premium: Rs.7000")
elif age <= 60:
    print("Premium: Rs.10000")
else:
    print("Not Eligible")

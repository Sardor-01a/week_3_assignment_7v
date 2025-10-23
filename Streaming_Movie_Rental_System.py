print("=== Streaming Movie Rental System ===")
print("Enter rental period: 24hour, 48hour, or weekly")
print("Type 'done' when finished selecting movies")
hour24=3.99
hour48=5.99
weekly=8.99
total=0.00
while  True:
    day_type=input("Enter day type for one hour(24hour, 48hour, weekly or [done]):")
    if day_type == "done":
        break
    elif day_type == "24hour":
        price=hour24
        total += price
        print(f"current price:{hour24}")
        print(f"Current total:{total}")
    elif day_type == "48hour":
        price=hour48
        total += price
        print(f"Current price: {hour48}")
        print(f"Current total:{total}")
    elif day_type == "weekly":
        price=weekly
        total += price
        print(f"Current price: {weekly}")
        print(f"Current total:{total}")
    else:
        print("Error!") 
        continue

subtotal= total
if subtotal>25.00:
    discount=3.50
else:
    discount=0
final_total=subtotal-discount

    #currrent total
print(f"Current total: (total += price)")
print("=== Streaming Movie Rental System ===")
print(f"Price: ${price}")
print(f"Current total: {total}")
print(f"Final Total:(Discount for more than 25.00 is 3.50){final_total}")
print("Thank you for your rental!")
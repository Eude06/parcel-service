def parcel_type(weight):
    if weight <= 2:
        return "Small"
    elif weight <= 5:
        return "Medium"
    else:
        return "Large"

def shipping_cost(parcel):
    clean_parcel = parcel.strip().capitalize()
    if clean_parcel == "Small":
        return 50
    elif clean_parcel == "Medium":
        return 80
    elif clean_parcel == "Large":
        return 120
    else:
        raise ValueError(f"Unknown parcel category: {parcel}")

weight = float(input("Enter parcel weight (kg): "))

parcel = parcel_type(weight)
cost = shipping_cost(parcel)

print("\n--- Parcel Delivery Summary ---")
print(f"Parcel Category: {parcel}")
print(f"Total Shipping Fee: R{cost:.2f}")
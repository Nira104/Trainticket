import random

# Train details
train_name = "Chennai Express"
train_number = "12622"

# Ticket prices
PRICE_AC = 1500
PRICE_SLEEPER = 800
GST_PERCENT = 5  # 5%

# Passenger details
num_passengers = int(input("Enter number of passengers: "))
passengers = []

for i in range(num_passengers):
    print(f"\n--- Passenger {i+1} Details ---")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    aadhar = input("Enter Aadhaar Number (12 digits): ")
    mobile = input("Enter Mobile Number (10 digits): ")

    # Aadhaar check
    if len(aadhar) != 12 or not aadhar.isdigit():
        print("❌ Invalid Aadhaar! Please enter 12 digits.")
        continue

    # Mobile check
    if len(mobile) != 10 or not mobile.isdigit():
        print("❌ Invalid Mobile! Please enter 10 digits.")
        continue

    # OTP verification
    otp = random.randint(1000, 9999)
    print(f"🔐 OTP sent to {mobile}: {otp}")
    user_otp = int(input("Enter OTP: "))
    if user_otp != otp:
        print("❌ OTP Verification Failed!")
        continue

    # Ticket allocation
    if age > 60:
        berth = "Lower Berth"
    else:
        berth = "Any"

    # Class choice
    print("Choose Class: 1. AC  2. Sleeper")
    choice = int(input("Enter choice (1/2): "))
    if choice == 1:
        ticket_type = "AC"
        price = PRICE_AC
    else:
        ticket_type = "Sleeper"
        price = PRICE_SLEEPER

    # Save passenger details
    passengers.append({
        "Name": name,
        "Age": age,
        "Aadhaar": aadhar,
        "Mobile": mobile,
        "Ticket Type": ticket_type,
        "Berth": berth,
        "Price": price
    })

# Final ticket summary
print("\n===============================")
print(f" Train: {train_name} ({train_number})")
print("===============================")

total = 0
for p in passengers:
    print(f"\nPassenger: {p['Name']}")
    print(f" Age: {p['Age']} | Aadhaar: {p['Aadhaar']}")
    print(f" Mobile: {p['Mobile']}")
    print(f" Ticket: {p['Ticket Type']} | Berth: {p['Berth']}")
    print(f" Price: ₹{p['Price']}")
    total += p['Price']

# GST calculation
gst = (total * GST_PERCENT) / 100
final_amount = total + gst

print("\n===============================")
print(f"Total Amount: ₹{total}")
print(f"GST ({GST_PERCENT}%): ₹{gst:.2f}")
print(f"Final Payable: ₹{final_amount:.2f}")
print("===============================")
print("✅ Booking Successful! Have a safe journey 🚆")

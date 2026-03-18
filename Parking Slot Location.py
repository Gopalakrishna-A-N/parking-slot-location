parking_slots = (
    ("Floor 1", "A1"),
    ("Floor 1", "A2"),
    ("Floor 1", "A3"),
    ("Floor 2", "B1"),
    ("Floor 2", "B2")
)

while True:
    print("\n1. Show All Slot Locations")
    print("2. Search Slot by Number")
    print("3. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        print("\nParking Slot Locations:")
        for i in range(len(parking_slots)):
            floor, slot = parking_slots[i]
            print("Slot", i+1, "- Floor:", floor, "Slot ID:", slot)

    elif choice == 2:
        num = int(input("Enter slot number: "))
        if 1 <= num <= len(parking_slots):
            floor, slot = parking_slots[num-1]
            print("Slot", num, "Location -> Floor:", floor, "Slot ID:", slot)
        else:
            print("Invalid slot number")

    elif choice == 3:
        break

    else:
        print("Invalid choice")
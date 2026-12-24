# BMS (Battery Management System)
battery=int(input("Enter the battery percentage: "))
charging=input("Is the battery charging? (yes/no): ")
health=input("Enter the battery health (good/fair/poor): ")

if battery < 20:
    print("Battery is low. Please charge your device.")
elif battery < 30:
    print("Battery is getting low. Consider charging soon.")
elif battery < 50:
    print("Battery is at a moderate level.")
elif battery < 80:
    print("Battery is at a good level.")
elif battery < 100:
    print("Battery is at a high level.")
else:
    print("Invalid battery percentage")

#charging status
if charging.lower() == "yes":
    print("Battery is charging.")
elif charging == "no":
    print("Battery is not charging.")

else:
    print("Invalid for charging status")

#battery condition
if battery == 100 or charging == "yes":
    print("Battery is in good condition.")
if battery != 100:
    print("Battery is not fully charged.")
    

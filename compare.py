storage_used=int(input("Enter the percentage of storage used: "))

if storage_used > 90:
    print("Warning: Storage is almost full!")

if storage_used == 100:
    print("Storage is full. Please free up some space.")

elif storage_used > 80:
    print("Storage is getting full.")

else:
    print("Storage is fine.")
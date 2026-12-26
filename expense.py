expenses = []

while True:
    print("       --EXPENSE TRACKER--       ")
    print(" 1. Add Expense")
    print(" 2. View All Expenses")
    print(" 3. Search Expenses")
    print(" 4. Delete Expenses")
    print(" 5. Exit")

    ch = int(input("\nEnter your choice:"))

    if ch == 1:
        a = float(input("Enter amount:"))
        expenses.append(a)
        print("Expense added")

    elif ch == 2:
        print("Expenses:", expenses)

    elif ch == 3:
        def search(b, key):
            for i in range(len(b)):
                if b[i] == key:
                    print("Amount found:", b[i], "at index", i)
                else:
                    print("Amount not found!")
        b = expenses
        key = float(input("Enter the amount to search:"))
        print(search(b,key))

    elif ch == 4:
        d = float(input("Enter the amount to be deleted:"))

        if d in expenses:
            expenses.remove(d)
            print("Amount deleted!")
        else:
            print("Amount not found!")

    elif ch == 5:
        print(" GoodBye! ")
        print(" Tracker Exited.. ")
        break

    else:
        print("Invalid choice!")
        print("Please try again..")
    
    


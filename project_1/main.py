# Expence  Tracker Project


expensesList = [] # list of expenses in form of dictionary
print("Welcome to Expense Tracker : khrcha kam kiya karo ")

while True:
    print("===MENU===")
    print("1. Add Expense")
    print("2. View All Expense")
    print("3. View Total Kharha")
    print("4. Exit")

    choice = int(input("please Enter Your Choice : "))

# ADD Expense    
    if(choice ==1):
        date = input("Kis date par khrcha kiya tha?")
        category = input("kis type ka khrcha kiya? (Food, Travel, Makeup, Books)")
        description = input("Aur detail dedo")
        amount = float(input("Enter the amount: "))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }
        expensesList.append(expense)
        print("\n DONE bro. Expense is added successfully")
# 2. VIEW ALL EXPENSES
    elif(choice == 2):
        if(len(expensesList)==0 ):
            print("No Expenses Added. Jao pehle khrcha karo. ")
        else:
            print("==== ye y apka sera expense ====")
            count = 1
            for eachKharcha in expensesList:
                print(f"Kharcha Number {count} -> {eachKharcha["date"]}, {eachKharcha["category"]}, {eachKharcha["description"], {eachKharcha["amount"]}}")
                count = count + 1



# 3 View Total Spending
    if(choice == 3):
        total = 0
        for eachKharcha in expensesList:
            total = total + eachKharcha["amount"]
        print("\n TOTAL KHRCHA = ", total)


#4. EXIT
    elif(choice == 4):
        print("Thanks aapne humera system used kiya")
        break

    else:
        print("INVALID CHOICE. TRY AGAIN")






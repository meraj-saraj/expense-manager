#تابع نمایش منو
def show_menu():
    print("\n==========Expense Manager=========\n")
    print("1.Add Expense\n2.show Expenses\n3.Delete Expense\n4.Edit expense\n5.Search\n6.Report\n7.Exit\n")
    choice = input("Enter your request: ").strip()

    return choice

def search_menu():
    print("\n==========Search menu=========\n")
    print("1.by title\n2.by category\n")
    choice = input("Enter your request: ").strip()
    return choice

def report_menu():
    print("\n=========Report=========\n")
    print("1.min expense amount\n2.max expense amount\n3.Total all expenses\n4.Full report category\n\n")
    choice = input("Enter your request : ")
    return choice

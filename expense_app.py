from expense_manager import ExpenseManager
from file_manager import FileManager
from helpers import get_user_input
from helpers import get_positive_integer
from helpers import get_none_empty_text
from menu import show_menu
from menu import search_menu
from menu import report_menu



#کلاس مدیریت برنامه
class ExpenseApp:
    def __init__(self):
        self.manager = ExpenseManager()
        self.file_manager = FileManager("expenses.txt")
        self.load_expenses()

#تابع لود هزینه های ثبت شده
    def load_expenses(self):
        self.file_manager.load_from_file(self.manager)
        self.manager.update_next_id()

#تابع اضافه کردن هزینه به لیست
    def add_expense(self,expense_info):
        expense = self.manager.create_expense(expense_info)
        self.manager.add_expense(expense)
        self.file_manager.save_expense(expense)
        return True


#تابع حذف هزینه از لیست و فایل ذخیره هزینه ها
    def delete_expense(self,expense_id):
        is_successfull=self.manager.delete_expense_by_id(expense_id)
        if is_successfull:
            self.file_manager.save_all_expenses(self.manager.get_all_expenses())
            return True
        return False
    
#تابع ویرایش هزینه
    def edit_expense(self,expense_id,expense_info):
        is_edit = self.manager.edit_expense_by_id(expense_id,expense_info)
        if is_edit:
            self.file_manager.save_all_expenses(self.manager.get_all_expenses())
            return True
        return False

#تابع نمایش پیام مناسب
    def show_message(self,is_done,request):
        if is_done:
            print(f"\n{request} is done.\n")
        else:
            print("\nRequest not executed.\n")

#تابع نمایش اطلاعات شی
    def show_expense_info(self,expenses):
        if not expenses :
            print("No expenses found.")
            return
        for expense in expenses:
            print(expense)

#تابع هندل اضافه کردن هزینه
    def handle_add_expense(self):
        expense_info = get_user_input()
        is_added=self.add_expense(expense_info)
        self.show_message(is_added,"add")

#تابع هندل نمایش هزینه ها
    def handle_show_expenses(self):
        expenses=self.manager.show_all_expenses()
        self.show_expense_info(expenses)

#هندل پاک کردن هزینه
    def handle_delete_expense(self):
        expense_id = get_positive_integer("expense id")
        is_delete=self.delete_expense(expense_id)
        self.show_message(is_delete,"delete")

#تابع هندل ویرایش هزینه
    def handle_edit_expense(self):
        expense_id = get_positive_integer("expense id")
        expense = self.manager.search_expense_by_id(expense_id)
        if expense is not None:
            expense_info = get_user_input()
            is_edit = self.edit_expense(expense_id,expense_info)
            self.show_message(is_edit,"edit")
            return
        else:
            print("Expense not found.")

#تابع هندل جستجو

    def handle_search(self):
        search_by = search_menu()
        if search_by == "1":
            title = get_none_empty_text("title")
            same_title = self.manager.search_by_title(title)
            self.show_expense_info(same_title)
        elif search_by == "2":
            category = get_none_empty_text("category")
            same_category = self.manager.search_by_category(category)
            self.show_expense_info(same_category)
        else:
            print("Invalid request.")

#هندل گزارش هزینه ها
    def display_expenses(self,target_expenses):
        if target_expenses is not None:
            for expense in target_expenses:
                print(expense)
        else:
            print("Expense not found.")

#تابع نمایش مجموع مقدار هزینه ها
    def show_total(self):
        total =self.manager.total_expenses()
        print(f"\nTotal expenses : {total}\n")

#تابع نمایش هزینه های درخواستی کاربر
    def show_min_expense(self,expenses,message):
            request_expenses = self.manager.find_min_expense(expenses)
            print(message)
            self.display_expenses(request_expenses)

#تابع نمایش هزینه های درخواستی کاربر
    def show_max_expense(self,expenses,message):
            request_expenses = self.manager.find_max_expense(expenses)
            print(message)
            self.display_expenses(request_expenses)

#تابع گزارش کامل هر دسته بندی
    def full_reporet_category(self,categoreies_dict):
        for item in categoreies_dict:
            category_total = sum(expense.amount for expense in categoreies_dict[item])
            print(f"\n*****Category title: {item}*****\n")
            for expense in categoreies_dict[item]:
                print(expense)
                print("___________________________")
            print(f"\n*****{item} total : {category_total}*****\n")
            print("***********************************")
            self.show_min_expense(categoreies_dict[item],f"\n*****Min amount expense in {item}*****")
            print("___________________________")
            self.show_max_expense(categoreies_dict[item],f"\n*****Max amount expense in {item}*****")
            print("***********************************")


#تابع گزارش های هزینه ها
    def handle_report(self):
        report_item = report_menu()
        if report_item == "1":
            self.show_min_expense(self.manager.get_all_expenses(),"\n*****Min amount expense*****")

        elif report_item == "2":
            self.show_max_expense(self.manager.get_all_expenses(),"\n*****Max amount expense*****")

        elif report_item == "3":
            self.show_total()

        elif report_item == "4":
            expenses = self.manager.get_all_expenses()
            categories_item = self.manager.create_categories_set(expenses)
            categories_dict = self.manager.create_categories_dict(categories_item,expenses)
            self.full_reporet_category(categories_dict)
        else:
            print("Invalid request.")


        
#تابع اجرای برنامه
    def run(self):
        while True:
            choice = show_menu()

            if choice == "1":
                self.handle_add_expense()

            elif choice == "2":
                self.handle_show_expenses()

            elif choice == "3":
                self.handle_delete_expense()

            elif choice == "4":
                self.handle_edit_expense()

            elif choice == "5":
                self.handle_search()

            elif choice == "6":
                self.handle_report()


            elif choice == "7":
                print("Exit...\n\n")
                return
            else:
                print("\nInvalid request.\n")

            
        
















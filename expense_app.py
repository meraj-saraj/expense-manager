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
        if expenses == []:
            print("No expenses found.")
        for expense in expenses:
            print(expense)

#تابع اجرای برنامه
    def run(self):
        while True:
            choice = show_menu()
            if choice == "1":
                expense_info = get_user_input()
                is_added=self.add_expense(expense_info)
                self.show_message(is_added,"add")

            elif choice == "2":
                expenses=self.manager.show_all_expenses()
                if expenses == []:
                    print("No expense found.")
                else:
                    self.show_expense_info(expenses)

            elif choice == "3":
                expense_id = get_positive_integer("expense id")
                is_delete=self.delete_expense(expense_id)
                self.show_message(is_delete,"delete")

            elif choice == "4":
                expense_id = get_positive_integer("expense id")
                expense_info = get_user_input()
                is_edit = self.edit_expense(expense_id,expense_info)
                self.show_message(is_edit,"edit")

            elif choice == "5":
                search_by = search_menu()
                if search_by == "1":
                    title = get_none_empty_text("title")
                    same_title = self.manager.search_by_title(title)
                    self.show_expense_info(same_title)

                elif search_by == "2":
                    category = get_none_empty_text("category")
                    same_category = self.manager.search_by_category(category)
                    self.show_expense_info(same_category)
            elif choice == "6":
                total =self.manager.total_expenses()
                print(f"\nTotal expenses : {total}\n")

            elif choice == "7":
                report_item = report_menu()
                if report_item == "1":
                    min_expenses = self.manager.find_min_expense()
                    if min_expenses is not None:
                        for expense in min_expenses:
                            print(expense)
                    else:
                        print("Expense not found.")

                if report_item == "2":
                    max_expenses = self.manager.find_max_expense()
                    if max_expenses is not None:
                        for expense in max_expenses:
                            print(expense)
                    else:
                        print("Expense not found.")

            elif choice == "8":
                print("Exit...\n\n")
                return

            
        





















            # elif choice == "5":
            #     category = get_none_empty_text("category")
            #     same_category = self.manager.search_by_category(category)
            #     self.show_expense_info(same_category)
from expense import Expense




class FileManager:
    def __init__(self,file_name):
        self.file_name = file_name

#تابع ذخیره هزینه در یک فایل
    def save_expense(self,expense):
        text = expense.to_file_string()
        with open (self.file_name,"a")as file:
            file.write(text)
        return True
    
#تابع خواندن فایل 
    def read_file(self):
        try:
            with open (self.file_name,"r") as file:
                expenses = file.readlines()
                return expenses
        except FileNotFoundError:
            return []


#تابع تبدیل خطوط فایل به شی
    def load_from_file(self,manager):
        expenses = self.read_file()
        if len(expenses) == 0:
            print("Expense not found.")
        else:
            for item in expenses:
                expense = item.strip().split(",")
                expense_id =  int(expense[0])
                title = expense[1]
                amount = float(expense[2])
                category = expense[3]
                date = expense[4]
                payment_method = expense[5]
                location = expense[6]
                note = expense[7]
                expense_object = Expense(expense_id,title,amount,category,date,payment_method,location,note)
                manager.add_expense(expense_object)
        
#تابع ذخیره تمام هزینه ها
    def save_all_expenses(self,expenses):
        with open(self.file_name,"w") as file:
            for expense in expenses:
                text = expense.to_file_string()
                file.write(text)
            


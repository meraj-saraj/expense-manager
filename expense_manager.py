from helpers import*
from expense import Expense


class ExpenseManager:
    next_id = 1
    def __init__(self):
        self.expenses=[]
#        '''اضافه کردن یک هزینه به لیست هزینه ها'''
    def add_expense(self,expense):
        self.expenses.append(expense)
    
#تابع لیست هزینه ها
    def get_all_expenses(self):
        return self.expenses
    
#تابع جستجوی شی بر اساس شناسه
#ورودی:شناسه هزینه
#خروجی : هزینه با شناسه مورد نظر
    def search_expense_by_id(self,expense_id):
        for expense in self.expenses:
            if expense.id == expense_id:
                return expense
        return None
        

#        '''حذف یک هزینه با استفاده از شناسه
#        ورودی:شناسه هزینه
#       خروجی:درصورت وجود هزینه درست 
#        ودر غیر این صورت اشتباه'''
    def delete_expense_by_id(self,expense_id):
        found = False
        expense = self.search_expense_by_id(expense_id)
        if expense != None:
            found = True
            self.expenses.remove(expense)
        return found
    
#      '''نمایش تمام هزینه ها'''
    def show_all_expenses(self):
        if len(self.expenses) == 0 :
            return []
        return self.expenses


#تابع ایجاد هزینه
    def create_expense(self,expense_info):
        expense_id = ExpenseManager.next_id
        ExpenseManager.next_id +=1
        title,amount,category,date,payment_method,location,note = expense_info
        expense = Expense(expense_id,title,amount,category,date,payment_method,location,note) 
        
        return expense
    
#تابع به روزرسانی شناسه هزینه
    def update_next_id(self):
        max_id = 0
        for expense in self.expenses:
            if expense.id > max_id:
                max_id = expense.id
        ExpenseManager.next_id = max_id + 1

#تابع ویرایش یک هزینه
    def edit_expense_by_id(self,expense_id,expense_info):
        expense = self.search_expense_by_id(expense_id)
        if expense is not None:
            expense.title,expense.amount,expense.category,expense.date,expense.payment_method,expense.location,expense.note = expense_info
            return True
        return False

#تابع جستجو بر اساس دسته بندی
    def search_by_category(self,category):
        expenses_same_category = [expense for expense in self.expenses if expense.category == category]
        return expenses_same_category 

#تابع جستجو بر اساس عنوان
    def search_by_title(self,title):
        expenses_same_title = [expense for expense in self.expenses if expense.title == title]
        return expenses_same_title

#تابع حاصل جمع تمام هزینه ها
    def total_expenses(self):
        total = sum(expense.amount for expense in self.expenses)
        return total
#تابع برای پیدا کردن کمترین هزینه
    def find_min_expense(self,expenses):
        if len(self.expenses) == 0:
            return None
        else:
            min_amount = min(expense.amount for expense in expenses)
            min_amount_expenses =[expense for expense in expenses if expense.amount == min_amount]
            return min_amount_expenses
    

#تابع پیدا کردن بیشترین هزینه
    def find_max_expense(self,expenses):
        if len(self.expenses) == 0:
            return None
        else:
            max_amount = max(expense.amount for expense in expenses)
            max_amount_expenses =[expense for expense in expenses if expense.amount == max_amount]
            return max_amount_expenses


#تابع ایجاد ست دسته بندیها
    def create_categories_set(self,expenses):
        categories_set = set(expense.category for expense in expenses)
        return categories_set
    

#تابع برای ایجاد دیکشنری برای هر دسته بندی
    def create_categories_dict(self,categories,expenses):
        categories_dict = {}
        for category in categories:
            category_same = []
            for expense in expenses:
                if category == expense.category:
                    category_same.append(expense)
            categories_dict[category]=category_same
        return categories_dict
    



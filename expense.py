

#کلاس هزینه
class Expense:
    def __init__(self,expense_id,expense_title,amount,category,date,payment_method,location,note):
        self.id = expense_id
        self.title = expense_title
        self.amount = amount
        self.category = category
        self.date = date
        self.payment_method = payment_method
        self.location = location
        self.note = note

#        '''نمایش اطلاعات هزینه'''

    def __str__(self):
        return f"""
Expense id : {self.id}
Title : {self.title}
Amount : {self.amount}
Category : {self.category}
Date : {self.date}
Payment method : {self.payment_method}
Location : {self.location}
Note : {self.note}"""
    
#تابع برای تبدیل شی به رشته
    def to_file_string(self):
        return f"{self.id},{self.title},{self.amount},{self.category},{self.date},{self.payment_method},{self.location},{self.note}\n"
    

#تابعی برای گرفتن یک عدد مثبت. ورودی :اسم متغیر  خروجی:یک عدد اعشاری مثبت
def get_positive_float(field_name):
    while True:
        num = input(f"Enter {field_name}:")
        try:
            num =float(num)
            if num > 0:
                return num
            else:
                print(f"{field_name} must be positive number!")
        except ValueError:
            print(f"{field_name} must be a number!")


#تابعی برای گرفتن یک عدد مثبت. ورودی :اسم متغیر  خروجی:یک عدد صحیح مثبت

def get_positive_integer(field_name):
    while True:
        num = input(f"Enter {field_name}:")
        try:
            num =int(num)
            if num > 0:
                return num
            else:
                print(f"{field_name} must be positive number!")
        except ValueError:
            print(f"{field_name} must be a number!")

#تابعی برای گرفتن یک عدد در یک رنج مشخص.ورودی:نام متغیر و عدد پایان رنج.خروجی:یک عدد صحیح بین صفر و یک عدد دلخواه
def get_integer_in_range(field_name,min_value,max_value):
    while True:
        user_input = input(f"Enter {field_name}: ")
        try:
            num = int(user_input)
            if min_value<=num<=max_value:
                return num
            else:
                print(f"{field_name} must be between {min_value} and {max_value}.")
        except ValueError:
            print(f"{field_name} must be a number.")


#تابع برای گرفتن تاریخ .ورودی:ندارد.خروجی:یک رشته شامل تاریخ
def get_date():
    year = get_integer_in_range("year",1400,1405)
    month = get_integer_in_range("month",1,12)
    if month <= 6:
        day = get_integer_in_range("day",1,31)
    elif month <= 11:
        day= get_integer_in_range("day",1,30)
    else:
        day= get_integer_in_range("day",1,29)

    return f"{year}/{month}/{day}"


#تابع برای گرفتن ورودی کاربر.ورودی:اسم متغیر.خروجی:ورودی کاربر درصورت خالی نبودن
def get_none_empty_text(field_name):
    while True:
        user_input = input(f"Enter {field_name}: ").strip()
        if user_input != "":
            return user_input
        else:
            print(f"{field_name} must not be empty!")



def get_user_input():
    expense_title = get_none_empty_text("title")
    expense_amount = get_positive_float("amount")
    expense_category = get_none_empty_text("category")
    expense_date = get_date()
    payment_method = get_none_empty_text("payment method")
    location = "_"
    note = "_"

    return (expense_title,expense_amount,expense_category,expense_date,payment_method,location,note)
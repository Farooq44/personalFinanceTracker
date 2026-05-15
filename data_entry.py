# this file was crerated, so that i have a place where i can write all of the functions
# related to getting information from the user
# helps to keep my main file little bit cleaner😁


from datetime import datetime

date_format = "%d-%m-%Y"
CATEGORIES = {"I":"Income", "E":"Expense"}

# here, "prompt" --> is what we're going to ask the user to input before they give us the date

def get_date(prompt, allow_default= False):
    date_str = input(prompt)
    if allow_default and not date_str:
        return datetime.today().strftime("%d-%m-%Y") #this is the format to specify the way we want to get the date

    try:
        valid_date = datetime.strptime(date_str, "%d-%m-%Y")
        return valid_date.strftime("%d-%m-%Y") #this cleans up the date that the user type in and gives it to thhe user in the format that the user needs
    except ValueError:
        print("Invalid date format. please enter the date in 'dd-mm-yyyy' format")
        return get_date(prompt, allow_default)



def get_amount():
    try:
        amount = float(input("Enter the amount: "))
        if amount <= 0:
            raise ValueError("amount must be a non-negative non-zero value.")
        return amount
    except ValueError as e:
        print(e)
        return get_amount()


def get_category():
    category = input("Enter the Category (I for income and 'E' for Expense): ").upper()
    if category in CATEGORIES:
        return CATEGORIES[category]
    print("Invalid category. Please enter 'I' for 'Income' and 'E' for 'Expense'.")
    return get_category()


def get_description():
    return input("Enter a description (optional): ")
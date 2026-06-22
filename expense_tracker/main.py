# Project: Personal Expense Tracker (CLI)
# Build a command-line application that lets users record and analyze expenses.

# from io import 
import json

EXPENSE_FILE = "expense.json"


class Expense:
    item: str
    cost: float
    category: str

    def __init__(self, item, cost, category):
        self.item = item
        self.cost = cost
        self.category = category


    def add_expense(expenses):
        item = input("\nEnter name: ")
        cost = input("\nEnter cost: ")
        category =  input("\nEnter category: ")
        expense = Expense(item, cost, category)
        if expenses:
            expenses.append(expense)
        else:
            expenses = [{expense}]
        if save_expense_to_json(expense):
            print("\nYour expense has been saved")
        else:
            print("\nItem already exists.")
        
        return


    def list_expense():
        item = input("\nWhat item you want to list?")
        item.get_item_from_json()
        
        return


    def show_total_spending():
        expense_file = EXPENSE_FILE
        total_cost = 0
        with open(expense_file, "r") as file:
            expense = file.read()
        
        for n in expense:
            total_cost = n["cost"] + total_cost 
        
        if total_cost > 0:
            return total_cost
        else:
            print("\nNo expense yet")

    def show_spending_by_category():
        category = input("\n Which category total spending you want to see: ")

        return category.get_total_spending_by_category

    @property
    def get_total_spending_by_category(category):
        expense_file = EXPENSE_FILE
        total_cost = 0
        with open(expense_file, "r") as file:
            expense = file.read()
        for n in expense:
            if n["category"] == category:
                total_cost += n["cost"]
        
        return total_cost
        
    @property
    def get_item_from_json(item):
        expense_file = EXPENSE_FILE
        with open(expense_file, "r") as file:
            existing_expenses = file.read()
            if item in existing_expenses["item"]:
                item_dict = existing_expenses["item"]
                cost = item_dict["cost"]
                category = item_dict["category"]
    
        if cost and category:
            print(f"\nItem: {item} \nCost: {cost} \nCategory: {category}")
        else:
            print(f"\n{item} was not found. Restart your search")
        
        return

def main():
    expenses = load_json()
    user_input = input("What to do you want to do? :")
    
    match user_input:
        case "add expense":
            Expense.add_expense(expenses)
        case "list":
            Expense.list_expense(expenses)
        case "show spending":
            Expense.show_total_spending(expenses)
        case "show spending by category":
            Expense.show_spending_by_category(expenses)
    return


def load_json():
    expenses: json
    
    try:
        with open(EXPENSE_FILE, 'r', encoding="utf-8") as file:
            expenses = json.load(file)
            print(f" ****** read expenses {expenses} *********")
            return expenses
    except:
        print("\nFile is empty, so creating json structure")
        expenses = [
                        {
                            "item": "mock",
                            "cost": 10,
                            "category": "None"
                        }
                    ]
        with open(EXPENSE_FILE, 'w', encoding="utf-8") as file:
            json.dump(expenses, file, indent=4)
            print(f" ****** read expenses {expenses} *********")
            return expenses



def save_expense_to_json(expenses):
    with open(EXPENSE_FILE, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)
    with open(EXPENSE_FILE, "r", encoding="utf-8") as file:
        existing_expenses = json.load(file)
        print(f"\n******added expense {existing_expenses} *******")
    return True


def covert_data_to_json(expense):
    return


if __name__ == '__main__':
    main()



# [
#     {
#         "item": "coffee",
#         "cost": 10,
#         "category": "food"
#     }
# ]
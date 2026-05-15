import pandas as pd
import csv 
from datetime import datetime
from data_entry import get_amount,get_category,get_date,get_description
import matplotlib.pyplot as plt

class CSV:
    CSV_FILE = "finance_data.csv"
    COLUMNS = ["date", "amount", "category", "description"]
    FORMAT = "%d-%m-%Y"

    @classmethod
    def initialize_csv(cls):
        try:
            pd.read_csv(cls.CSV_FILE)
        except FileNotFoundError:
            df = pd.DataFrame(columns= cls.COLUMNS)
            df.to_csv(cls.CSV_FILE, index=False)
    

    @classmethod
    def add_entry(cls, date, amount, category,description):
        new_entry = {
            "date": date,
            "amount": amount,
            "category": category,
            "description" : description
        }
        # this line is a context manager which was started "WITH"
        with open(cls.CSV_FILE, "a", newline="") as csvfile:
                  writer = csv.DictWriter(csvfile, fieldnames=cls.COLUMNS)
                  writer.writerow(new_entry)
                  print("Entry added Successfully")

    @classmethod
    def get_transactions(cls, start_date, end_date):
        df = pd.read_csv(cls.CSV_FILE)
        df["date"] = pd.to_datetime(df["date"], format=CSV.FORMAT, errors="coerce")
        start_date = datetime.strptime(start_date, CSV.FORMAT)
        end_date = datetime.strptime(end_date, CSV.FORMAT)

        mask = (df["date"] >= start_date) & (df["date"] <= end_date)
        filtered_df = df.loc[mask]  #helps in locating all of these in rows

        if filtered_df.empty:
            print("No transaction found in the given date range")
        else:
            print(f"Transactions from {start_date.strftime(CSV.FORMAT)} to {end_date.strftime(CSV.FORMAT)}")
            print(filtered_df.to_string(index=False, formatters={"date": lambda x: x.strftime(CSV.FORMAT)}))
            total_income = filtered_df[filtered_df["category"] == "Income"]["amount"].sum()
            total_expense = filtered_df[filtered_df["category"] == "Expense"]["amount"].sum()
            print("\nSummary:")
            print(f"total Income: ${total_income:.2f}")
            print(f"total expense: ${total_expense:.2f}")
            print(f"Net Savings: ${(total_income - total_expense):.2f}")
        return filtered_df

# writing a function that will call functions which are imported from 'data_entry.py'
# in the order that we want in order to collect our data

def add():
    CSV.initialize_csv()
    date = get_date("Enter the date of the transaction (dd-mm-yyyy) or enter for todays date: ",
                     allow_default=True)
    amount = get_amount()
    category = get_category()
    description = get_description()
    CSV.add_entry(date,amount, category, description)
    

CSV.initialize_csv()
CSV.add_entry("14-05-2026", 758.12,"Income", "Salary")
CSV.get_transactions("01-01-2023", "30-07-2024")
# add()




# if we/they want to plot it and 
# they want to see it on a 'Graph'
# to do that we gonna use "MATPLOTLIB"


def plot_transactions(df):
     df.set_index('date', inplace = True)
    #  now creating two seperate dataframes
    # 1> INCOME df    ||      2> Expense df

     income_df = (
          df[df["category"] == "Income"]
          .resample("D")
          .sum()
          .reindex(df.index, fill_value=0)
          )
     
     expense_df = (
          df[df["category"] == "Expense"]
          .resample("D")
          .sum()
          .reindex(df.index, fill_value=0)
          )
     plt.figure(figsize=(10,5))
     plt.plot(income_df.index, income_df["amount"], label="Income", color='g')
     plt.plot(expense_df.index, expense_df["amount"], label="Expense", color='r')
     plt.xlabel("Date")
     plt.ylabel("Amount")
     plt.title('Income and Expense Over Time')
     plt.legend()
     plt.grid(True)
     plt.show()




def main():
     while True:
          print("\n1. Add a new transaction")
          print("2. View transaction and summary within a date range")
          print("3. Exit")
          choice = input("Enter your choice (1-3): ")

          if choice == "1":
              add()
          elif choice == "2":
              start_date = get_date("Enter the start date (dd-mm-yyyy): ")
              end_date = get_date("Enter the end date (dd-mm-yyyy): ")
              df = CSV.get_transactions(start_date, end_date)
              if input("Do you want to see a plot? (y/n) ").lower() == "y":
                   plot_transactions(df)
          elif choice == "3":
               print("Exiting...")
               break
          else:
               print("Invalid choice. Enter 1,2 or 3.")
            
if __name__ == '__main__':
     main()






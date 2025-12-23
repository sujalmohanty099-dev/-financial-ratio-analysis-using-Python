
sales=float(input("Enter the Sales Amount: "))
expenses=float(input("Enter the Expenses Amount: "))
Net_income = float(input("Enter the Net Income: "))
Revenue = float(input("Enter the Revenue: "))
Shareholders_Equity = float(input("Enter the Shareholders' Equity: "))

Gross_Profit = sales - expenses
Gross_Profit_Margin = (Gross_Profit / Revenue) * 100     
Return_on_Equity = (Net_income / Shareholders_Equity) * 100
Profit_Margin = (Net_income / Revenue) * 100

print("Gross Profit Margin: {:.2f}%".format(Gross_Profit_Margin))
print("Return on Equity: {:.2f}%".format(Return_on_Equity))
print("Profit Margin: {:.2f}%".format(Profit_Margin))


# 5. Personal Finance Calculator
monthly_income = float(input("Enter your monthly income: "))
total_monthly_expenses = float(input("Enter your total monthly expenses: "))
monthly_savings = monthly_income - total_monthly_expenses
simple_annual_interest_rate = 0.05  # 5% annual interest rate

projected_annual_savings = monthly_savings * 12 + (monthly_savings * 12 * simple_annual_interest_rate)
print("Projected annual savings including interest is: {projected_annual_savings}".format(projected_annual_savings=projected_annual_savings))

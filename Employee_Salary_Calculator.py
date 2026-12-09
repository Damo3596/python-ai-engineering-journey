Name = input('Enter employee name: ')
Basic_salary = float(input('Enter employee basic salary: '))
Monthly_allowance = float(input('Enter employee monthly allowance: '))
Monthly_deduction = float(input('Enter employee monthly deduction: '))

Gross_salary = Basic_salary + Monthly_allowance
Net_salary = Gross_salary - Monthly_deduction

print("Employee Name:", Name)
print("Basic Salary:", Basic_salary)
print("Monthly Allowance:", Monthly_allowance)
print("Monthly Deduction:", Monthly_deduction)
print("Gross Salary:", Gross_salary)
print("Net Salary:", Net_salary)
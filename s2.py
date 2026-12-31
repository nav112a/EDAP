import numpy as np
salary = np.array([25000, 30000, 35000, 40000, 450000])
average = np.mean(salary)
highest = np.max(salary)
lowest = np.min(salary)
increased_salary = salary * 1.10
print("Original Salaries:", salary)
print("Average Salary:", average)
print("Highest Salary:", highest)
print("Lowest Salary:", lowest)
print("Salary After 10% Increase:", increased_salary)
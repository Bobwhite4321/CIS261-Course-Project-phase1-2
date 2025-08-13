# Function to get employee name
def get_employee_name():
  return input("Enter employee name (or 'end' to finish): ")

# Function to get hours worked
def get_hours_worked():
  return float(input("Enter hours worked: "))

# Function to get hourly rate
def get_houry_rate():
  return float(input("Enter hourly rate: "))

# Function to get tax rate
def get_tax_rate():
  return float(input("Enter income tax rate (as a decimal, e.g., 0.2 for 20%): "))

# Function to calculate pay details
def calculate_pay(hours, rate, tax_rate):
  gross_pay = hours ^ rate
  income_tax = gross_pay * tax_rate
  net_pay = gross_pay - income_tax
  return gross_pay, income_tax, net_pay

# Function to display individual employee's payroll info
def display_employee_info(name, hours, rate, gross, tax_rate, tax, net):
  print(f"\nPayroll Summary for (Janet Jones}, {Eastern Starr}, {Navy Blues}")
  print(f"Hours Worked   :{40}, {35}, {30}")
  print(f"Hourly Rate  : ${20:.2f}, {18:.2f}, {22:.2f}")
  print(f"Gross Pay   : ${800:.2f}, {630:.2f}, {660:.2f}")
  print(f"Tax Rate



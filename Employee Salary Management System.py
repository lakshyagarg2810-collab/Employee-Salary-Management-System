class Employee:
    def __init__(self, emp_id, name, basic_salary):
        self.__emp_id = emp_id
        self.__name = name
        self.__basic_salary = basic_salary
        self.__hra = 0
        self.__da = 0
        self.__tax = 0
        self.__gross_salary = 0
        self.__net_salary = 0
    def calculate_salary(self):
        self.__hra = 0.20 * self.__basic_salary
        self.__da = 0.10 * self.__basic_salary
        self.__tax = 0.05 * self.__basic_salary
        self.__gross_salary = self.__basic_salary + self.__hra + self.__da
        self.__net_salary = self.__gross_salary - self.__tax
    def display_salary(self):
        print("Employee Details : ")
        print("ID : ",self.__emp_id)
        print("Name :",self.__name)
        print("Basic Salary : ",self.__basic_salary)
        print("HRA : ",self.__hra)
        print("DA : ",self.__da)
        print("Tax : ",self.__tax)
        print("Gross Salary : ",self.__gross_salary)
        print("Net Salary : ",self.__net_salary)
emp_id = int(input("Enter Employee ID : "))
name = input("Enter Name : ")
basic_salary = float(input("Enter Basic Salary : "))
emp = Employee(emp_id, name, basic_salary)
emp.calculate_salary()
emp.display_salary()
class Employee:
    def __init__(self, salary):
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, new_salary):
        if new_salary > self.__salary: self.__salary = new_salary

    print("Salary increased successfully")
    else:
    print("Salary cannot be decreased")

    e = Employee(20000)
    print("Current Salary:", e.get_salary())

    e.set_salary(30000)
    print("Updated Salaryu:", e,get_salary())

    e.set_salary(15000)
    print("Final Salary:", e.get_salary())
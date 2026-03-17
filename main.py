
#4
class Employee:
    company_name = 'Tech Corp'

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    @classmethod
    def change_company(cls, new_name):
        cls.change_company(new_name)

    @staticmethod
    def is_valid_salary(salary):
        if salary > 0:
            return True
        else:
            return False

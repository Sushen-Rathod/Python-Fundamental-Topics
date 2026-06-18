from collections.abc import async_generator
from os import name


class Circle:
    def __init__(self,radius):
        self.radius = radius

    def area(self):
        print("Area of Circle",(22/7)*int(self.radius)*int(self.radius))

    def perimeter(self):
        print("Perimeter of Circle",2*(22/7)*int(self.radius))
c1 = Circle(input('Enter radius of circle: '))
c1.area()
c1.perimeter()






# class Employee:
#     def __init__(self,role,department, salary):
#         self.role = role
#         self.department = department
#         self.salary = salary
#
#
#
# class Engineer(Employee):
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#         super().__init__("Software Developer","IT","1Lpm")
#     def show_details(self):
#         print("Name:",self.name)
#         print("age =",self.age)
#         print("role =",self.role)
#         print("department =",self.department)
#         print("salary =",self.salary)
#
# e1 = Engineer("Rahul Yadav","25")
# e1.show_details()

# class Cars :
#     def __init__(self,brand,model,colour) :
#         self.brand = brand
#         self.model = model
#         self.colour = colour
#
#     def full_name(self) :
#         return f"{self.brand} {self.model} "
#
# class ElectricCar(Cars) :
#     def __init__(self,brand,model,colour,battery_size) :
#         super().__init__(brand,model,colour)
#         self.battery_size = battery_size
#
#
# my_electric_car =ElectricCar("Tesla","S","White","80KW")
# print(my_electric_car.full_name())
# print(my_electric_car.brand, my_electric_car.model, my_electric_car.battery_size)
#
# car_1 =Cars("TOYOTA","Fortuner","Black")
# car_2 =Cars("Mercedes","GLS","White")
# car_3 =Cars("BMW","M4","Red")
# car_4 =Cars("Tata","Safari","Grey")
#
# print(car_1.brand)
# print(car_1.model,car_1.colour,"\n")
#
# print(car_2.brand)
# print(car_2.model,car_2.colour,"\n")
#
# print(car_3.brand)
# print(car_3.model,car_3.colour,"\n")
#
# print(car_1.full_name())









class Teachers:
    def __init__(self,first_name,sec_name,subject,age_t):
        self.first_name = first_name
        self.sec_name = sec_name
        self.subject = subject
        self.age_t  = age_t

    def full_name(self):
        return f"{self.first_name} {self.sec_name}"

T1 = Teachers('Manish','Kumar','Maths',30)
T2 = Teachers('Umesh','Pandey','Physics',34)
T3 = Teachers('Prashant','Mishra','Chemistry',36)

class Students:
    def __init__(self,name,age_s,house,marks): # marks[Phy,Chem,Maths]
        self.name = name
        self.age_s = age_s
        self.house = house
        self.marks = marks


    def show_students_age(self):
        return self.age_s

    def marks_avg(self):
        sum = 0
        for marks in self.marks:
            sum += marks

        return sum/3

s1 = Students('Rahul',15,'Red',[56,58,52])
s2= Students('Karan',16,'Green',[54,52,53])
s3= Students('Aditya',14,'Blue',[51,59,53])

# print('hi',s1.name,'your avg score is',s1.marks_avg())
#
#
# print(T1.full_name(),T1.age_t)
# print(T2.full_name(),T2.age_t,"\n")
#
# print(s1.name,s1.age_s,s1.house)
# print(s2.name,s2.age_s,s2.house)
# print(s3.name,s3.age_s,s3.house,"\n")
#

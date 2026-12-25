class Student:

    year = 2024
    num_of_students = 0

    def __init__(self,name , age):
        self.name = name
        self.age = age
        Student.num_of_students += 1


student1= Student("Patrick",23)
student2= Student("Ryan",24)
student3= Student("Messi",33)

print(Student.year)
print(student2.name)
print(Student.num_of_students)
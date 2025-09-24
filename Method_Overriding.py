class Student():
          def __init__(self,name,dept,grade):
                    self.name=name
                    self.dept=dept
                    self.grade=grade
          def Std(self):
                    pass
class Student1(Student):
          def std(self):
                    print("60 GPA")
class Student2(Student):
          def std(self):
                    print("70 GPA")
a=Student1
a.std(Student)
b=Student2
b.std(Student)

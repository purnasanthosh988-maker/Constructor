     
class Student:
    def __init__(self, name):
        
        self.name = name
        print("constuctor of student:",self.name)
    def display_name(self):
        
        print(f"Student name is: {self.name}")

                              
student1 = Student("s^_^a_n_d<^_^>y")
student1.display_name()

class Student:
    def __init__(self,name,grades,GPAA):
        self.name = name
        self.grades = list(grades)
        self.GPAA = GPAA
    
    def addGrade (self, subject, score):
        if not (0 <= score <= 100):
            print("You are dumb")
            return False
        self.grades.append({"Subject": subject, "Score": score})
        return True
            

    
    def gpa(self):
        if not self.grades:
            return None
        total = sum(g["Score"] for g in self.grades) # Takes the value of the Score key for each entry in the dict
        count = len(self.grades)
        return total/count
        
    def getInfo (self):
        print(f"Student: {self.name} and the GPA: {self.gpa()}")

G1 = Student("John", "","")
G1.addGrade("Science", 57)
G1.addGrade("Bio", 60)
G1.addGrade("English", 100)
G1.addGrade("Math", 200)
G1.getInfo()
G1.gpa()

class student:
    def __init__(self,name,grade="A+"):
        self.name=name
        self.grade=grade
    def display(self):
        print(self.grade,self.name)

    
s1=student("anna","A")
print(s1.display)
s1.grade="B"
print(s1.grade,s1.name)
s2=student("abc")

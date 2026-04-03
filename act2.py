class person:
    def __init__(self, name, idnumber):
        self.name = name
        self.idnumber = idnumber
    def display (self):
        print(self.name)
        print(self.idnumber)

class employee(person):
    def __init__(self, name, idnumber, salary, post):
        self.salary = salary
        self.post = post
        person.__init__(self, name, idnumber)

a = employee('Rahul', 886012, 200000, "Intern")
b= employee('Suresh', 886013, 300000, "Manager")
c= employee('Ramesh', 886014, 400000, "CEO")
d= employee('Samuel', 886015, 500000, "Director")
a.display()
b.display()
c.display()
d.display()
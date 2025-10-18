#Write a program to create a parent class Person (attributes - name, id number) with a method display to display the attributes. Next, create a child class Employee (attributes - name, id number, salary, post). Access the attributes of parent class in child class. Then, create an object for child class and call the display method to display the name and id number.

class person:
    def __init__(self, name, id_number):
        self.name = name
        self.id_number = id_number

    def display(self):
        print("name:", self.name, "id number:", self.id_number)

class Employee(person):
    def __init__(self, name, id_number, salary, post):
        person.__init__(self,name,id_number)
        self.salary = salary
        self.post = post
    def display(self):
        print("salary:", self.salary, "post:", self.post)
        person.display(self)
obj = Employee("Mary", 12345, 50000, "Manager")
obj.display()
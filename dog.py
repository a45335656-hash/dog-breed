class Dog:
    animal = "Dog"   

    def __init__(self, name, breed):  
        self.name = name
        self.breed = breed

    def display(self):
        print("Animal:", Dog.animal)
        print("Name:", self.name)
        print("Breed:", self.breed)
        print()

dog1 = Dog("Max", "Labrador")
dog2 = Dog("Rocky", "Bulldog")

dog1.display()
dog2.display()
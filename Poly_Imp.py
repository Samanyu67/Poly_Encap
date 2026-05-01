class cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def info(self):
        print(f"Hello, My name is {self.name} and I am {self.age} years old")

    def sound_made(self):
        print("Meow")        

class dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"Hello, My name is {self.name} and I am {self.age} years old")

    def sound_made(self):
        print("Ruff")

Cat1 = cat("John", 13)
Dog1 = dog("James", 10)

for animal in (Cat1, Dog1):
    animal.sound_made()
    animal.info()
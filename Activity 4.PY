# create a class
class Dog:

    # class attribute
    species = "Hound"

    def display_details(self):
        print("Breed:", self.breed)
        print("Colour:", self.colour)
        print
    # instance attribute
    def __init__(self,breed,colour):
       self.breed = breed
       self.colour = colour

# instantiate the Dog class
dog1 =  Dog("Labrador", "Golden")
dog2 = Dog("German Shepherd", "Black")

# Display details
print("Dog 1 Details:")
dog1.display_details()

print("Dog 2 Details:")
dog2.display_details()
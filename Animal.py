# --- Modularity and Reusability through Inheritance ---

# Base Class (Parent Class) - Represents a generic animal
class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def make_sound(self):
        """Method to make the animal's sound."""
        return f"{self.name} says {self.sound}!"

    def describe(self):
        """Method to describe the animal."""
        return f"This is an animal named {self.name}."

# Derived Class (Child Class) - Inherits from Animal
class Dog(Animal):
    def __init__(self, name, age):
        # Call the parent class's constructor
        super().__init__(name, "Woof") # Dog's sound is always "Woof"
        self.age = age

    def describe(self):
        """Override the describe method for a more specific description."""
        return f"This is a dog named {self.name}, {self.age} years old."

    def fetch(self, item):
        """Specific behavior for a Dog."""
        return f"{self.name} fetches the {item}."

# Another Derived Class - Inherits from Animal
class Cat(Animal):
    def __init__(self, name, color):
        # Call the parent class's constructor
        super().__init__(name, "Meow") # Cat's sound is always "Meow"
        self.color = color

    def describe(self):
        """Override the describe method for a more specific description."""
        return f"This is a {self.color} cat named {self.name}."

    def purr(self):
        """Specific behavior for a Cat."""
        return f"{self.name} purrs softly."

# --- Demonstrating Benefits ---

print("--- Creating and Using Objects ---")
# Create instances of Dog and Cat
buddy = Dog("Buddy", 3)
whiskers = Cat("Whiskers", "black")
generic_animal = Animal("Creature", "Grrr")

# Modularity: Each object encapsulates its own data and behavior
print(f"Buddy's name: {buddy.name}")
print(f"Whiskers' color: {whiskers.color}")

print("\n--- Reusability (Inheritance) ---")
# Both Dog and Cat reuse the 'make_sound' method from Animal
print(buddy.make_sound())
print(whiskers.make_sound())
print(generic_animal.make_sound())

print("\n--- Specificity and Overriding ---")
# Dog and Cat have their own 'describe' method, overriding Animal's
print(buddy.describe())
print(whiskers.describe())
print(generic_animal.describe())

print("\n--- Unique Behaviors ---")
# Dog and Cat have methods unique to their class
print(buddy.fetch("ball"))
print(whiskers.purr())


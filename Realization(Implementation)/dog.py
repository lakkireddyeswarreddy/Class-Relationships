
from animal import Animal


class Dog(Animal):
    
    def __init__(self, breed, legs_count):
        self._breed = breed
        self._legs_count = legs_count
    
    def sound(self):
        print(f"{self._breed} is barking ....")
        
    def move(self):
        print(f"{self._breed} is moving with {self._legs_count} legs")
#Tamagotchi

#Writing a tamagotchi class

class Tamagotchi:

    def __init__(self, food, happiness, condition):
        self.food = 5
        self.happiness = 5
        self.condition = "alive"

    def status(self):
        print(f"food: {self.food}") 
        print(f"happiness: {self.happiness}")
        print(f"condition: {self.condition}")


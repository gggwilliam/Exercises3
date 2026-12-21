#Tamagotchi

#Writing a tamagotchi class

class Tamagotchi:

    def __init__(self, name):
        self.name = name
        self.food = 5
        self.happiness = 5
        self.condition = "alive"

    def status(self):
        print(f"{self.name} status:")
        print(f"food: {self.food}") 
        print(f"happiness: {self.happiness}")
        print(f"condition: {self.condition}")

    def feed(self, amount):
        if not amount >= 0:
            print("Warning: Amount must be non-negative")
            return
        if self.condition == "dead":
            print("Warning: Wasted, cannot eat")
            return
        self.food = self.food + amount
        self.status()

    def play(self, minutes):
        if not minutes >= 0:
            print("Warning: Minutes must be non-negative")
            return
        if self.condition == "dead":
            print("Warning: Wasted, cannot play")
            return
        if self.food - minutes < 0:
            self.condition = "dead"
        else:
            self.happiness = self.happiness + minutes
            self.food = self.food - minutes
        self.status()


friend = Tamagotchi("betterøv")

friend.feed(4)

friend.play(30)

friend.play(2)

#friend.status()

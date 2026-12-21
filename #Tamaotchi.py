#Tamagotchi

#Writing a tamagotchi class

#Pseudocode:
#Ill make the tamagotchi class and define the methods asked within. 
#ill add warnings and ill add both typehints and docstrings

class Tamagotchi:

    def __init__(self, name: str) -> None:
        """Initializes your Tamagotchi
        
        Args:
            name (str): name of your pet
        
        Returns:
            None
        
        Raises:
            None
        
        Example:
            pet = Tamagotchi("pet_name")
            
        """
        self.name = name
        self.food = 5
        self.happiness = 5
        self.condition = "alive"

    def status(self) -> None:
        """Gives a status of your pets food, happiness and condition
        
        Args:
            None

        Returns:
            None, but prints food, happiness and condition 
        
        Raises:
            None 

        Example:
            pet.status()
            >>>>
            pet_name status:
            food: 5
            happiness: 5
            condition "alive"

        """
        print(f"{self.name} status:")
        print(f"food: {self.food}") 
        print(f"happiness: {self.happiness}")
        print(f"condition: {self.condition}")

    def feed(self, amount: int) -> None:
        """Feeds your pet. Adds the amount to the current food amount
        
        Args:
            amount (int): amount of food given to your pet

        Returns:
            None

        Raises:
            prints Warning: if amount is not non-negative
            prints Warning: if pet is dead
        
        Example:
            pet.feed(5)
            >>>>> 
        """
        if not amount >= 0:
            print("Warning: Amount must be non-negative")
            return
        if self.condition == "dead":
            print("Warning: Wasted, cannot eat")
            return
        self.food = self.food + amount
        self.status()

    def play(self, minutes: int) -> None:
        """Simulates playing with your pet. Happiness increases with play time, 
            but food decreases with play time
            
            Args:
                minutes (int): minutes your pet is playing
            
            Returns:
                None
            
            Raises:
                Warning: if minutes is not non-negative
                Warning: if pet is dead
            
            Example:
                pet.play(4)
                >>>>> 

            """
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

    def display(self) -> None:
        """Displays an ascii representation of how your pet is doing. 
        
        Args:
            None
        
        Returns:
            None
        
        Raises:
            None
        
        Example:
            None
        
        """
        if self.condition == "dead":
            print ("x(")
        else:
            if self.happiness >= 10:
                print(":)")
            elif 0 < self.happiness < 10:
                print(":I")
            elif self.happiness <= 0:
                print(":(")



friend = Tamagotchi("betterøv")

friend.feed(20)

friend.play(40)
friend.display()



#friend.feed(4)

#friend.play(30)

#friend.play(2)

#friend.status()
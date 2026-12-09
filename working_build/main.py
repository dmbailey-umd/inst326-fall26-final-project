import os 

from player import Player
from library import Library
from display import Display

class Main:
    """
    Author(s):
        Mac Bailey

    Class controlling the main game loop, and this game loop uses class composition
    to combine the functionality provided by the Player, Library, and Display classes.
     
    Attributes:
        self.player (Player): Instance of Player, manages the player's resources and status.
        self.library (Library): Instance of Library, generates issues and updates resources.
        self.display (Display): Instance of Display, displays the resources to the terminal.
    """

    def __init__(self):
        """
        Author(s):
            Mac Bailey

        Initializes the main game controller by creating instances of Player, Library, and Display.
        
        Attributes:
            self.player (Player): Instance of Player.
            self.library (Library): Instance of Library.
            self.display (Display): Instance of Display.
        """

        self.player = Player()
        self.library = Library()
        self.display = Display()

    def main(self):
        """
        Author(s):
            Mac Bailey

        Technique(s):
            Class Composition
        
        Runs the main game loop to repeatedly display the player's resources, generate
        scenarios, receive inputs, determine outcomes, and change resources. Will run
        as long as the player is not dead, and if the resource minimums or maximums
        are reached, then a death message is displayed and the main game loop breaks.

        Args:
            None.

        Returns:
            None.

        Raises:
            None.

        Side Effects:
            Calls the Player, Library and Display classes which all print various
            information to the terminal about the current state of the run. Will
            ask for inputs, and terminates the main game loop when players die. 
        """

        print("------------------------------------------------------------------------------------------")
        print("There is a gravestone of a long forgotten king that stands before you, and a crown sits at your feet. Do you take the crown?")
        print("------------------------------------------------------------------------------------------")

        if self.player.input_checking((input("> What is your decision... "))) == "No":
            return

        while True:
            self.player = Player()
            alive = True

<<<<<<< HEAD
            scenario = self.library.situation_generator("constants/scenarios.json", "constants/characters.json")
            #I want to switch inputs to 0 or 1 or 2
            #Like "input" scenarios allow you to donate various amount of points
            decision = self.player.input_checking(input("> What is your decision... "))

            if decision == "Yes":
                results = scenario["results"][0]
            else:
                results = scenario["results"][1]

            print(f"\"{results}\"")

            self.library.resource_updater(self.player, scenario[decision])

            alive = self.player.is_alive(self.player)

            print("\n")

            if not alive:
=======
            while alive:
                if os.name == "nt":
                    os.system("cls")
                else:
                    os.system("clear")

>>>>>>> 0fb6296246fc1f1db81cc01528ddcbfc5ce8d30f
                self.display.draw_display(self.player)

                print("------------------------------------------------------------------------------------------")
                scenario = self.library.situation_generator("constants/scenarios.json", "constants/characters.json")
                print("------------------------------------------------------------------------------------------")

                decision = self.player.input_checking(input("> What is your decision... "))

                if decision == "Yes":
                    results = scenario["results"][0]
                else:
                    results = scenario["results"][1]

                print(f"\n\"{results}\"")

                self.library.resource_updater(self.player, scenario[decision])

                alive = self.player.is_alive(self.player)
                self.player.score_counter(self.player)

                input("\n> Press ENTER to continue...")

            if os.name == "nt":
                os.system("cls")
            else:
                os.system("clear")

            self.display.draw_display(self.player)

            print("------------------------------------------------------------------------------------------")
            input("> You have died... Press ENTER to continue...")
            print("------------------------------------------------------------------------------------------")

            if os.name == "nt":
                os.system("cls")
            else:
                os.system("clear")

            print("------------------------------------------------------------------------------------------")
            print(f"There is a gravestone of a long forgotten king that stands before you, his rule lasted for {self.player.score} years. Do you take the crown?")
            print("------------------------------------------------------------------------------------------")

            if self.player.input_checking(input("> What is your decision... ")) == "No":
                break

if __name__ == "__main__":
    game = Main()
    game.main()
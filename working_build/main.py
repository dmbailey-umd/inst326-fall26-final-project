from player import Player
from library import Library
from display import Display

class Main:
    def __init__(self):
        self.player = Player()
        self.library = Library()
        self.display = Display()

    def main(self):
        """
        Author(s):
            Mac Bailey

        Technique(s):
            Class Composition
        
        Args:

        Returns:

        Raises:

        Side Effects:

        """

        while True:
            self.display.draw_display(self.player)

            scenario = self.library.situation_generator("constants/scenarios.json", "constants/characters.json")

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
                self.display.draw_display(self.player)

                print("> You have died...")

                break

if __name__ == "__main__":
    game = Main()
    game.main()
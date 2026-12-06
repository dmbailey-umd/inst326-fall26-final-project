from player import Player
from library import Library
from display import Display

def main():
    player = Player()
    library = Library()
    display = Display()

    while True:
        display.draw_display(player)

        scenario = library.situation_generator("constants/scenarios.json", "constants/characters.json")

        decision = player.input_checking(input("> What is your decision... "))

        if decision == "Yes":
            results = scenario["results"][0]
        else:
            results = scenario["results"][1]

        print(f"\"{results}\"")

        library.resource_updater(player, scenario[decision])

        alive = player.is_alive(player)

        print("\n")

        if not alive:
            display.draw_display(player)

            print("> You have died...")
            
            break

if __name__ == "__main__":
    main()
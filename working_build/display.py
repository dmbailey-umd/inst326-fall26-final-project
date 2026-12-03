class Display:
    upper_bar_boundary = 10
    lower_bar_boundary = 18

    starting_location = [4, 11, 18, 25]

    resource_display = """\
████████████████████████████████
█                              █
█    █      █      █      █    █
█   ███    ███    ███     █    █
█   ███    █       █      █    █
█   █ █    ███     █     ███   █
█   █ █     █      █      █    █
█                              █
█  █████  █████  █████  █████  █
█  █   █  █   █  █   █  █   █  █
█  █   █  █   █  █   █  █   █  █
█  █   █  █   █  █   █  █   █  █
█  █   █  █   █  █   █  █   █  █
█  █   █  █   █  █   █  █   █  █
█  █   █  █   █  █   █  █   █  █
█  █   █  █   █  █   █  █   █  █
█  █   █  █   █  █   █  █   █  █
█  █   █  █   █  █   █  █   █  █
█  █   █  █   █  █   █  █   █  █
█  █████  █████  █████  █████  █
█                              █
████████████████████████████████
"""

    def draw_display(self, player):
        list_of_strings = self.resource_display.splitlines()

        list_of_characters = list()

        for line in list_of_strings:
            list_of_characters.append(list(line))

        player_values = [player.people, player.money, player.army, player.church]

        for bar in range(4):
            current_value = player_values[bar]

            if current_value < 0:
                current_value = 0
            if current_value > 10:
                current_value = 10

            start_location = self.starting_location[bar]

            for i in range(current_value):
                row = self.lower_bar_boundary - i

                for j in range(start_location, start_location + 3):
                    list_of_characters[row][j] = "█"

        for line in list_of_characters:
            print("".join(line))
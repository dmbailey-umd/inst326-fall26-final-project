class Display:
    """
    Author(s):
        Mac Bailey

    Class controlling the display that is printed to the terminal representing the resources
    of the player. Display is drawn following the start of the game and after every scenario.

    Attributes:
        upper_bar_boundary (int): Top row index of the display's internal resource bars.
        lower_bar_boundary (int): Botton row index of the display internal resource bars.
        starting_location (list): Starting column indices for each of the resource bars.
        resource_display (str): Template of the display containing empty resource bars.
    """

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
        """
        Author(s):
            Mac Bailey

        Technique(s):
            Conditional Expressions

        Prints a display to the terminal representing the resources of the player, being the player's
        money, support of the people, support of the church, and support of the army. Currently, this
        function prints a new display following each call, however, I'm researching ways to clear the
        terminal if there is already an existing display, therefore preventing the game from printing 
        dozens of displays before the player loses. Updating the display was a little tricky, so here
        is how it works... Display is converted into a list of strings, with each element of the list
        being one of the display's rows. Display is converted into a list of lists, with the internal
        lists holding a list of characters. Within the list of lists, locate the right row and column
        by storing the starting and ending indexes for printing characters, treaing the list of lists
        as if it were a two-dimensional array. As long as the game is running, this loop locates the
        positions of the resources on the display, and will insert three "█" characters representing
        a point of a certain resource.
    
        Args:
            player (Player): Instance containing the player's active amount of resources. 

        Returns:
            None.

        Raises:
            None.

        Side Effects:
            Prints a display to the terminal following each call. Before a display prints, it is effectively
            converted into a two-dimentional array with the inner index representing the rows and the outer
            index representing the columns. The list of lists containing the display is modified to visually
            communicate the increase and decrease of the player's resources, and then the list of lists is 
            joined back together. 
        """
        
        list_of_strings = self.resource_display.splitlines()

        list_of_characters = list()

        for line in list_of_strings:
            list_of_characters.append(list(line))

        player_values = [player.people, player.money, player.army, player.church]

        for bar in range(4):
            current_value = player_values[bar]

            current_value = 0 if current_value < 0 else (10 if current_value > 10 else current_value)

            start_location = self.starting_location[bar]

            for i in range(current_value):
                row = self.lower_bar_boundary - i

                for j in range(start_location, start_location + 3):
                    list_of_characters[row][j] = "█"

        for line in list_of_characters:
            print("".join(line))
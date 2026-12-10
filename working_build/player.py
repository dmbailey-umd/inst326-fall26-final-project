class Player:
    def __init__(self):
        self.people = 5
        self.money = 5
        self.army = 5
        self.church = 5
        self.score = 0

    def is_alive(self, player):
        min_threshold = 1
        max_threshold = 10

        resources = [player.people, player.money, player.army, player.church]
        people, money, army, church = resources
        for resource in people,money,army,church:
            if resource < min_threshold:
                return False
            elif resource > max_threshold:
                return False
        return True
    
    def exceeds_threshold(self,player):
        """Checks if a player has too many resources for atleast 3 turns

        Args:
            player: The player of the game and their resources

        Returns:
            bool: True if the player has too many resources for too long then they exceed the threshold
            bool: False if the player doesn't exceed resource limit for atleast 3 turns  
        """
        max_threshold = 10
        resources = [player.people, player.money, player.army, player.church]
        highest_resource = max(resources, key=lambda resource: resource)

        if highest_resource == max_threshold:
            player.over_allowed_turns +=1
        else:
            player.over_allowed_turns = 0

        for resource in resources:
            if player.over_allowed_turns >= 3:
                return True
        return False

    def input_checking(self, user_input):
        valid_input = ["YES", "Yes", "yes", "y", "NO", "No", "no", "n"]

        while True:
            if user_input in valid_input[0:4]:
                return "Yes"
            elif user_input in valid_input[4:8]:
                return "No"
            else:
                print("Invalid... Please try again.")
                user_input = input("> What is your decision... ")
    
    def score_counter(self, player, alive=True):
        """ Counts the number of turns a player is alive. Each turn a player is
        still alive awards one point. Prints the final score 
        
        Args:
            player: The player whose score is being counted
            alive: Whether or not the player is still alive
        
        Returns:
            int: The player's total score
            
        Side effects:
            Prints the player's final score when alive = False.
        """
        
        alive = self.is_alive(player)

        if alive:
            player.score = player.score + 1
        else:
            print(f"Game over! You survived {player.score} rounds.")
            return player.score
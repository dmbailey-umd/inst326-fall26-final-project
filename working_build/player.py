class Player:
    def __init__(self):
        self.people = 5
        self.money = 5
        self.army = 5
        self.church = 5

    def is_alive(self, player):
        min_threshold = 1
        max_threshold = 10

        resources = [player.people, player.money, player.army, player.church]

        for resource in resources:
            if resource < min_threshold:
                return False
            elif resource > max_threshold:
                return False
        return True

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
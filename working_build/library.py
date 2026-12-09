import json
import random

class Library:
    """
    This class contains the methods to generate the scenario to be presented to
    the player and update the resources for the player depending on how they
    handle the scenario.
    """
    
    def readFile(self,file_path:str):
        """
        Author: Ethan Choi
        The purpose of this method is to read the JSON contents from the File into the envionrment
        and to load for the situation generator. (I know it says :str on it I put that there)
        Arg: 
        - file_path(str): The File Path's required to load the JSON data
        Side effects: Read's in a File given by the path if applicable
        Raises: FileNotFoundError if the File is not Found or incorrect file path 
        """
        try:
            with open(file_path,"r",encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError:
            raise FileNotFoundError("File not found")

    def situation_generator(self, scen_path, char_path):
        """
        Author:
            Ethan Choi
        The purpose of this function is to load in the situation's the will be loaded for the overall game. 
        There will be scenarios and character paths loaded on both ends. 
        Args: 
        - scen_path: Scenario Path, the file path containing the scenarios
        - char_path: Character Path, the file path containing the character path
        
        """
        #read paths first
        scenario = self.readFile(scen_path)
        characters = self.readFile(char_path)

        #character_index = {"army": 0, "money": 1, "church": 2, "people": 3}
        select_scenarios = []

        for category,events in scenario.items():
            for event_data in events:
                select_scenarios.append((category,event_data))

        category,current_scenario = random.choice(select_scenarios)
        character_name = random.choice(characters[category]["names"])
        character_title = random.choice(characters[category]["titles"])
        #Reformatted title to
        #(Event Name) Character_Name, Title: 
        #Issue Text Here
        print(f"> ({current_scenario["issue_title"]}) {character_name}, {character_title}:\n\"{current_scenario["issue"]}\"")

        return current_scenario

    def resource_updater(self, player, resource_updates):
        """
        Author: Ellie Fiedler
        The purpose of this method is to update the reosuorces based on
        the decision that the player makes to the scenario. This function also
        checks that none of the resources go above 10 which is the max amount.
        
        Args:
        - player (string): The player that is currently playing the game
        - resource_updates (string): The name of the variable that holds
        the contents of the json file where we retrieve the value to update each
        resource by
        
        Side effects:
        - Updates the values of the resources the character has when they make
        a decision to a scenario
        
        Returns:
        - Returns the updated values of each resource
        """
        
        #Use dictionary comprehension to create a dictionary with the 
        #value for each resource value of the player object
        resource_values = {
            resource : getattr(player, resource) 
            for resource in ['people', 'money', 'army', 'church']
        }
        
        #Loop through the values from the json file and then update each resource
        #with the correct value, making sure that the value in between 1 and 10
        for resource, value in resource_updates.items():
            resource_values[resource] += value
            if resource_values[resource] > 11:
                resource_values[resource] = 11
            if resource_values[resource] < 0:
                resource_values[resource] = 0
                
    
        #Update the values of the resources
        player.people = resource_values["people"]
        player.money = resource_values["money"]
        player.army = resource_values["army"]
        player.church = resource_values["church"]
        
        #return the new value
        return resource_values
    
    def __str__(self):
        """
        Author: Ellie Fiedler
        This function will give the informal string representation of the resources
        
        Returns:
        - Return a string which is the informal representation of the resources
        """
        
        return f"People: {self.people}\nMoney: {self.money}\nArmy: {self.army}\n Church: {self.people}"

    def __repr__(self):
        """
        Author: Ellie Fiedler
        This function will return the formal representation of the resources, 
        appearing as a dictionary
        
        Returns:
        - Returns a string which is the formal representation of the resources
        """
        
        return f"""{{
            "People": {self.people}
            "Money": {self.money}
            "Army": {self.army}
            "Church": {self.church}}}"""

import json
import random

class Library:
    def readFile(self,file_path:str):
        try:
            with open(file_path,"r",encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError:
            raise FileNotFoundError("File not found")

    def situation_generator(self, scen_path, char_path):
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
        resource_values = {
            "people": player.people,
            "money": player.money,
            "army": player.army,
            "church": player.church
        }

        for resource, value in resource_updates.items():
            resource_values[resource] += value
            if resource_values[resource] > 10:
                resource_values[resource] = 10
            if resource_values[resource] <= 0:
                resource_values[resource] = 0

        player.people = resource_values["people"]
        player.money = resource_values["money"]
        player.army = resource_values["army"]
        player.church = resource_values["church"]
        
        return resource_values

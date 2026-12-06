import json
import random

class Library:
    def situation_generator(self, scen_path, char_path):
        try:
            with open(scen_path,"r",encoding="utf-8") as file:
                scenario = json.load(file)
            with open(char_path,"r",encoding="utf-8") as file:
                characters = json.load(file)

        except FileNotFoundError:
            raise FileNotFoundError("File not found")

        character_index = {"army": 0, "money": 1, "church": 2, "people": 3}
        select_scenarios = []

        for category,events in scenario.items():
            for event_data in events:
                select_scenarios.append((category,event_data))

        category,current_scenario = random.choice(select_scenarios)

        character_name = random.choice(characters[category]["names"])
        character_title = random.choice(characters[category]["titles"])

        print(f"> {character_name}, {character_title}: \"{current_scenario["issue"]}\"")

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

#This is assuming that there is a class that creates a user and defines
#the attributes self.people, self.money, self.army, and self.church
def __str__(self):
    """
    This function will give the informal string representation of the resources
    
    Returns:
    - Return a string which is the informal representation of the resources
    """
    
    return f"People: {self.people}\nMoney: {self.money}\nArmy: {self.army}\n Church: {self.people}"

def __repr__(self):
    """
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
    
    
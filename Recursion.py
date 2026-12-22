#Recursion

#Pseudo-code:
#Ill solve the task by making a function that evaluates the 
#person based on its id. Ill make it so that it returns the guild,
#if the value is different from -1. If its not different from
#-1, ill call the function again, but on the ID of the closest
#relative, and so on, until a guild is found.
#Ill make a list of all the guilds, and an array with zeros 
#the same length for counting members. Ill make a simple loop
#that goes through all people and uses the function on them, 
#and adds a 1 to the index of the corresponding guild. 

import numpy as np

data = np.genfromtxt('data/shqiperi67.csv', delimiter=',', skip_header=1)
person_id = data[:,0]
closest_id = data[:,1]
guild = data[:,2]

def guild_finder(person_id: int) -> float:
    """Returns guild ID of the person of interest
    
    Args:
        person_id (int): id of the person of interest
    
    Returns:
        float: name/number of the guild 
    
    Raises:
        None    
    
    Example:
        guild_finder(0)
        >>> 7728.0
    
    """
    if guild[int(person_id)] != -1:
        return guild[int(person_id)]
    else:
        return guild_finder(closest_id[int(person_id)])

guilds = np.unique(data[:, 2])
guilds = guilds[guilds != -1].tolist()

guild_members = np.zeros(len(guilds))

for i in person_id:
    guild_members[guilds.index(guild_finder(i))] += 1

#Verifying:

max_index = np.argmax(guild_members)

print("Largest guild:", guilds[max_index])
print("Number of members:", guild_members[max_index])

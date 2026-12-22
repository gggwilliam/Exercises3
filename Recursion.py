#Recursion

import numpy as np

data = np.genfromtxt('data/shqiperi67.csv', delimiter=',', skip_header=1)
person_id = data[:,0]
closest_id = data[:,1]
guild = data[:,2]

#print(id)


def guild_finder(person_id):
    if guild[int(person_id)] != -1:
        return guild[int(person_id)]
    else:
        return guild_finder(closest_id[int(person_id)])

guilds = np.unique(data[:, 2])
guilds = guilds[guilds != -1].tolist()

guild_members = np.zeros(len(guilds))

for i in person_id:
    guild_members[guilds.index(guild_finder(i))] += 1

max_index = np.argmax(guild_members)

print("Largest guild:", guilds[max_index])
print("Number of members:", guild_members[max_index])









#print(guilds)

#print(guild_finder(29))
import random

friends= ["Spandan","Marcus","Ronnie","David","Eddie","Alice","Charlie","Emanuel"]

#Option 1
print(random.choice(friends))

#Option 2
random_index= random.randint(0,7)
print(friends[random_index])
print("Welcome to Python Pizza Delivery")
size= input("What size of pizza you want? S, M or L: ")
pepperoni= input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese= input("Do you want extra cheese? Y or N: ")

# todo: workout how much they need to pay based on their size choice
bill= 0
if size == 'S':
    bill += 15
elif size == 'M':
    bill += 20
elif size == 'L':
    bill += 25
else:
    print("You typed the wrong inputs")

#todo: workout the price hike based on their choice of pepperoni

if pepperoni == "Y":
    if size == "S":
        bill += 3
    else:
        bill += 5

#todo: workout the price hike beased on their choice of extra cheese

if extra_cheese == "Y":
    bill += 4

print(f"Your final bill is ${bill}")
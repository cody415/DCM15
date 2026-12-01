import random

probability = 1 / 6
print("Probability of getting a 6 =", probability)

dice = random.randint(1, 6)

if dice == 6:
    print("You got a 6! The game can be started.")
else:
    print("Roll again.")

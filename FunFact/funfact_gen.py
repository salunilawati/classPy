# Fun Fact Generator

import random

# A list stores many items in one variable
facts = [
    "Honey can stay safe to eat for thousands of years if sealed well.",
    "Octopuses have three hearts.",
    "Bananas are berries, but strawberries are not.",
    "A day on Venus is longer than its year.",
    "Nepal's national flag is not a rectangle.",
    "Sharks existed before trees.",
    "Wombats produce cube-shaped poop.",
    "Mount Everest is the highest mountain above sea level.",
]


# A function is a block of code we can reuse
def show_fact():
    fact = random.choice(facts)  # pick one random item from the list
    print("\nDid you know?")
    print(fact)


print("=== Welcome to the Fun Fact Generator ===")

# This loop keeps running until we "break" out of it
while True:
    answer = input("\nDo you want a fun fact? (yes/no): ")
    answer = answer.strip().lower()  # remove extra spaces, make lowercase

    if answer == "yes":
        show_fact()
    elif answer == "no":
        print("Goodbye! Keep learning.")
        break
    else:
        print("Please type only yes or no.")

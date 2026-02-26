import  random

subject={
    "mihir",
    "yug",
    "zeel",
    "khushi",
}

action=[
    "lanuches",
    "cancels",
    "dance with",
    "eats",
    "declare wars on"
    "order",
    "celebrates"
]

places_or_things=[
    "in mumbai local train."
    "a plate of samosa "
    "inside parliment",
    "at Ganga ghat",
    "suring IPL Match",
    "at India Gate"
]

while True:
    subjects = random.choice(subject)
    actions = random.choice(action)
    places_or_things = random.choice(places_or_things)

    headline=f"BREAKING NEWS : {subject} {action} {places_or_things}"
    print("\n"+ headline)

    user_input=input("\nDo you want another headline ? (yes\no)").strip().lower()
    if user_input == "no":
        break


print("\n Thanks for using Fake News headline to generator.Have a fun day") 
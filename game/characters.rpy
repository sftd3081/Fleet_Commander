define ronaldus = Character("First Speaker Ronaldus Magnus", color="#89c9ff", image="ronaldus")
define katie = Character("Colonel Katie Forester", color="#ff9f80", image="katie")
define nicole = Character("Attendant Nicole Roberts", color="#ffd875", image="nicole")
define allison = Character("Attendant Allison Hicks", color="#f99bac", image="allison")
define madison = Character("Attendant Madison Reese", color="#c6a9ff", image="madison")

define crew = {
    "ronaldus": {
        "name": "Ronaldus Magnus", "rank": "First Speaker", "age": 48,
        "role": "Commander of the First Fleet of the Hundred Worlds of Man",
        "details": "Single; 6 ft 2 in; 220 lbs.",
        "color": "#89c9ff",
    },
    "katie": {
        "name": "Katie Forester", "rank": "Colonel", "age": 35,
        "role": "The commander's chief assistant and harem madam",
        "details": "Black hair; 5 ft 7 in; 140 lbs; 36D-24-36.",
        "color": "#ff9f80",
    },
    "nicole": {
        "name": "Nicole Roberts", "rank": "Second-Class Attendant", "age": 18,
        "role": "First harem attendant",
        "details": "Blonde hair; 5 ft 6 in; 110 lbs; 32DD-20-32.",
        "color": "#ffd875",
    },
    "allison": {
        "name": "Allison Hicks", "rank": "Second-Class Attendant", "age": 18,
        "role": "Second harem attendant",
        "details": "Red hair; 5 ft 2 in; 95 lbs; 30B-18-30.",
        "color": "#f99bac",
    },
    "madison": {
        "name": "Madison Reese", "rank": "Second-Class Attendant", "age": 18,
        "role": "Third harem attendant",
        "details": "Black hair; 5 ft 8 in; 120 lbs; 34DD-22-34.",
        "color": "#c6a9ff",
    },
}

# Character art lives in images/<character>/:
#   portrait.png
#   side_neutral.png, side_happy.png, side_concerned.png
#   uniform.png, casual.png, training.png
init python:
    for person, profile in crew.items():
        portrait_path = "images/{}/portrait.png".format(person)
        if renpy.loadable(portrait_path):
            renpy.image(("portrait", person), portrait_path)
        else:
            renpy.image(("portrait", person), Composite(
                (300, 300),
                (0, 0), Solid(profile["color"], xysize=(300, 300)),
                (20, 125), Text(profile["name"] + "\nportrait",
                                color="#101522", size=28)))

        for expression in ("neutral", "happy", "concerned"):
            side_path = "images/{}/side_{}.png".format(person, expression)
            if renpy.loadable(side_path):
                renpy.image(("side", person, expression), side_path)
            else:
                renpy.image(("side", person, expression), Composite(
                    (150, 150),
                    (0, 0), Solid(profile["color"], xysize=(150, 150)),
                    (10, 48), Text(profile["name"].split()[0] + "\n" + expression,
                                   color="#101522", size=22)))

        for outfit in ("uniform", "casual", "training"):
            outfit_path = "images/{}/{}.png".format(person, outfit)
            if renpy.loadable(outfit_path):
                outfit_image = outfit_path
            else:
                outfit_image = Composite(
                    (280, 480),
                    (0, 0), Solid(profile["color"], xysize=(280, 480)),
                    (20, 200), Text(profile["name"] + "\n" + outfit,
                                    color="#101522", size=25))

            renpy.image((person, outfit), outfit_image)
            for expression in ("neutral", "happy", "concerned"):
                renpy.image((person, outfit, expression), outfit_image)

default met_crew = ["ronaldus", "katie"]

label after_load:
    # Preserve the contact in saves made before Madison was renamed.
    if "katherine" in met_crew:
        $ met_crew = ["madison" if person == "katherine" else person for person in met_crew]
    return

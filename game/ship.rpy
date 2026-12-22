define rooms = ["State Room", "Bridge", "Dormitory", "Training Gym", "Study"]
define periods = ["Morning", "Afternoon", "Evening", "Night"]

default day = 1
default period = "Morning"
default location = "State Room"
default fleet_exercises = 0
default training_sessions = 0

init python:
    def ship_background(room):
        image_path = "images/backgrounds/{}.png".format(
            room.lower().replace(" ", "_"))
        if renpy.loadable(image_path):
            return Image(image_path)
        return Solid("#111b2b")

screen ship_hub():
    tag menu
    frame:
        xfill True
        yfill True
        background "#111b2b"
        padding (35, 25)
        hbox:
            spacing 60
            vbox:
                spacing 12
                text "THE HYPERION" size 38
                text "Day [day] — [period]" size 26
                text "Location: [location]" size 24
                text "Travel" size 28
                for room in rooms:
                    if room != location:
                        textbutton room action Return(("travel", room))
                textbutton "Open phone" action Return(("phone", None))
                textbutton "Game menu" action ShowMenu("save")
            vbox:
                spacing 14
                text "Available actions" size 28
                if location == "Bridge" and period == "Morning":
                    textbutton "Command the fleet" action Return(("activity", "fleet"))
                if location == "Dormitory":
                    textbutton "Visit the attendants" action Return(("activity", "dorm"))
                if location == "Training Gym":
                    textbutton "Train" action Return(("activity", "training"))
                if location == "Study":
                    textbutton "Review the ship's library" action Return(("activity", "study"))
                if location == "State Room":
                    textbutton "Speak with Katie" action Return(("activity", "katie"))
                textbutton "Wait until the next period" action Return(("activity", "wait"))
                text "Travel and phone calls do not advance time." size 19
                if period == "Morning":
                    text "The fleet exercise is available on the bridge." size 19

label ship_loop:
    scene expression ship_background(location)
    call screen ship_hub
    $ destination, choice = _return
    if destination == "travel":
        $ location = choice
    elif destination == "phone":
        call open_phone
    elif choice == "fleet":
        call fleet_exercise
    elif choice == "dorm":
        call dormitory
    elif choice == "training":
        call training
    elif choice == "study":
        call study
    elif choice == "katie":
        call visit_katie
    elif choice == "wait":
        call advance_time
    jump ship_loop

label advance_time:
    if period == "Night":
        $ day += 1
        $ period = "Morning"
        $ location = "State Room"
        "After a night's rest, you wake in your state room aboard the Hyperion."
    else:
        $ period = periods[periods.index(period) + 1]
        "The ship's clock moves on to [period]."
    return

label fleet_exercise:
    "On the bridge, the watch presents a simulated convoy under threat. Your orders will decide the fleet's response."
    show ronaldus uniform at left
    menu:
        "Choose your opening order."
        "Shield the convoy with the cruisers.":
            ronaldus neutral "Cruisers, form a screen around the transports. Keep their escape route open."
            "The convoy escapes intact while the escorts drive the raiders away."
        "Hold formation and gather information.":
            ronaldus neutral "Maintain formation. Sensors, identify the attackers before we commit."
            "The fleet identifies a feint and intercepts the real attack, though the convoy loses time."
        "Pursue the raiders immediately.":
            ronaldus neutral "Fast ships, pursue. The rest of the fleet stays with the convoy."
            "The raiders retreat, but the exercise reveals a gap in the escort screen."
    $ fleet_exercises += 1
    show katie uniform at right
    katie neutral "Exercise complete. I'll file the results for tomorrow's briefing."
    hide katie
    hide ronaldus
    call advance_time
    return

label dormitory:
    "The attendants' dormitory is a shared space. You announce yourself before entering."
    menu:
        "Whom would you like to speak with?"
        "Nicole":
            show ronaldus casual at left
            show nicole casual at right
            nicole happy "Hello, Commander. I'm beginning to find my way around."
            ronaldus neutral "Let me know if there's anything you need."
            nicole neutral "I will. Thank you for asking."
            hide nicole
            hide ronaldus
        "Allison":
            show ronaldus casual at left
            show allison casual at right
            if "allison" not in met_crew:
                allison concerned "Second-Class Attendant Allison Hicks, sir. I'm eighteen, and I just finished unpacking."
                ronaldus happy "Welcome aboard, Allison. There's no rush to settle in."
                allison happy "Thanks. I was hoping to explore the study after I found it."
                $ met_crew.append("allison")
                "Allison is now available in your phone."
            else:
                allison happy "I found the study! There are enough books there to keep me busy for months."
                ronaldus neutral "I'll ask you for a recommendation sometime."
            hide allison
            hide ronaldus
        "Madison":
            show ronaldus casual at left
            show madison casual at right
            if "madison" not in met_crew:
                madison neutral "Second-Class Attendant Madison Reese. I'm eighteen. It's a pleasure to meet you, First Speaker."
                ronaldus happy "The pleasure is mine. How are you finding the Hyperion?"
                madison happy "A little intimidating, but the gym already feels familiar. I'm looking forward to meeting everyone."
                $ met_crew.append("madison")
                "Madison is now available in your phone."
            else:
                madison happy "The gym's equipment is excellent. Have you had a chance to try it?"
                ronaldus neutral "It's on my list."
            hide madison
            hide ronaldus
        "Leave":
            return
    call advance_time
    return

label training:
    "You spend some time in the training gym, stretching and working through a steady exercise routine."
    $ training_sessions += 1
    call advance_time
    return

label study:
    "The study's library holds fleet histories, star charts, and stories from across the Hundred Worlds."
    show ronaldus uniform at left
    ronaldus neutral "A change of scenery does help."
    hide ronaldus
    call advance_time
    return

label visit_katie:
    show ronaldus uniform at left
    show katie uniform at right
    katie happy "The ship is in good hands, Ronaldus. Remember to take care of yourself as well."
    ronaldus neutral "I'll try, Colonel. Thank you."
    hide katie
    hide ronaldus
    call advance_time
    return

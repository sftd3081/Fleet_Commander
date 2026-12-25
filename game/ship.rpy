define rooms = ["State Room", "Bridge", "Dormitory", "Training Gym", "Study"]
define periods = ["Morning", "Afternoon", "Evening", "Night"]
define fleet_threats = (4, 2, 4, 3)

default day = 1
default period = "Morning"
default location = "State Room"
default fleet_exercises = 0
default training_sessions = 0
default fleet_results = {"success": 0, "partial": 0, "failure": 0}
default character_scenes = {"katie": 0, "nicole": 0, "allison": 0, "madison": 0}

init python:
    def ship_background(room):
        image_path = "images/backgrounds/{}.png".format(
            room.lower().replace(" ", "_"))
        if renpy.loadable(image_path):
            return Image(image_path)
        colors = {
            "State Room": "#27354b", "Bridge": "#17384a",
            "Dormitory": "#48384b", "Training Gym": "#384941",
            "Study": "#494334",
        }
        return Composite(
            (1920, 1080), (0, 0), Solid(colors.get(room, "#111b2b"), xysize=(1920, 1080)),
            (80, 90), Text(room + "\nBackground artwork not yet installed",
                           color="#ffffff", size=36))

    def fleet_turn(convoy, raiders, turn, order):
        damage, protection = {
            "attack": (2, 0), "defend": (0, 2), "maneuver": (1, 1),
        }[order]
        raiders = max(0, raiders - damage)
        incoming = max(0, fleet_threats[turn] - protection) if raiders else 0
        return max(0, convoy - incoming), raiders, incoming

    def fleet_outcome(convoy, raiders):
        if convoy <= 0:
            return "failure"
        if raiders == 0 and convoy >= 3:
            return "success"
        return "partial"

screen ship_hub():
    tag menu
    frame:
        xalign 0.98
        yalign 0.025
        xsize 470
        ymaximum 1015
        background "#111b2be8"
        padding (24, 20)
        viewport:
            ysize 975
            mousewheel True
            scrollbars "vertical"
            draggable True
            vbox:
                spacing 6
                text "THE HYPERION" size 32
                text "Day [day] — [period]" size 24
                text "[location]" size 24
                text "Travel" size 25
                for room in rooms:
                    if room != location:
                        textbutton room action Return(("travel", room))
                textbutton "Open phone" action Return(("phone", None))
                textbutton "Game menu" action ShowMenu("save")
                text "Available actions" size 25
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
                text "Travel and phone calls do not advance time." size 17
                if period == "Morning":
                    text "The fleet exercise is available on the bridge." size 17

screen fleet_battle(convoy, raiders, turn, threat, report):
    modal True
    frame:
        xalign 0.5
        yalign 0.5
        xsize 940
        background "#111b2bf2"
        padding (35, 30)
        vbox:
            spacing 12
            text "CONVOY DEFENSE EXERCISE" size 36
            text "Turn [turn] of 4  |  Convoy integrity: [convoy]/8  |  Raider strength: [raiders]/5" size 25
            text "Incoming attack: [threat] integrity damage" size 26
            if report:
                text "[report]" size 22
            text "Choose one fleet-wide order:" size 25
            textbutton "Attack: deal 2 damage, no protection" action Return("attack")
            textbutton "Defend: prevent up to 2 damage" action Return("defend")
            textbutton "Maneuver: deal 1 damage, prevent 1 damage" action Return("maneuver")
            text "Suppressing the raiders stops their attack this turn." size 20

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
    "The bridge begins a simulated convoy defense. Protect the transports while suppressing the raiders before the fourth turn ends."
    $ battle_convoy = 8
    $ battle_raiders = 5
    $ battle_turn = 0
    $ battle_report = ""
    while battle_turn < 4 and battle_convoy > 0 and battle_raiders > 0:
        $ battle_threat = fleet_threats[battle_turn]
        $ battle_display_turn = battle_turn + 1
        call screen fleet_battle(battle_convoy, battle_raiders, battle_display_turn, battle_threat, battle_report)
        $ battle_order = _return
        $ battle_convoy, battle_raiders, battle_incoming = fleet_turn(battle_convoy, battle_raiders, battle_turn, battle_order)
        $ battle_report = "Last turn: convoy took {} damage.".format(battle_incoming)
        $ battle_turn += 1
    $ battle_result = fleet_outcome(battle_convoy, battle_raiders)
    $ fleet_exercises += 1
    $ fleet_results[battle_result] += 1
    show katie uniform at right
    if battle_result == "success":
        katie happy "Exercise complete: the raiders are suppressed and the convoy is in good condition."
    elif battle_result == "partial":
        katie neutral "The convoy survived, but the exercise exposed gaps in our defense or left raiders at large."
    else:
        katie concerned "The simulated convoy was lost. We'll review the orders and try again tomorrow."
    katie neutral "I'll file the results. No real ships were harmed."
    hide katie
    call advance_time
    return

label dormitory:
    "The attendants' dormitory is a shared space. You announce yourself before entering."
    menu:
        "Whom would you like to speak with?"
        "Nicole":
            call character_visit("nicole")
            return
        "Allison":
            if "allison" not in met_crew:
                show ronaldus casual at left
                show allison casual at right
                allison concerned "Second-Class Attendant Allison Hicks, sir. I'm eighteen, and I just finished unpacking."
                ronaldus happy "Welcome aboard, Allison. There's no rush to settle in."
                allison happy "Thanks. I was hoping to explore the study after I found it."
                $ met_crew.append("allison")
                "Allison is now available in your phone."
                hide allison
                hide ronaldus
            else:
                call character_visit("allison")
                return
        "Madison":
            if "madison" not in met_crew:
                show ronaldus casual at left
                show madison casual at right
                madison neutral "Second-Class Attendant Madison Reese. I'm eighteen. It's a pleasure to meet you, First Speaker."
                ronaldus happy "The pleasure is mine. How are you finding the Hyperion?"
                madison happy "A little intimidating, but the gym already feels familiar. I'm looking forward to meeting everyone."
                $ met_crew.append("madison")
                "Madison is now available in your phone."
                hide madison
                hide ronaldus
            else:
                call character_visit("madison")
                return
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
    call character_visit("katie")
    return

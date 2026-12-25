screen phone():
    tag menu
    default selected = "ronaldus"
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1050
        ysize 650
        background "#202b40"
        padding (30, 25)
        hbox:
            spacing 40
            vbox:
                spacing 10
                text "PHONE" size 36
                text "Known crew" size 24
                for person in met_crew:
                    textbutton crew[person]["name"] action SetScreenVariable("selected", person)
                textbutton "Close phone" action Return(None)
            vbox:
                spacing 12
                text crew[selected]["name"] color crew[selected]["color"] size 32
                add ("portrait " + selected) xsize 220 ysize 220
                text ("Rank: " + crew[selected]["rank"]) size 22
                text ("Age: " + str(crew[selected]["age"])) size 22
                text ("Role: " + crew[selected]["role"]) size 22
                text crew[selected]["details"] size 22
                if selected == "ronaldus":
                    text ("Fleet exercises completed: " + str(fleet_exercises)) size 22
                    text ("Exercise results: {} successful, {} partial, {} failed".format(
                        fleet_results["success"], fleet_results["partial"], fleet_results["failure"])) size 20
                    text ("Training sessions: " + str(training_sessions)) size 22
                else:
                    textbutton "Contact" action Return(selected)

label open_phone:
    call screen phone
    $ contacted = _return
    if contacted:
        if location == "Training Gym":
            show ronaldus training at left
        elif location == "Dormitory":
            show ronaldus casual at left
        else:
            show ronaldus uniform at left
    if contacted == "katie":
        show katie uniform at right
        katie neutral "Colonel Forester here. If you need me, I'll be nearby."
        ronaldus neutral "Thank you, Katie. Just checking in."
        hide katie
    elif contacted == "nicole":
        show nicole casual at right
        nicole happy "Hello! It's nice to hear from you, Commander."
        ronaldus neutral "Likewise, Nicole. Enjoy the rest of your day."
        hide nicole
    elif contacted == "allison":
        show allison casual at right
        allison happy "Hello, Commander. I'll see you around the ship!"
        hide allison
    elif contacted == "madison":
        show madison casual at right
        madison happy "Good to hear from you, First Speaker. Until next time."
        hide madison
    if contacted:
        hide ronaldus
    return

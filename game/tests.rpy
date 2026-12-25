init python:
    def test_music_queue():
        old_list_files = renpy.list_files
        old_get_playing = renpy.music.get_playing
        old_queue = renpy.music.queue
        queued = []
        try:
            renpy.music.queue = lambda files, **kwargs: queued.append((files, kwargs))
            renpy.list_files = lambda: ["images/a.png", "audio/.gitkeep"]
            queue_shuffled_music()
            assert not queued

            renpy.list_files = lambda: [
                "audio/one.ogg", "audio/sub/two.MP3", "audio/readme.txt",
                "elsewhere/three.ogg",
            ]
            renpy.music.get_playing = lambda **kwargs: "audio/one.ogg"
            queue_shuffled_music()
            assert len(queued) == 1
            files, kwargs = queued[0]
            assert set(files) == {"audio/one.ogg", "audio/sub/two.MP3"}
            assert files[0] == "audio/sub/two.MP3"
            assert kwargs == {"channel": "music", "loop": False}
        finally:
            renpy.list_files = old_list_files
            renpy.music.get_playing = old_get_playing
            renpy.music.queue = old_queue

    def test_fleet_rules():
        def play(orders):
            convoy, raiders = 8, 5
            for turn, order in enumerate(orders):
                convoy, raiders, incoming = fleet_turn(convoy, raiders, turn, order)
                if convoy == 0 or raiders == 0:
                    break
            return fleet_outcome(convoy, raiders)

        assert play(("attack", "maneuver", "attack")) == "success"
        assert play(("attack", "attack", "attack")) == "partial"
        assert play(("attack", "attack", "defend", "attack")) == "failure"
        assert fleet_turn(3, 2, 0, "attack") == (3, 0, 0)

label test_old_save:
    scene
    $ met_crew = ["ronaldus", "katie", "katherine"]
    call after_load
    "Migration finished."
    return

label test_gym_phone:
    scene
    $ location = "Training Gym"
    $ met_crew = ["ronaldus", "katie", "madison"]
    call open_phone
    return

label test_character_visits:
    $ day = 1
    $ period = "Afternoon"
    $ character_scenes = {"katie": 0, "nicole": 0, "allison": 0, "madison": 0}
    call character_visit("katie")
    "Katie first visit complete."
    call character_visit("katie")
    "Katie second visit complete."
    call character_visit("nicole")
    "Nicole first visit complete."
    call character_visit("nicole")
    "Nicole second visit complete."
    call character_visit("allison")
    "Allison first visit complete."
    call character_visit("allison")
    "Allison second visit complete."
    call character_visit("madison")
    "Madison first visit complete."
    call character_visit("madison")
    "Madison second visit complete."
    call character_visit("madison")
    "Repeat visit complete."
    return

label test_fleet_exercise:
    $ period = "Morning"
    $ location = "Bridge"
    $ fleet_exercises = 0
    $ fleet_results = {"success": 0, "partial": 0, "failure": 0}
    call fleet_exercise
    "Exercise finished."
    return

label test_navigation:
    $ day = 1
    $ period = "Morning"
    $ location = "State Room"
    $ met_crew = ["ronaldus", "katie", "nicole"]
    jump ship_loop

testcase game_updates:
    $ test_music_queue()
    $ test_fleet_rules()
    run Start()
    advance until "First Speaker? Your morning briefing is ready. So is the report you asked me not to soften."
    assert eval set(renpy.get_attributes("ronaldus")) == {"uniform"}
    assert eval set(renpy.get_attributes("katie")) == {"uniform", "concerned"}
    advance until "That sounds ominous, Colonel. Come in."
    assert eval set(renpy.get_attributes("ronaldus")) == {"uniform", "neutral"}
    advance until screen "choice"
    click "Admit that she has a point."
    advance until screen "choice"
    click "Invite Nicole in now."
    advance until "Second-Class Attendant Nicole Roberts reporting, First Speaker. Colonel."
    assert eval set(renpy.get_attributes("nicole")) == {"uniform", "concerned"}
    assert eval renpy.get_attributes("katie") is None
    advance until "He's learning."
    assert eval set(renpy.get_attributes("katie")) == {"uniform", "happy"}
    assert eval renpy.get_attributes("nicole") is None

    run Jump("dormitory")
    advance until screen "choice"
    click "Madison"
    advance until "Second-Class Attendant Madison Reese. I'm eighteen. It's a pleasure to meet you, First Speaker."
    assert eval set(renpy.get_attributes("ronaldus")) == {"casual"}
    assert eval set(renpy.get_attributes("madison")) == {"casual", "neutral"}
    advance until "A little intimidating, but the gym already feels familiar. I'm looking forward to meeting everyone."
    assert eval set(renpy.get_attributes("madison")) == {"casual", "happy"}

    run Jump("test_old_save")
    advance until "Migration finished."
    assert eval met_crew == ["ronaldus", "katie", "madison"]

    run Jump("test_gym_phone")
    pause until screen "phone"
    click "Madison Reese"
    click "Contact"
    advance until "Good to hear from you, First Speaker. Until next time."
    assert eval set(renpy.get_attributes("ronaldus")) == {"training"}
    assert eval "casual" in renpy.get_attributes("madison")

testcase character_progression:
    run Jump("test_character_visits")
    advance until screen "choice"
    click "Ask what she enjoys for herself."
    advance until "Katie first visit complete."
    assert eval character_scenes["katie"] == 1
    assert eval period == "Evening"
    advance until screen "choice"
    click "Suggest a call to her brothers."
    advance until "Katie second visit complete."
    assert eval character_scenes["katie"] == 2
    advance until screen "choice"
    click "Describe watching the stars."
    advance until "Nicole first visit complete."
    assert eval character_scenes["nicole"] == 1
    advance until screen "choice"
    click "Offer to help arrange a room."
    advance until "Nicole second visit complete."
    assert eval character_scenes["nicole"] == 2
    advance until screen "choice"
    click "Ask about her favorite imagined ending."
    advance until "Allison first visit complete."
    assert eval character_scenes["allison"] == 1
    advance until screen "choice"
    click "Suggest writing without an ending."
    advance until "Allison second visit complete."
    assert eval character_scenes["allison"] == 2
    advance until screen "choice"
    click "Ask about her team."
    advance until "Madison first visit complete."
    assert eval character_scenes["madison"] == 1
    advance until screen "choice"
    click "Agree to exchange reminders."
    advance until "Madison second visit complete."
    assert eval character_scenes["madison"] == 2
    advance until "The gym crew is planning another friendly contest. No one has to compete."
    advance until "Repeat visit complete."
    assert eval character_scenes["madison"] == 2
    assert eval day == 3 and period == "Evening"

testcase convoy_exercise:
    run Jump("test_fleet_exercise")
    advance until screen "fleet_battle"
    click "Attack: deal 2 damage, no protection"
    click "Maneuver: deal 1 damage, prevent 1 damage"
    click "Attack: deal 2 damage, no protection"
    advance until "Exercise finished."
    assert eval fleet_results["success"] == 1
    assert eval fleet_exercises == 1 and period == "Afternoon"

testcase navigation_and_contacts:
    run Jump("test_navigation")
    pause until screen "ship_hub"
    click "Bridge"
    pause until screen "ship_hub"
    assert eval location == "Bridge" and period == "Morning"
    click "Open phone"
    pause until screen "phone"
    click "Close phone"
    pause until screen "ship_hub"
    assert eval location == "Bridge" and period == "Morning"
    click "Dormitory"
    pause until screen "ship_hub"
    click "Visit the attendants"
    advance until screen "choice"
    click "Allison"
    advance until "Allison is now available in your phone."
    assert eval "allison" in met_crew and "madison" not in met_crew

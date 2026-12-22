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

testcase game_updates:
    $ test_music_queue()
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

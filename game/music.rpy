init python:
    def queue_shuffled_music():
        tracks = [
            path for path in renpy.list_files()
            if path.lower().startswith("audio/")
            and path.lower().endswith((".ogg", ".opus", ".mp3", ".mp2", ".flac", ".wav"))
        ]
        if tracks:
            renpy.random.shuffle(tracks)
            playing = renpy.music.get_playing(channel="music")
            if len(tracks) > 1 and tracks[0] == playing:
                tracks[0], tracks[1] = tracks[1], tracks[0]
            renpy.music.queue(tracks, channel="music", loop=False)

    renpy.music.set_queue_empty_callback(queue_shuffled_music, channel="music")

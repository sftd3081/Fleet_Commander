# Fleet Commander

A Ren'Py visual novel aboard the Hyperion, flagship of the First Fleet.
All characters are adults. The current build is a playable foundation, not
finished artwork or a complete game.

## Running

Install the Ren'Py SDK, add this repository as a project in the launcher, and
select **Launch Project**. Alternatively, run `renpy.sh /path/to/Fleet_Commander`
from the SDK directory. To check the scripts, use
`renpy.sh /path/to/Fleet_Commander lint`.

After the introduction, the current room remains visible behind the top-right
navigation menu. Travel freely between the five rooms, open the phone, or choose
an available room activity. Activities and waiting advance the clock; travel
and phone calls do not. At the end of the night, the next day starts in the
state room. Meet Allison and Madison in the dormitory to add them to the phone.
The phone shows known characters' profiles and lets you contact them.

Speak with Katie in the state room and visit Nicole, Allison, and Madison in
the dormitory. Each character has two conversations that play in order,
followed by shorter repeatable visits. Allison and Madison must be introduced
before their conversations begin. A completed visit advances one period.
Existing saves retain their contacts and start the new conversations at the
beginning.

In the morning, visit the bridge for a convoy-defense simulation. Each turn
shows the next incoming attack; attack damages raiders, defend reduces incoming
damage, and maneuver does some of both. Suppressing the raiders prevents their
attack that turn. Protect the convoy and defeat the raiders within four turns:
victory requires at least three convoy integrity, a surviving convoy with
less integrity or raiders remaining is a partial result, and losing all
integrity is failure. Results are recorded on Ronaldus's phone profile but
have no lasting fleet penalties. Each exercise advances one period.

## Extending the game

- `game/characters.rpy` contains character definitions, profile data, and
  placeholder portraits and sprites. Add art under `game/images/<character>/`:
  `portrait.png`, `side_neutral.png`, `side_happy.png`, `side_concerned.png`,
  and `uniform.png`, `casual.png`, `training.png`. Portraits display in the
  phone; side images are used for dialogue, and outfit images are used for
  character sprites. Expressions retain the current outfit. Missing files
  continue to use placeholders.
- Add room backgrounds under `game/images/backgrounds/`, named
  `state_room.png`, `bridge.png`, `dormitory.png`, `training_gym.png`, and
  `study.png`. Missing backgrounds use distinct labeled placeholders; the
  corresponding image appears automatically once installed.
- Add music files under `game/audio/` (including subfolders). Ogg Vorbis,
  Opus, MP3, MP2, FLAC, and 16-bit PCM WAV files are supported. The game
  shuffles all tracks, plays each once per shuffle, and then reshuffles.
  An empty folder plays no music. Restart the game after adding files.
- `game/script.rpy` contains the introduction.
- `game/ship.rpy` contains locations, the daily clock, and activities.
- `game/character_scenes.rpy` contains character visit progression and scenes.
- `game/phone.rpy` contains the phone and contact interactions.

Add a profile and character definition for each new adult character, then add
their identifier to `met_crew` only when the player meets them. Add their phone
dialogue in `open_phone`. Add locations to `rooms` and their activities to the
ship hub. The fleet exercise is a standalone simulation and can be extended
with additional scenarios later.

## Visual asset inventory

Paths are relative to `game/`. The character and background folders contain
only `.gitkeep` files: none of the requested art has been added yet.

```text
images/
  ronaldus/       portrait.png, side_neutral.png, side_happy.png, side_concerned.png,
                  uniform.png, casual.png, training.png (all needed)
  katie/          same seven character files (all needed)
  nicole/         same seven character files (all needed)
  allison/        same seven character files (all needed)
  madison/        same seven character files (all needed)
  backgrounds/    state_room.png, bridge.png, dormitory.png, training_gym.png,
                  study.png (all needed)
gui/
  bubble.png, frame.png, game_menu.png, main_menu.png, namebox.png, notify.png,
  nvl.png, skip.png, textbox.png, thoughtbubble.png, window_icon.png
  bar/            bottom.png, left.png, right.png, top.png
  button/         check_foreground.png, check_selected_foreground.png,
                  choice_hover_background.png, choice_idle_background.png,
                  hover_background.png, idle_background.png,
                  quick_hover_background.png, quick_idle_background.png,
                  radio_foreground.png, radio_selected_foreground.png,
                  slot_hover_background.png, slot_idle_background.png
  overlay/        confirm.png, game_menu.png, main_menu.png
  scrollbar/      horizontal_hover_bar.png, horizontal_hover_thumb.png,
                  horizontal_idle_bar.png, horizontal_idle_thumb.png,
                  vertical_hover_bar.png, vertical_hover_thumb.png,
                  vertical_idle_bar.png, vertical_idle_thumb.png
  slider/         horizontal_hover_bar.png, horizontal_hover_thumb.png,
                  horizontal_idle_bar.png, horizontal_idle_thumb.png,
                  vertical_hover_bar.png, vertical_hover_thumb.png,
                  vertical_idle_bar.png, vertical_idle_thumb.png
  phone/
    nvl.png, textbox.png
    bar/          bottom.png, left.png, right.png, top.png
    button/       same files as gui/button/ except the two quick_* files
    overlay/      confirm.png, game_menu.png, main_menu.png
    scrollbar/    same eight files as gui/scrollbar/
    slider/       same eight files as gui/slider/
```

All listed `gui/` files exist. The `images/` entries are expected filenames,
not existing artwork.
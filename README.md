# Fleet Commander

A Ren'Py visual novel aboard the Hyperion, flagship of the First Fleet.
All characters are adults. The current build is a playable foundation, not
finished artwork or a complete game.

## Running

Install the Ren'Py SDK, add this repository as a project in the launcher, and
select **Launch Project**. Alternatively, run `renpy.sh /path/to/Fleet_Commander`
from the SDK directory. To check the scripts, use
`renpy.sh /path/to/Fleet_Commander lint`.

After the introduction, travel freely between the five rooms. Visit the bridge
in the morning for a short fleet exercise, or use the other rooms for
conversations and activities. Activities and waiting advance the clock; travel
and phone calls do not. At the end of the night, the next day starts in the
state room. Meet Allison and Katherine in the dormitory to add them to the
phone. The phone shows known characters' profiles and lets you contact them.

## Extending the game

- `game/characters.rpy` contains character definitions, profile data, and
  placeholder portraits and sprites. Add art under `game/images/<character>/`:
  `portrait.png`, `side_neutral.png`, `side_happy.png`, `side_concerned.png`,
  and `uniform.png`, `casual.png`, `training.png`. Portraits display in the
  phone; side images are used for dialogue, and outfit images are used for
  character sprites. Missing files continue to use placeholders.
- Add room backgrounds under `game/images/backgrounds/`, named
  `state_room.png`, `bridge.png`, `dormitory.png`, `training_gym.png`, and
  `study.png`. Missing backgrounds use the default dark color.
- `game/script.rpy` contains the introduction.
- `game/ship.rpy` contains locations, the daily clock, and activities.
- `game/phone.rpy` contains the phone and contact interactions.

Add a profile and character definition for each new adult character, then add
their identifier to `met_crew` only when the player meets them. Add their phone
dialogue in `open_phone`. Add locations to `rooms` and their activities to the
ship hub. The fleet exercise and other activities are intentionally simple
starting points for later systems.
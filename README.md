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
  labeled placeholder portraits and sprites. Replace the placeholders with
  expression images named `side <character> <expression>` and outfit images
  named `<character> <outfit>`.
- `game/script.rpy` contains the introduction.
- `game/ship.rpy` contains locations, the daily clock, and activities.
- `game/phone.rpy` contains the phone and contact interactions.

Add a profile and character definition for each new adult character, then add
their identifier to `met_crew` only when the player meets them. Add their phone
dialogue in `open_phone`. Add locations to `rooms` and their activities to the
ship hub. The fleet exercise and other activities are intentionally simple
starting points for later systems.
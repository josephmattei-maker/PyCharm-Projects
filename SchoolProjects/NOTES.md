# School Projects — Dev Notes

## Escape Room (`Escape Room.py`)

**Last worked on:** 2026-06-23

### Project Overview
A text-based escape room game built across SDE lessons 5–10.

| Lesson | Topic | Status |
|--------|-------|--------|
| L5 | Input & If/Else — intro + player name | Done |
| L6 | Random & While Loops — random rooms + game loop | Done |
| L7 | 2D Maps & Movement — grid map + N/S/E/W movement | In Progress |
| L8 | Puzzle Functions — refactor puzzles into functions + walls | Not Started |
| L9 | Final Customization — theme, story, win/lose screens | Not Started |
| L10 | Polish & Stretch — key item, time limit, hunger, math puzzle | Not Started |

### Current State
- Map generation (`generate_map`) and room generation (`room_gen`) are implemented.
- Exit (`e`) and Key (`k`) tiles are placed randomly on the map.
- `main()` prints the map but movement/player logic is not yet implemented.
- `intro()` and `password()` functions exist but are not wired into `main()`.

### Room Types Defined
- `#` — Wall
- `t` — Treasure (chest, healing item, weapon, tool)
- `h` — Hazard (goblin, booby trap, mimic chest)
- `p` — Puzzle/Event (door choice, wishing well, gargoyle riddle, library)
- `e` — Exit
- `k` — Key

### Next Steps
- Add player starting position and N/S/E/W movement input loop in `main()`
- Wire room encounter logic based on tile type
- Track player inventory (key item)
- Implement win/lose conditions (reach exit with key = win)

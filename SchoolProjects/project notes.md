# Escape Room Todo

1. Random player spawn on any valid tile (t, h, p) — exclude walls, exit, and key
2. Print available directions after each move (tell player which ways aren't walls)
3. Player inventory system — at minimum a boolean `has_key` to track key pickup
   - List of items, some items increase stats, some can be consumed etc.
4. Win/lose condition — reaching `e` only works if `has_key` is True
5. Room encounter logic — entering `h`, `t`, or `p` triggers the relevant event
   - Hazard: (Enemy, Event) → (Gremlins, Snake), (Mimic Chest, Booby Trapped Hallway)
   - Treasure: (Chest, Consumable, Weapon, Tool)
   - Puzzle: (Pick a Door, Gargoyle Riddle, Wishing Well)
7. Intro sequence — print story, ask name, explain controls before the loop starts
8. Game over screen + option to replay without restarting the script

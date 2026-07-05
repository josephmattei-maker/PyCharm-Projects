import random
from collections import defaultdict

# ── replicate game ────────────────────────────────────────────

random_room = random.choice(['t', 'h'])

SIZE = 6  # inner playable area (excludes border walls)
TOTAL = SIZE + 2  # full map dimension including walls

def room_gen():
    room_count = {'#': 0,'t': 0,'h': 0, 'k': 0, 'e': 0, 'p': 0}
    room_chance = [50, 17, 17, 16]
    room_types = ['#', 't', 'h', 'p']
    room_set = ['#']
    while len(room_set) < SIZE + 1:
        n = random.choices(room_types, weights=room_chance, k=1)[0]
        room_set.append(n)
        room_count[n] += 1
        if room_count['#'] > 4 and '#' in room_types:
            idx = room_types.index('#'); room_types.pop(idx); room_chance.pop(idx)
        if room_count['t'] > 1 and 't' in room_types:
            idx = room_types.index('t'); room_types.pop(idx); room_chance.pop(idx)
        if room_count['h'] > 1 and 'h' in room_types:
            idx = room_types.index('h'); room_types.pop(idx); room_chance.pop(idx)
        if room_count['p'] > 2 and 'p' in room_types:
            idx = room_types.index('p'); room_types.pop(idx); room_chance.pop(idx)
    room_set.append('#')
    return room_set

def open_neighbours(game_map, row, col):
    count = 0
    for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        if game_map[row+dr][col+dc] != '#':
            count += 1
    return count

def generate_map():
    rr = random.choice(['t', 'h'])
    wall_row = ['#'] * TOTAL
    game_map = [wall_row[:]] + [room_gen() for _ in range(SIZE)] + [wall_row[:]]

    # place exit
    while True:
        rand_row = random.choice(game_map); idx = random.randint(1, SIZE)
        if rand_row[idx] in ['h','t','p']: rand_row[idx] = 'e'; break
    # place key (different row from exit)
    while True:
        rand_row = random.choice(game_map)
        if 'e' in rand_row: continue
        idx = random.randint(1, SIZE)
        if rand_row[idx] in ['h','t','p']: rand_row[idx] = 'k'; break

    # middle highway row
    mid = SIZE // 2
    for n in range(1, SIZE + 1):
        if game_map[mid][n] == '#': game_map[mid][n] = rr

    # ensure e and k accessible vertically
    for row in range(1, SIZE + 1):
        for col in range(1, SIZE + 1):
            if game_map[row][col] in ['e','k']:
                if game_map[row-1][col] == '#': game_map[row-1][col] = rr
                if game_map[row+1][col] == '#': game_map[row+1][col] = rr
    game_map[0] = wall_row[:]
    game_map[SIZE + 1] = wall_row[:]

    # step 2: 3+ open neighbours → wall (skip e/k)
    for row in range(1, SIZE + 1):
        for col in range(1, SIZE + 1):
            if game_map[row][col] in ['#','e','k']: continue
            if open_neighbours(game_map, row, col) >= 3:
                game_map[row][col] = '#'

    # step 3: isolated tile → remove one adjacent interior wall
    for row in range(1, SIZE + 1):
        for col in range(1, SIZE + 1):
            if game_map[row][col] == '#': continue
            if open_neighbours(game_map, row, col) == 0:
                candidates = []
                for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nr, nc = row+dr, col+dc
                    if 1 <= nr <= SIZE and 1 <= nc <= SIZE and game_map[nr][nc] == '#':
                        candidates.append((nr, nc))
                if candidates:
                    wr, wc = random.choice(candidates)
                    game_map[wr][wc] = rr

    # step 2 again
    for row in range(1, SIZE + 1):
        for col in range(1, SIZE + 1):
            if game_map[row][col] in ['#','e','k']: continue
            if open_neighbours(game_map, row, col) >= 3:
                game_map[row][col] = '#'

    return game_map

# ── simulation ────────────────────────────────────────────────

RUNS = 25000

total_tiles        = defaultdict(int)
row_tile_counts    = defaultdict(lambda: defaultdict(int))
col_tile_counts    = defaultdict(lambda: defaultdict(int))
e_rows             = defaultdict(int)
k_rows             = defaultdict(int)
e_cols             = defaultdict(int)
k_cols             = defaultdict(int)
inaccessible_total = 0
accessible_total   = 0
adjacency_counts   = defaultdict(int)

for _ in range(RUNS):
    gm = generate_map()

    for r in range(TOTAL):
        for c in range(TOTAL):
            tile = gm[r][c]
            total_tiles[tile] += 1
            row_tile_counts[r][tile] += 1
            col_tile_counts[c][tile] += 1

            if tile != '#' and 1 <= r <= SIZE and 1 <= c <= SIZE:
                n = open_neighbours(gm, r, c)
                adjacency_counts[n] += 1
                if n == 0:
                    inaccessible_total += 1
                else:
                    accessible_total += 1

            if tile == 'e': e_rows[r] += 1; e_cols[c] += 1
            if tile == 'k': k_rows[r] += 1; k_cols[c] += 1

# ── report ────────────────────────────────────────────────────

print(f"{'='*54}")
print(f"  MAP SIMULATION REPORT  ({RUNS} runs)")
print(f"{'='*54}\n")

print("── OVERALL TILE COUNTS ──")
for t in ['#','t','h','p','e','k']:
    print(f"  {t}  total: {total_tiles[t]:7}   avg per map: {total_tiles[t]/RUNS:.2f}")

print(f"\n── ACCESSIBILITY ──")
print(f"  Accessible tiles   avg per map: {accessible_total/RUNS:.2f}")
print(f"  Inaccessible tiles avg per map: {inaccessible_total/RUNS:.2f}")

print(f"\n── ADJACENCY ──")
total_nw = sum(adjacency_counts.values())
for n in range(5):
    c = adjacency_counts[n]
    print(f"  {n} open neighbours:  avg/map: {c/RUNS:5.2f}   ({c/total_nw*100:.1f}%)")

print(f"\n── EXIT SPAWN ──")
print("  row: " + "  ".join(f"r{r}:{e_rows[r]/RUNS*100:.1f}%" for r in range(1, SIZE+1)))
print("  col: " + "  ".join(f"c{c}:{e_cols[c]/RUNS*100:.1f}%" for c in range(1, SIZE+1)))

print(f"\n── KEY SPAWN ──")
print("  row: " + "  ".join(f"r{r}:{k_rows[r]/RUNS*100:.1f}%" for r in range(1, SIZE+1)))
print("  col: " + "  ".join(f"c{c}:{k_cols[c]/RUNS*100:.1f}%" for c in range(1, SIZE+1)))

print(f"\n── TILE FREQ BY ROW (avg/map) ──")
print(f"  {'row':<5} {'#':>6} {'t':>6} {'h':>6} {'p':>6} {'e':>6} {'k':>6}")
for r in range(TOTAL):
    row = row_tile_counts[r]
    print(f"  r{r:<4} " + "  ".join(f"{row[t]/RUNS:>5.2f}" for t in ['#','t','h','p','e','k']))

print(f"\n── TILE FREQ BY COL (avg/map) ──")
print(f"  {'col':<5} {'#':>6} {'t':>6} {'h':>6} {'p':>6} {'e':>6} {'k':>6}")
for c in range(TOTAL):
    col = col_tile_counts[c]
    print(f"  c{c:<4} " + "  ".join(f"{col[t]/RUNS:>5.2f}" for t in ['#','t','h','p','e','k']))

for row in gm:
    print(*row)
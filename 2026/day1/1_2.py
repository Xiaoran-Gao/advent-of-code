with open("advent-of-code/2026/day1/input.txt", "r") as f:
    all_ids = f.read().splitlines()

counts = {}

for i in all_ids:
    counts[i] = counts.get(i, 0) + 1

asc_counts = sorted(counts.items(), key=lambda x: x[1])

print(int(asc_counts[0][0]) * int(asc_counts[1][0]) * int(asc_counts[2][0]))

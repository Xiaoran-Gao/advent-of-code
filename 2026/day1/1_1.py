with open("advent-of-code/2026/day1/input.txt", "r") as f:
    all_ids = f.read().splitlines()

counts = {}

for i in all_ids:
    counts[i] = counts.get(i, 0) + 1

desc_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)

print(int(desc_counts[0][0]) * int(desc_counts[1][0]) * int(desc_counts[2][0]))

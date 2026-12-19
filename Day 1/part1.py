from pathlib import Path
import math

input_path = Path(__file__).with_name("input.txt")

with input_path.open("r") as data:
    lines = data.read().strip().splitlines()
    
tally = {}

for line in lines:
    tally[int(line)] = tally.get(int(line), 0) + 1

tally = {k: v for k, v in sorted(tally.items(), key=lambda item: item[1], reverse=True)}
highest = list(tally.keys())[:3]
lowest = list(tally.keys())[-3:]
total = math.prod(lowest)
print(total)
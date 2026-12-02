from pathlib import Path

from utils import get_file_content

dir_path = Path(__file__).resolve().parent
program = get_file_content(dir_path / "input.txt").rstrip()

colors = ["r", "o", "y", "g", "b", "v"]

colors_count = {key: 0 for key in colors}

for char in program:
    colors_count[char] += 1

rearranged_program = ""

for i in range(0, -len(colors), -1):
    rearranged_program += colors[i] * colors_count[colors[i]]


current_color_pos = colors.index("r")
distance = 0

for step in rearranged_program:
    next_color_pos = colors.index(step)

    if next_color_pos > current_color_pos:
        distance += next_color_pos - current_color_pos

    else:
        distance += (6 - current_color_pos) + next_color_pos

    current_color_pos = next_color_pos

print(distance)

from pathlib import Path

from utils import get_file_content

dir_path = Path(__file__).resolve().parent
program = get_file_content(dir_path / "./input.txt").rstrip()

colors = ["r", "o", "y", "g", "b", "v"]


distance = 0

current_color_pos = colors.index("r")

for i, step in enumerate(program):
    next_color_pos = colors.index(step)

    if next_color_pos > current_color_pos:
        distance += next_color_pos - current_color_pos

    else:
        distance += (6 - current_color_pos) + next_color_pos

    current_color_pos = next_color_pos

print(distance)

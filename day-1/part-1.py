from functools import reduce
from pathlib import Path

from utils import get_file_content

ids_dict = {}

dir_path = Path(__file__).resolve().parent
content = get_file_content(dir_path / "./input.txt")

id_list = [int(i) for i in content.splitlines()]

for id in id_list:
    if id in ids_dict:
        ids_dict[id] += 1
    else:
        ids_dict[id] = 1

count_list = sorted(ids_dict.items(), key=lambda item: item[1], reverse=True)
retained_count_list = [tuple[0] for tuple in count_list[:3]]

result = reduce(lambda a, b: a * b, retained_count_list)

print(retained_count_list)
print("result: ", result)

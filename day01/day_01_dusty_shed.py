import math
import sys

if len(sys.argv) != 2:
    print("Usage: day_1_dusty_shed.py [file_with_list_of_ids]")

# Read input from file line by line
id_list = open(sys.argv[1], "r")

id_frequency_list = {}

# Read an integer and put it in a dictionary. If a dictionary entry does not exist, add the integer as the key with value of 1. If it does exist, increment the integer.
for id in id_list:
    if int(id) not in id_frequency_list:
        id_frequency_list[int(id)] = 1
    else:
        id_frequency_list[int(id)] += 1

#print(id_frequency_list)

#sorted_id_frequency_list = dict(sorted(id_frequency_list.items(), key=lambda id: id[1], reverse=True))
sorted_id_high_frequency_list = dict(sorted(id_frequency_list.items(), key=lambda id: id[1], reverse=True)[:3])
sorted_id_low_frequency_list = dict(sorted(id_frequency_list.items(), key=lambda id: id[1])[:3])

print(f"High frequency: {math.prod(sorted_id_high_frequency_list.keys())}")
print(f"Low frequency: {math.prod(sorted_id_low_frequency_list.keys())}")

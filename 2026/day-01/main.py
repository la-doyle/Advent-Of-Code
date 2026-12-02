from pathlib import Path
import numpy as np

filepath = "2026/day-01/input1.txt"

num_ids = 3

with open(filepath) as f:
    ids = []
    for id in f:
        ids.append(int(id))

ids = np.array(ids)

uniqueIds, uniqueCounts = np.unique(ids, return_counts=True)    # Count unique ids and number of occurrence
sortedIndices = np.argsort(uniqueCounts)                        # Get sorted indices based on occurrences
sortedIds = uniqueIds[sortedIndices]                            # Sort ids in base on occurences

# Take the last n elements from the sorted list and multiply together
output = 1
for n in range(num_ids):
    output *= sortedIds[-(n+1)]

print(f"Output: {output}")



        
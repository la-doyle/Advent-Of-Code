import numpy as np

import utils.fileIO as io

num_ids = 3

# filepath = "2026/day-01/input2.txt"
# with open(filepath) as f:
#     ids = []
#     for id in f:
#         ids.append(int(id))

# ids = np.array(ids)
path = io.getInputPath(1)
ids = io.readIntArray(path)

uniqueIds, uniqueCounts = np.unique(ids, return_counts=True)    # Count unique ids and number of occurrence
sortedIndices = np.argsort(uniqueCounts)                        # Get sorted indices based on occurrences
sortedIds = uniqueIds[sortedIndices]                            # Sort ids in base on occurences

# Take the first n elements from the sorted list and multiply together
min_output = 1
for n in range(num_ids):
    min_output *= sortedIds[n]

# Take the last n elements from the sorted list and multiply together
max_output = 1
for n in range(num_ids):
    max_output *= sortedIds[-(n+1)]

print(f"Min. Output: {min_output}")
print(f"Max. Output: {max_output}")


        
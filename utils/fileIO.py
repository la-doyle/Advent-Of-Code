import sys
from pathlib import Path
import numpy as np

def getInputPath(i: int):
    dir = Path(sys.argv[0]).resolve().parent
    path = dir / f"input{i}.txt"
    return path

def readIntArray(i: int):
    with open(getInputPath(i)) as f:
        content = []
        for value in f:
            content.append(int(value))
    return np.array(content)





import sys
from pathlib import Path
import numpy as np

def getInputPath(i: int):
    script = Path(sys.argv[0]).resolve()
    print(script)
    path = script.parent / "inputs" / script.stem / f"input{i}.txt"
    return path

def readIntArray(path: Path):
    with open(path) as f:
        content = []
        for value in f:
            content.append(int(value))
    return np.array(content)





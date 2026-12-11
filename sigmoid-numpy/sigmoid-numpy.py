import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:

    arr = np.asarray(x, dtype=float)

    return 1/(1 + np.exp(-arr))
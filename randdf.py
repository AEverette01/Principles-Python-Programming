import sys
import numpy as np
import pandas as pd

def dataframe(int1, int2):
    np.random.seed(56)

    frame = pd.DataFram(np.random.randint(0, 100, size = (int1, int2)))

    print(frame)

int1 = int(sys.argv[1])
int2 = int(sys.argv[2])

dataframe(int1, int2)

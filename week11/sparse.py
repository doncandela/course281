import numpy as np
from scipy.sparse import lil_array

a = lil_array((10,10))

a[3,4] = 5
a[6,7] = 77

print(a.tocsr())
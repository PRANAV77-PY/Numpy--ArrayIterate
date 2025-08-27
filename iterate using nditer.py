#iterate on each scaler element

import numpy as np

arr = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])

for x in np.nditer(arr):
    print(x)


# iterate array with different data types

import numpy as np

arr = np.array([1,2,3])

for x in np.nditer(arr,flags = ['buffered'],op_dtypes = ['S']):
    print(x)


#iterate with different step size

import numpy as np

arr = np.array([[1,2,3,4],[4,5,6,7]])

for x in np.nditer(arr[:, ::2]):
    print(x)
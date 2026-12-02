import numpy as np
import pandas as pd

from pandas import DataFrame

#creating an array of 3,7 with numbers 2910237 on each line

myArray = np.array([[2, 9, 1, 0, 2, 3, 7],
                    [4, 18, 2, 0, 4, 6, 14],
                    [6, 27, 3, 0, 6, 9, 21]])


#displaying 2nd and 3rd rows using fancy indexing
print(myArray[[1, 2]])


newArray = [2, 9, 1, 0, 2, 3, 7]
#printing length of the array
print(len(newArray))
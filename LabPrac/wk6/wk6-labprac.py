import pandas as pd
import numpy as np
from pandas import DataFrame

new_df = pd.DataFrame(np.random.rand(5, 3), columns=['A', 'B', 'C'])
print(new_df)
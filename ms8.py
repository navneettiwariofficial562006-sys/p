# Write a Python program that:

# Creates a NumPy array using a Python list

# Performs indexing and slicing

# Creates a Pandas DataFrame from a dictionary

# Performs indexing & concatenation
import numpy as np
import pandas as pd

# -------- NumPy Array Creation ---------
py_list = [10, 20, 30, 40, 50]
np_array = np.array(py_list)

print("NumPy Array:", np_array)

# Indexing
print("Element at index 2:", np_array[2])

# Slicing 
print("Slice 1 to 3:", np_array[1:4])


# -------- Pandas DataFrame Creation ---------
data1 = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [20, 22, 23]
}

data2 = {
    "Name": ["David", "Eva"],
    "Age": [21, 24]
}

df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)

print("\nDataFrame 1:\n", df1)
print("\nDataFrame 2:\n", df2)

# Indexing in DataFrame
print("\nName Column:\n", df1["Name"])

# Row indexing
print("\nFirst Row:\n", df1.iloc[0])

# Concatenation
merged_df = pd.concat([df1, df2], ignore_index=True)
print("\nConcatenated DataFrame:\n", merged_df)

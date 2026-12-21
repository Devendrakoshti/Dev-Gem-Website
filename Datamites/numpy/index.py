# Type of Arrays
A 1D - array - called - vector
A 2D - array - called - matrix
A 3D - array - called - tensor
Any dimension array called NDarray

arrmul=arr_1d*2
arrmul
array([2,4,6,8,10])
import time
start=time.time()
ls=[]
for i in range(1000000):
    ls.append(i)
print(time.time()-start)

start=time.time()
arr=np.arang(1,100000)
print(time.time()start)

# 2D - array -
arr_2d=np.array([[1,2,3],[4,5,6,7]])

# 3D - array -
arr_3d=np.array([[[1,2],[3,4]],[[5,6],[7,8]]])

# Arrange array
arr_range=np.arange(1,10)
arr_range

# Reshape array
arr_reshape=np.arange(1,10).reshape(3,3) #(3,3)column rows
arr_reshape

# 3D - array - Reshape
arr_reshape=np.arange(1,13).reshape(3,2,2) #(3,2,2) 3D array with 3 layers, 2 rows, and 2 columns
arr_reshape

zeros=np.zeros((3,3)) # 3x3 array of zeros
zeros=np.zeros((3,3)).astype("int32") # 3x3 array of zeros

ones=np.ones((3,3)) # 3x3 array of ones
ones=np.ones((3,3)).astype("int32") # 3x3 array of ones

full=np.full((3,3),5) # 3x3 array filled with 5

# Identity matrix

identity=np.eye(3,3) # 3x3 identity matrix


iden=np.identity(3) # 3x3 identity matrix

# Linear Space
# Make a 1D array of evenly spaced numbers over a specified interval.
linear_space=np.linspace(1,10) # evenly spaced numbers between 1 and 10 "50"
linear_space=np.linspace(1,10,10) # 10 evenly spaced numbers between 1 and 10 "10"

# create any array
up.array() - up.full() - up.zeros() - up.ones() - up.eye() - up.identity() - up.linspace() - up.arange()- up.reshape()

arr_1d=np.array([1,2,3,4,5])
arr_1d.size # size of array shows the number of elements in the array
arr_1d.shape # shape of array shows the dimensions of the array

# Number of Dynamic Arrays
arr_2d.ndim # Number of dimensions of the array 
arr_3d.ndim # Number of dimensions of the array

arr_4d=p.array([[[[1,2],[3,4]],[[5,6],[7,8]]]])

arr_4d.ndim # Number of dimensions of the array

# Check Data type
arr_4d.dtype # Data type of the array

# Change Data type
arr_4d.astype("int")


# Transpose of an array
# Row covrersion to column and column conversion to row
transpose=arr_2d.T # Transpose of 2D array


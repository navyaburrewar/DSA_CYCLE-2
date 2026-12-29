import numpy as np
arr=np.array([1,2,3,4,5,6])
print(arr)
print(type(arr))

# output
# [1 2 3 4 5 6]
# <class 'numpy.ndarray'>



import numpy 
arr=numpy.array([2,4,6,8,10])
print(arr)

# output
# [ 2  4  6  8 10]



import numpy as np
print(np.__version__)

# output
## .4.6



## create a numpy ndarray obj
import numpy as np 
arr=np.array([2,3,5,6])
print(arr)
print(type(arr))

# output
# [2 3 5 6]
# <class 'numpy.ndarray'>




## dimentions

## 0 -dimention
import numpy as np
arr=np.array(43)
print(arr)


## 1 -dimentions array
import numpy as np
arr=np.array([1,2,3,4,5])
print(arr)


## 2-dimentions array
import numpy as np
arr=np.array([[2,3,4,4],[3,4,5,6]])
print(arr)


## 3 -dimentionals array
import numpy as np
arr=np.array([[[1,2,3],[2,3,4]],[[1,2,3],[5,6,7]]])
print(arr)


# output
# 43
# [1 2 3 4 5]
# [[2 3 4 4]
#  [3 4 5 6]]
# [[[1 2 3]
#   [2 3 4]]

#  [[1 2 3]
#   [5 6 7]]]




#  checking diemtionalities
import numpy as np
a=np.array(43)
b=np.array([1,2,3,4])
c=np.array([[1,2,2],[3,4,5]])
d=np.array([[[1,2,3,],[3,4,5]],[[1,2,3],[3,4,5]]])
print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)

## output

0
1
2
3




## high dimentional arrays
import numpy as np
arr=np.array([1,2,3,4,5],ndmin=5)
print(arr)
print("number of dimentions :",arr.ndim)

## ouput
# [[[[[1 2 3 4 5]]]]]
# number of dimentions : 5




# numpy array indexing 
import numpy as np
arr=np.array([1,2,3,4])
print(arr[0])

## sum of elemnts
import numpy as np
arr=np.array([1,2,3,4])
print(arr[2]+arr[3])


## accesing in 2-d arrays
import numpy as np
arr=np.array([[1,2,3,4,],[4,5,6,7]])
print("2 nd ele of 2 nd row:",arr[0,3])


## acessing in 3-D arrays
import numpy as np
arr=np.array([[[1,2,3],[4,5,5]],[[3,4,5],[5,6,7]]])
print(arr[0,1,2])


## negative indesxing
import numpy as np
arr=np.array([[1,2,3,4],[4,5,6,6]])
print("last ele of 1 st row:",arr[1,-1])


## output
# 1
# 7
# 2 nd ele of 2 nd row: 4
# 5
# last ele of 1 st row: 6


## numpy arry slicing
import numpy as np
arr=np.array([1,2,3,4,5,6,7])
print(arr[2:5])
print(arr[:4])
print(arr[:])
print(arr[:2])

## negative indexcing
print(arr[::2])
print(arr[-1:2])

# output
# [3 4 5]
# [1 2 3 4]
# [1 2 3 4 5 6 7]
# [1 2]
# [1 3 5 7]
# []


# # slicing 2-D arrays
import numpy as np
arr=np.array([[1,2,3,4],[4,5,6,7]])
print(arr[1,1:4])
print(arr[0,1:4])

# output..
# [5 6 7]
# [2 3 4]
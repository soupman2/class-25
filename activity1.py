a=[3,1,4,1,5,9,2,6]
even=[i for i in a if i%2==0]
print(even)
odd=[i for i in a if i%2!=0]
print(odd)

x={str(j): j**4 for j in [1,2,3,4,5,6,7,8,9,10]}
print(x)
#Square of numbers 
l=[2,3,4,5]
res=[i**2 for i in l]
print(res)

# Even Numbers from a list
l=[2,3,4,5,6,7]
res=[i for i in l if i%2==0]
print(res)


#Length of Each Word
l=["apple","ball","sunflower"]
res=[len(i) for i in l]
print(res)

# Convert to Uppercase
l=["apple","ball","sunflower"]
res=[i.upper() for i in l]
print(res)

#Numbers Greater Than a Given Value
l=[1,2,3,9,12,34,56]
k=9
res=[i for i in l if i>k]
print(res)

# Extract First Character of Each String
strings = ["apple", "banana", "cherry", "date"]
first_chars = [s[0] for s in strings]
print(first_chars)

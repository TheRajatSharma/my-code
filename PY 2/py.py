# LISTS AND TUPLES

# Explain that the strings are immutable with this example.
import numbers


b = "Python is the best programming language"
print(b.replace("best", "worst"))

# LIST INDEXING (Lists are mutable)
a = ["Rajat", 1, 2.3, True, None]
print(a)

a = ["Rajat", 1, 2.3, True, None]
print(a[2])

a = ["Rajat", 1, 2.3, True, None]
print(a[1:3])

#Change value at any index in the list
a[0] = "CodeWithRajat"
print(a)

a[3] = 3.14
print(a[3])

#List Slicing
a = ["Rajat", 1, 2.3, True, None, "Hello", "World"]
print(a[1:4:2])

#Append function (add anythin g at the end of the list)
a.append(7)
print(a)

#Sort function
numbers = [5, 2, 9, 1, 5, 6]
numbers.sort()
print(numbers)

#Reverse function
numbers.reverse()
print(numbers)

#Remove function removes the specified value from the list in this case 3 is not there in the list so it will throw an error
abc = ["Rajat", 1, 2.3, True, None]
abc.remove(3)
print(abc)

#Pop function removes the value at the specified index
deff = ["Rajat", 1, 2.3, True, None]
deff.pop(3)
print(deff)

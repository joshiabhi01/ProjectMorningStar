a=10.6
b="some string and it could be anything"
print(a)
c=False
print(b)
print(c)

#Lists
myList=[1,2,3,4,5,"six",7,8,9,10.65687,True]
print(myList)
print(b.capitalize())

intList=[1,2,3,4,5,6,7,8,9,10]
print(intList[2])
intList[2]=100
print(intList[2])
intList[2]=intList[3]
print(intList)
print(intList[:3])


newList=intList[:]
newList.append(intList)
print(newList)

#tuples
myTuple=(1,2,3,4)
print(myTuple)
print(myTuple[2])

#Sets
mySet={1,2,3,4,5,5}
print(mySet)
mySet.add(5)
print(mySet)

#Dictionaries
myDict={"name":"John","age":30,"city":"New York"}
print(myDict)
myDict["age"]=31
print(myDict)
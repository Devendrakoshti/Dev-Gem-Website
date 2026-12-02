text="Hello Phthon"
print(text)
print
text[::-1] reverse Oredre sliCing
text[11:5:-1] Reverse Print The Selected Letter 
text[+2:-8:-1] We Also Print The Reverse Letter
text.upper() text conver in upper case
text.lower() text Conver in lower case
text.title() first letter Capitale
text.capitalize() First word first letter capitalell
text.swapcase() Conver the all text in Reverse (Capital to small, small to capital)
text.strip() front and last all extra space remove
text.stipe().upper() Two function meger and run
text.lstrip() in last unwanted space remove
text.rstrip() in start unwanted space remove
text.find("are") find the word (first letter index given)
text.find("is") never find the "is" give a (-1) Value
text.count("a") lettre "a" show in string
text.replace("are","is") "are" replace to "is" word
text.split() every word seprate in "space"
sp+text.split("o")
text.split("o") every word seprate in "o". same as we use multiple wird ex: "the" "of" "in"
"o".join(sp) split all word convert in string value
text.isdigit() find the value we conver in number ans. (true:false)
text.isalnum() find te number and text in strintvalue
text.isalpha() find the alphabet in word n strint and variable/

## Truplte
01. inmutable
02. it is fast
03 vomo senesont
have 2  function  "count", "index"

tup1=(1,2,3,4,5,6,7,8)
id(tup1) convert in id
tup1{4}
tup1{0:4} in print give a starting 4 number
tup1.count(2) print the secon number of value
tup1.count(4) print the secon number of value

List write in []
01. List in mutiblelist write == Never change the "ID"
02. List in write string and number 
03. List in slow datastruclture

list1+[1,2,3,4,5,6,"a","b",7,8,9(4,5,6),23.45]
type(list1)
list[2]+33 change the second number value 
list[4]
list[1:4] print the 1 to 4 number value


## INSET  IN A LIST Total 3 types
APPEND IN A LIST = list1 in single value add in list
APPEND IN A LIST = list1=[1,2,3,4,5]
append(6) list1=[1,2,3,4,5,6]
list2=["a","b","c"]
list2.append("e") list2=["a","b","c","e"]
list2.append([1,2,3]) list2=["a","b","c","e"]
print(list2) list2=["a","b","c","e"]
print(list2) list2=["a","b","c","e",[1,2,3]]


Extend in a list add a vlue in last we must use "extend" function
Extend in a list = list1=[1,2,3,4,5]
list2=[6,7,8]
Extend working in itretions
list2.extend([9,10,11])
print(list2) list2=[6,7,8,9,10,11]
list2.extend("python") list2=[6,7,8,9,10,11,"p","y","t","h","o","n"]

Insert in a list
Insert in Slow process
list.insert(3,"python") list1=[1,2,3,"python",4,5]

## Delete in a list
remove(2)=delete in a first value in list. never same vlue dont second same vlue delete
list1.remove(3) list1=[1,2,"python",4,5]
pop()=delete in a last value in list. never same vlue dont second same vlue delete
list1.pop() list1=[1,2,"python",4]
print(list1) list1=[1,2,"python"]
pop(i)=delete in a index value in list
list1.pop(2) list1=[1,2,4]
print(list1) list1=[1,2,4]
clear()=delete in a all value in list
list1.clear() list1=[]
print(list1) list1=[]
[] this is a empty list

## generate empty list = list[]
## generate empty tuple = tuple()
ex of list = list1=[1,2,3,4,5,6,7,8]
ex of tuple = tup1=(1,) need a "," for genrate the tuple

## how to check the index of a value in a list
list1=[1,2,3,4,5,6,7,8]
list1.index(3) print the index of 3 value in list1
print(list1.index(3)) print the index of 3 value in list1

## "." is a dot operator in pythonv below is permanent changes
list1=[5,8,4,7,6,9,4,3,2,1]
list1.sort()
print(list1) = [1,2,3,4,4,5,6,7,8,9]
list1.sort(reverse=True)
print(list1) = [9,8,7,6,5,4,4,3,2,1]
sum(list1) sum of all value total provided
print(sum(list1)) = 49
max(list1) = 9 = give a max value in list
min(list1) = 1 = give a min value in list
length of list = len(list1) = 10 = give a total number of value in list

## Set in python
set write in {} = we never store in duplicte vlue in set
set in a half mutable
set in never a "index"
we never create a mpty set in python
ex. set1={} this is a empty dictionary
change the set value
set1={1,2,3,4,5,6,7,8,1}
print(set1) = {1,2,3,4,5,6,7,8} "remove automatic a duplicate value"
set.add("a") add a value in set
set never add a list ex value [1,2,3,4,5]
print(set1) = {1,2,3,4,5,6,7,8,"a"}
set.remove(1) remove a value in set, nevert find the value show the error
print(set1) = {2,3,4,5,6,7,8,"a"}
set.update([1,2,3,4,5]) add a multiple value in set
print(set1) = {1,2,3,4,5,6,7,8,"a"}
set.update("python") add a multiple value in set
print(set1) = {1,2,3,4,5,6,7,8,"a","p","y","t","h","o","n"}
set.discard(1) remove a value in set, nevert find the value never show the error
print(set1) = {2,3,4,5,6,7,8,"a","p","y","t","h","o","n"}
set.pop() remove a random value in set
print(set1) = {3,4,5,6,7,8,"a","p","y","t","h","o","n"}
Union in set = set1|set2 = add a two set value in one set
set1={1,2,3,4,5}
set2={5,6,7,8,9}
set3=set1|set2
print(set3) = {1,2,3,4,5,6,7,8,9}
set1.union(set2) = add a two set value in one set
set1={1,2,3,4,5}
set2={5,6,7,8,9}
set3=set1.union(set2)
print(set3) = {1,2,3,4,5,6,7,8,9}
set1|set2 = add a two set value in one set
set1={1,2,3,4,5}
set2={5,6,7,8,9}
set3=set1|set2
print(set3) = {1,2,3,4,5,6,7,8,9}
set1.intersection(set2) = find the common value in two set
set1={1,2,3,4,5}
set2={5,6,7,8,9}
set3=set1.intersection(set2)
print(set3) = {5}
set1-set2 = find the uncomman value in two set
set1={1,2,3,4,5}
set2={5,6,7,8,9}
set3=set1-set2
print(set3) = {1,2,3,4}
set1.difference(set2) = find the uncomman value in two set      
Supreset in python = set1.issuperset(set2) = find the set1 is superset of set2, set1 in also cover the set2 value
set1={1,2,3,4,5,6,7,8,9} 
set2={5,6,7,8,9}
print(set1.issuperset(set2)) = true
issubset in python = set2.issubset(set1) = find the set2 is subset of set1, set2 in also cover the set1 value
set1={1,2,3,4,5,6,7,8,9}
set2={5,6,7,8,9}
print(set2.issubset(set1)) = true

## fing the unique value in list and tuple
list1=[5,8,6,7,4,9,1,35,1,5,7,4,8]
list2=set(list1)
print(list2) = {1,4,5,6,7,8,9,35}

## 01-12-2026 Task
fruits=["kiwi","mango","Mango","melon","watermelon", "watermelon","Banana","banana","Orange", "orange"]
fruits_2 = fruits.lower()
print(fruits_2) = ["kiwi","mango","mango","melon","watermelon", "watermelon","banana","banana","orange", "orange"]
fruits=set(fruits)
print(fruits) = {"kiwi","mango","melon","watermelon", "banana","orange"}
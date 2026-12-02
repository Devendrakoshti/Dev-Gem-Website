fruits=["kiwi","mango","Mango","melon","watermelon", "watermelon","Banana","banana","Orange", "orange"]
fruits_2 = [fruit.lower() for fruit in fruits]
print(fruits_2) 
fruits_3=set(fruits_2)
print(fruits_3) 


i=1
while i<=20:
    if i==13:
        break
        print(i)
        i+=1
else:
    print("loop over")
print("Out of loop from break")
## Dictionary
# dictionary is mutable
# dictionary is Write in "{}"
# dictionary is Write in "{key : value}"
# dictionary can be number, string, tuple, set,

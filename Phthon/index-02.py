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
a1 = input("Enter First Number: ")
b1 = "devendra"

if a1 == b1:
    print("Name is correct")
else:
    print("Fill Again")

p1 = input("Enter Password: ")
if p1 == "1234":    
    print("Password is correct")
else:
    print("Password is incorrect")

username=input("Enter The user Name:")
if username=="admin":
    i=4
    while true:
        password=input("Enter You Password")
        if password=="admin":
            print("Login Succesfull")
            break
        else:
            i-=1
            if i>0
               if i==1:
                 print("Login After 24 hours")
                break
                else:
                    print(f"Password is wrong {i-1}")
                    continew
            else:
                break

""""
→ Functions & scope
→ Data Structures — List, Tuple, Set, Dictionary
→ Exception handling & error management
→ File handling + real-world file project
→ Object Oriented Programming (OOP) — classes, objects, inheritance
"""

# fucntion in python
def hello(name,age): 
    print(f"name-{name} and age is {age}")
hello(age=11, name="codebull")


def demoSum(a,b):
    print(f"Sum is {a+b}")
demoSum(12,5678)    

# Q pallindromeic string
def isPallindrome(str):
    reversedStr=""  
    for i in range(len(str)-1,-1,-1):
        revStr = reversedStr + str[i]
    if reversedStr==str: print(f"pallindrome")
    else: print(f"np")    


""" CH 5: DS(python) """
# MDOH-mutability, duplicates,ordered, heterogenous

"""5.1 List""" 
list=[1,2,3,4,5,6,7,8] #MDOH  
for i in range(len(list)): print(i) #0123 <--Way1: accessign index 
for i in list: print(i) # 1234<--Way2: accessign values directly

# help(list)
# print(dir(list))

# list.append() # try all methods 
# print(list[9]) #IndexError: list index out of range
 
list[5]=1
print(list)

# for i in list: 
#     if i%2==0: print(i)
#     if i>=0: print(i) 

# Q: mean list[elements] 
list=[1,2,3,4,5,6,7,8]
currSum=0
for i in list: 
    currSum+=i
print(currSum/len(list))    

largest=list[0]
index=0
# Q: greatest element in llis 
for i in range(len(list)): # accessign via range as need to return index too 
    # print(list[i])
    if list[i] > largest:
        largest=list[i]
        index=i
print(f"largest among list is: {largest} at index: {index}") #largest among list is: 8 at index: 7          

# # Q: 2nd latgest 
# list=[8,5,3,1,7,7,7,4]. # redo for this. list
list=[12,16,13,19,17]
largest=list[0]
scnLargest=list[0]
for i in list:
    if i>largest:
        scnLargest=largest
        largest=i
    elif i > scnLargest:
            scnLargest=i    # if i itself picked is scnLargest
print(f"{largest} {scnLargest}")        


list=[1,2,3,4,5,6,7]
# list=[12,16,13,19,17]
for i in range(len(list)-1): # if run till len(list) than IndexError: list index out of range
    if list[i]<list[i+1]:
            continue
    else: 
         print(f"Not sorted")
         break
else: print(f"Sorted list")    



""""5.2 TUPLES"""

##MDOH 
tuple=(1,2,2,3,4,5,6,7,8,9) #DOH-> !M, Non-mutable(cant be changed TypeError: 'tuple' object is not callable
tuple.index(2)
print(tuple.count(2))
# print(tuple(0)) # no allowed --> immuttable ( tuple similiar to strings)
a,b,c,d=(1,2,3,5)
print(f"Value of a: {a}")

print(type(a)) # <class 'int'>
a=(1,)
print(type(a)) # <class 'tuple'>

## shallow vs deep copy 
l1 = [1,2,3,4]

# deep copy 
l2=l1  
l2[0]=100
print(f"Deep copy showcased : {l1}") #[100, 2, 3, 4] <-- 100 appended in l1

#shallow copy

l3 = [1,2,3,4]
l4=l3.copy()  
l4[0]=100
print(f"Shallow copy showcased : {l3}") #[1, 2, 3, 4]



""""5.2 SET
# M(yes) 
# D(no) 
# O(no) -> cant access indexes  
# H(semi) -> string, num,tuples (allowed) but list, dictonaries(not everything)
""" 

set={1,1,1,2,3,4,5,5,6,"hello"}
print(set) #{1, 2, 3, 4, 5, 6}

# hashing in set 
a= hash("codebull") 
print(a)
a= hash((1,2,3,4,5,6))
print(a)


# accessing set 
# way1: via indexes NOT ALLOWED 
# way2: directly accessing values 

for i in set:
     print(i) #123456


# we cant access indexes in set but set is mutable via methods



set={1,1,1,2,3,4,5,5,6,"hello"}
print(set.add(3)) 
print(set.pop())
print(set.clear())

set1={1,2,3,4,5}
set2={4,5,6,7,8}
print(set1.union(set2)) #{1, 2, 3, 4, 5, 6, 7, 8}
print(set1.intersection(set2)) #{4, 5}

print(set1.difference(set2)) #{1, 2, 3}
print(set1-set2)#{1, 2, 3}

print(set2.difference(set1))#{8, 6, 7}
print(set2-set1)#{8, 6, 7}

print(set1 ^ set2) # {1, 2, 3, 6, 7, 8} <-- symmetric diff(excluding common part of vein

"""5.3 DICTIONARY (hashmap of python)
M(semi) -yes || key cant be chaged, value can be changed 
D-- yes 
O- yes || follws insertion order 
H-yes 100%
"""
dict={}
print(type(dict))#<class 'dict'>
dict={1:"code",2:"bull"}
print(type(dict)) # <class 'dict'>
print(dict) # {1: 'code', 2: 'bull'}

# accessign 
# print(dict[0]) # KeyError: 0 <--not allowed 
print(dict[1]) #code

## CRUD(dict)
dict[1]="red"
print(dict) # {1: 'red', 2: 'bull'}

dict.update({1:"iron"})
print(dict) #{1: 'iron', 2: 'bull'}

del dict[2]
print(dict) #{1: 'iron'}

# traversing 
dict={1:"code",2:"bull",3:"iron",4:"veins"}
for i in dict:
     print(i)
     print(dict[i])

for i in dict.values(): print(i)
for i in dict.keys(): print(i) # by default also aceessing keys in for i in dict:

"""dictinary methods"""
dict.clear()



# shallow and deep copy in dictinary(hashmap ofpython)
dict={1:"code",2:"bull",3:"iron",4:"veins"}
d2=dict.copy() # shallow 
d2=dict # deep 

# methods of dict
    # help(dict)
    # help(__dict__)

# dict.pop()
# dict.popitem()

#Q: merge 2 python dicts
d1={3:"iron",4:"bull"}
d2={1:"code",2:"bull"}
# d1.union(d2) 
for i in d2:
     d1[i]=d2[i]
print(d1) # {3: 'iron', 4: 'bull', 1: 'code', 2: 'bull'}

#Q: sum
#Q: freq of each element in list
list = [1,1,1,1,2,2,3,3,4,4,5,6,7,8,9,9,9,9,9,9,9]
dict = {} #creatig empty dictinary to calculate frequency
for i in list: 
     if i in dict.keys():
          dict[i]+=1
     else: 
          dict[i]=1     
print(dict) #{1: 4, 2: 2, 3: 2, 4: 2, 5: 1, 6: 1, 7: 1, 8: 1, 9: 7}


"""CH 6: HANDLING(EXCEPTION+FILE) """

"""6.1 ErrorHandling"""

num = int(input(f"Enter numern on console: ")) #ZeroDivisionError: division by zero
# print(10/num) 
"""
Enter numern on console: 1
10.0
"""

# handling TEEFR <-- try except else finally rasie 
# try except 
try: 
     print(10/num)
     print(f"Division by {num} mathematically allowed") 
except Exception as err: print("ZeroDivError")     

else: "No excpetion arises in code" # else (only 1 out of except/else will execute

finally: print(f"block ocde of finnaly always execute") #finally 

"""
Enter numern on console: 1
10.0
Division by 1 mathematically allowed
block ocde of finnaly always execute
"""
##. redo 
try:  
    voterAge= int(input(f"Age of citizen:"))
    if voterAge <18 or voterAge>100:
        raise ValueError(f"raise manually throws an exception")
except Exception as err: print(f"Error occured {err}")

"""6.2 FILE Handling"""


r = open('codebull.txt','a') #codebull.txt file is created
r.write("demo tetx printed to check whether code bull linen services sooner available")
r.close()

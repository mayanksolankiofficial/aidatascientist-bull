"""
→ Python installation & environment setup
→ Variables, data types & type conversion
→ Strings, operators & input/output
→ If-Else conditions & decision making
→ Loops — For, While + pattern questions
"""

#name = print("hola")

# use dock strign for miulti line comments 
# """bjkrwwbrwkgbrwvnwr""" #not a comment, used while saving paragraph 
#variables naming 
userName = "codebull in camel case" 
UserName="codebull in pascal case"
user_name="codebull in snake case"

a=1
b=-1
c=1.1 #float 
d=34j #complex only can use j rest error will be thrown 
print(type(a))
print(type(b))
print(type(c))
print(type(c))

#string- used to store anything in python
str1='bejdr'
str2="vjrenl "
print(str1 + str2)

#boolean
varName1= True
varName2=False
print(type(varName1)) 

#stringTypeConversion
print(ord("A"))

str3="code bull" #stringIndexing- positivr and negative 
print(str3[1])
print(str3[-1]) 

#string slicing
str4="code bull"
print(str4[0:3:1]) #(start,stop,steps/jump) #cod
print(str4[0:4:1]) #code 
print(str4[::]) # code bull #complete string is printed 

#TypeConversion
# int() float() char() boolean()

a=29
a=str(a)
print(a) #29

a="12" # string to int 
a=int(a)
print(type(a)) #<class 'int'> 

# boolean
a=12
b=0
print(bool(a)) #True 
print(bool(b)) #False
#values-0,0.0,"",(),[],{} rest all positive values  

#implicit and explicit values 
a=10/3
print(a) #3.3333333333333335 ->implicit conversion by python



"""CHAPTER2: I/O"""

name="lamborghini"
str= "code bull lambo released veneno"
#formatted string 
print(f"comapny name is- {name}") #comapny name is- lambo

# # location= input("where is it located?")
# print(location)

# age="1943"
# print(int(age))
# print(type(age))  #class 'str'>


"""CH3:Operators"""
# python follws bodmas
a=100
b=50 
# 3.1 arithmetic operator

print(a+b) #150
print(a-b) #50
print(a*b) #5000
print(a**b) #10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
#as it is interpreted language, henceforth lon result easy showcased  
print(a/b) #2.0
print(a//b) #2 <--Imp
print(a%b) #0-->Imp mod in python remainder

#3.2 Assinment operatos
c = 29
c+=20
c+=40
#3.2.2 Compoun assignment operatoes 
print(c) #89 <-- 29+20+40

#3.3 comparision operators
a=1
b=1
print(a==b) #True
print(a!=b) #False
# in python, we can compare int with float

#asci is subset of uniicode   
print(ord("A"))
print("A">"Z")  #False

# 3.4 logical operator
print(1>2, 2>0)
print(1>2 and 2>0)
print(1>2 or 2>0 or 1!=2)
print(not 100==10)

num = int(input("DOB:")) #explicit int typecasting here done 
if num > 15 and num <25:
    print(f"Ak")
elif num <28:
    print(f"Sak")    
else:
    print(f"May")    # better practice to use formatted string for readability 


num = int(input("emter no to be checked"))
if num%2==0: print(f"{num} is even")
else: print(f"{num} is odd")

"""CH4: LOOPS"""

#4.1 for loop 
# range(start,stopexclusive,steps/jump) # similar to 
# for i in range(1,20,2): print(i) #13579...19 
# for i in range(20): print(i) # 012345...19
# for i in range(-3,-16,-1): print(i) #-3-4-5...-15

# n= int(input(f"table of which no"))
# for i in range(n,n*10+1,n): print(i)

# for loop on strings
# way1: accessignn index 
str= "codebull"
for i in range(len(str)): print(str[i]) 
"""
c
o
d
e
b
u
l
l
"""
#way2: directy accessign valus of index tat is string itself
str= "codebull"
for i in str: print(i)
"""
c
o
d
e
b
u
l
l"""


for i in range(10):
    if i==7: break #0123456
    else: print(i)

for i in range(10):
    if i==7: continue #012345689
    else: print(i)


for i in range(10):
    if i==7: break 
    else: print(i)
else: print(f"else block scope in")    

num = int(input(f"enter no")) 

# for i in range(num): print("ola")
# for i in range(1,num+1,1): print(i) # 1....N
# for i in range(num,0,-1): print(i) # N....1
# for i in range(num,(num*10)+1,num) #indiret way via indexes

#way 2 
for i in range(1,11): print(f"{num}*{i}={num*10}")
"""
enter no8
8*1=80
8*2=80
8*3=80
8*4=80
8*5=80
8*6=80
8*7=80
8*8=80
8*9=80
8*10=80
"""

# currSum=0
# for i in range(1,num+1,1): 
#     currSum+=i
#     print(f"Sum-{currSum}")
"""
Sum-1
Sum-3
Sum-6
Sum-10"""

# compurting factorial
fact=1
for i in range(1,num+1,1): 
    fact=fact*i
    print(f"Factorial of no entered-{fact}")
"""
Factorial of no entered-1
Factorial of no entered-2
Factorial of no entered-6
Factorial of no entered-24
Factorial of no entered-120
"""

# print even odd


# print all factors 
num = int(input(f"Enter number whose facotrs are to be computed-"))
for i in range(1,num+1): 
    if num%i==0: print(i)


# checking perfect no o not.
sum=0
num = int(input(f"Enter number to check for perfect number-"))
for i in range(1,num): 
    if num%i==0:
        sum+=i
if sum==num: print("perfect")
else: print(f"Not perfect")        

# Check for prime no factors 
counter=0
num = int(input(f"Enter number to check for no of prrime facotrs-"))
for i in range(1,num+1): 
    if num%i==0: counter+=1
print(f"Factors of above entered number- {counter}")
"""Output: 
Factors of above entered number- 4
mayanksolanki@msMac python-2026 % """



#reverse  a string
str=input(f"Enter string to be reversed")
newStr=" "
for i in range(len(str)-1,-1,-1):
    # print(str[i])
    newStr+=str[i]

#pallindromer str check 
newStr=" "
str=input(f"Enter string to be reversed")
for i in range(len(str)-1,-1,-1):
    newStr+=str[i]
if newStr==str: print(f"Pallindrome") 
else: print(f"Not a pallindrome")


# python string methods used 
char=0
digit=0
splChar=0 
str="code_bull123!@#"
for i in str:
    if i.isdigit(): digit+=1 
    elif i.isalpha(): char+=1
    else: splChar+=1


#4.2 while loop

# temp=0
# while temp>-1: print(temp)

#seperation of digiits 
# num = int(input(f"Enter number whose digit is to be seperated"))
# while num>0:
#     print(num%10) 
#     num = num//10
    
# # rev no 
# rev=0
# while num>0:
#     rev=rev+10+num%10
#     num=num//10

# Q: pallindrome num=12321
num = input(f"Enter number to check for pallindrome")
temp=0
rev=0
while num>0:
    rev=rev+10+num%10
    num=num//10
if temp==rev: print("pallindorme")
else: print("!pallindorme")    

# Q: randoem no generation
import random
num=random.randint(1,5)
print(num)



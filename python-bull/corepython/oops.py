class Factory:
    a=101
    def show(self):
        print(f"object deatls are {self.material},{self.zips},{self.pockets}")
    # print(f"Outtside function")   

print(Factory().a) #101 <--accessing attriute  
# Factory.demo() #ola ola ola <-- accessign method

object = Factory() # calling object and storing in variabnle known as onject 
# print(object.a) #101 <-- accessed attrbute via obect 
# print(Factory().demo()) # 


class Car:
    # parametrized cosntrutor in python
    def __init__(self,material,zips,pockets): #__dundermethod__
        print(self) # <__main__.Car object at 0x102e80590>  <__main__.Car object at 0x102e60690> 2 locations 
        self.material=material
        self.zips=zips
        self.pockets=pockets

nike=Car("leather",3,2)
lv=Car("alcantara",4,1)

print(nike.pockets) #2
print(lv.pockets)#1

class Animal:
    nam="orangutan"
    def __init__(self,age):
        self.age=age

    # object/instance  method    
    def show(self):
        print(f"Animal {self.nam} is {self.age} years old.")

        # class method 
        @classmethod
        def show(cls): #cls targets class , self target object location
            print(f"")

        #static method     
        @staticmethod
        def static():
            print(f"Static method is called")

obj=Animal(12)
obj.show()
# obj.static()


"""CH2: E, P,A,I"""
# INHERITENCE
# class Parent: # parent class 
#     str ="string inside parent"

#     def __init__(self,name):
#         self.name=name

#     def print(self):
#         print(f"Metohd of parent class")

# class Child(Parent): # child class
#     def __init__(self, name, age):
#         super().__init__(name) #initialize name getting from parent class via super
#         self.age=age # seperatley initializing  

#         def print(self):
#             print(f"Metohd of child class")

# obj=Parent() # parent class instance/object 
# print(obj.str) #string inside parent
# obj2=Child() # child class instance 
# print(obj.str) # string inside parent <-- this is how inheritecne works


# class Animal:
#     name1="kong"
#     def __init__(self,name): pass
# class Human:
#     name2="jonwick"
#     def __init__(self,name,age): pass
# # class Robot(Animal,Human): # constructor of 1st class is targetted- MRO method resolution order
# class Robot(Human,Animal): # constructor of 1st class is targetted- MRO method resolution order    
#     name3="elonmusk"

# obj=Robot() 
# print(obj.name1)
# print(obj.name2)
# print(obj.name3)   

# 3typeInh- multilevel inheritence
class FactoryDelhi:
    def __init__(self,material,zip):
        self.material=material
        self.zip=zip
class FactoryKolkata(FactoryDelhi):
    def __init__(self,material,zip,color):
        super().self.__init__(material,zip)
        self.color=color
class FactPune(FactoryKolkata):
    def __init__(self,material,zip,color,pockets):
        super().self.__init__(material,color)
        self.pockets=pockets
    
# typee4- hierrarchal inh- one parent, multiple child 



""""2.2 POLYMORPHISM"""
def show(): print(f"elon")
def show(): print(f"samalt")

# In Py(interpretted lang)- 2 types of polymorpho ## method overloading not allowed


class Parent:
    def show(self):print(f"parent")
    # def show(self,name):print(f"parent") #Method overlaoding NOT ALLOWED(py)
    # self.name=name
class Child(Parent):
        def show(self): print(f"child")

obj = Child()
obj.show() #child <--means child class method is called by overriding parent


"""duck typing"""
class A: 
    def show(self): print(f"A")
class B: 
    def show(self): print(f"B")

obj=A() 
obj2-B()
obj.show()
obj2.show()






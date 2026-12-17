# Multi level Inheritance
# First Parent class inherits from GrandParent class
# Then Child inherits from Grandparent class
# So, Child can access the properties of GrandParent class also

# class A:
#     name = "A"
#     def show(self):
#         print("I am showing from A")
# class B(A):
#     # name = "B"
#     # def show(self):
#     #     print("I am showing from B")
#     pass
# class C(A):
#     # name = "C"
#     # def show(self):
#     #     print("I am showing from C")
#     pass
# class D(B,C):
#     # name = "D"
#     # def show(self):
#     #     print("I am showing from D")
#         pass
# print(D.mro())
# obj = D()
# print(obj.name)
# obj.show()



# Super()
# Super() is used to call the parents function from within the child class 
# Once the method of parent class executes completely, it fallbacks to the child class 

# class A:
#     def show(self):
#         print("A")
        
# class B(A):
#     def show(self):
#         super().show()
#         print("B")
        
# class C(A):
#     def show(self):
#         super().show()
#         print("C")
        
# class D(B,C):
#     def show(self):
#         super().show()
#         print("D")
        
# print(D.mro())
# obj =D()
# obj.show()


# Encapsulation
# The main idea of encapsulation is data hiding 
# So, the hidden data cannot be accessed from the outside the class 
# To hide the data, we use __ as prefix of data 
# The hidden data can be accessed with the non hidden data accessing from inside the class

class Account:
    username = "Prajita"
    __password = "Prajita123"

    def  __reset_password(self, old_password, new_password):
        if old_password == self.__password:
            print(f"Old Password: {self.__password}")
            self.__password = new_password
            print("New password: {self.__password}")
        else:
            print("Old Password donot match")
    def abc(self, old_password, new_password):
        self.__reset_password(old_password, new_password)      

a = Account()
# print(a.username)
# print(a.__password)
a.abc("Prajita123","sdfghj")

# How to hide any type of data?
# By using __ as prefix
# class Factory:
#     __a = "pune"    #Encapsulation
    
#     def show(self):
#         print(Factory.__a)
        
        
# obj = Factory()

# obj.show()



class Demo:
    def __init__(self):
        self.name = "Public Member"     # Public
        self._age = 21                  # Protected
        self._salary = 50000            # Private
        
    def show(self):
        print("Inside the class: ")
        print("Public: ", self.name)
        print("Protected: ", self.name)
        print("Private: ", self._salary)
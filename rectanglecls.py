class Rectangle:
    def __init__(self,length,width):
        self.__length=length
        self.__width=width
    def area(self):
        return self.__length * self.__width
    def __lt__(self,other):
        return self.area() < other.area()
s1=Rectangle(6,4)
s2=Rectangle(8,2)
if  s1 < s2:
    print("s1 is smaller")
else:
    print("s2 is smaller")

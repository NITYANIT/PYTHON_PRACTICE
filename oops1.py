class Circle:
  def __init__(self,r):
    self.r=r
    
  def Area(self):
    return float((22/7)*self.r*self.r)

  def Perimeter(self):
    return float(2*(22/7)*self.r)

obj1=Circle(21)
print(obj1.Area())
print(obj1.Perimeter())

# obj1=Circle(16)
# print(self.r)
# print(obj1.Area)

    

 

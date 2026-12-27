class Circle:
  def __init__(self,r):
    self.r=r
    
  @property 
  def Area(self):
    return float(3.14*r*r)

  @property
  def Perimeter(self):
    return float(2*3.14*r)

obj1=Circle(12)
print(obj1.Area)
print(obj1.Perimeter)
obj1=Circle(16)
print(self.r)
print(obj1.Area)

    

 

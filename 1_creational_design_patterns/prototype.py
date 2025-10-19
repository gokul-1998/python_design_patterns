from abc import ABC,abstractmethod
import copy

class Shape(ABC):
    @abstractmethod
    def draw(self):
        pass


class Square(Shape):
    def __init__(self,size):
        self.size=size
    
    def draw(self):
        print(f"Square with size {self.size}")
    
    
class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    
    def draw(self):
        print(f"Circle with radius {self.radius}")
    
class AbstractArt:
    def __init__(self,bg_color,shapes):
        self.bg_color=bg_color
        self.shapes=shapes
        

    def draw(self):
        print(f"Drawing  on {self.bg_color}")
        [x.draw() for x in self.shapes]

    
if __name__=="__main__":
    shapes=[Circle(1),Square(2),Circle(3)]
    art1=AbstractArt("white",shapes)

    art2=copy.copy(art1)
    art1.draw()
    art2.draw()


    # copy.copy - will copy the object, but not the nested objects, i.e copy by refernces
    # copy.deepcopy will copy the object and the nested objects, i.e copy by value

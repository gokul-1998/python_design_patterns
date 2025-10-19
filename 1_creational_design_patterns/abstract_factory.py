from abc import ABC,abstractmethod

# restaurant factory

class FoodType:
    French=1
    American=2


# abstarct factory
class Restaurant(ABC):
    @abstractmethod
    def make_food(self):
        pass

    @abstractmethod
    def make_drink(self):
        pass


class FrenchRestaurant(Restaurant):
    def make_food(self):
        print("Cordon bleu")

    def make_drink(self):
        print("Vin rouge")
    

class AmericanRestaurant(Restaurant):
    def make_food(self):
        print("Hamburger")
    
    def make_drink(self):
        print("Cola")
    
class RestaurantFactory:
    @staticmethod
    def suggest_restaurant(r_type:FoodType):
        if r_type==FoodType.French:
            return FrenchRestaurant()
        elif r_type==FoodType.American:
            return AmericanRestaurant()

def dine_at(restaurant:Restaurant):
    print("For dinner we are having")
    restaurant.make_food()
    restaurant.make_drink()
    

if __name__=="__main__":
    suggestion1=RestaurantFactory().suggest_restaurant(FoodType.French)
    suggestion2=RestaurantFactory().suggest_restaurant(FoodType.American)
    dine_at(suggestion1)
    dine_at(suggestion2)
    
    
from abc import ABC, abstractmethod
from locale import currency

class Country:
    pass

# currency factory

class USA(Country):
    pass


class Spain(Country):
    pass


class Japan(Country):
    pass


class CurrencyFactory(ABC):
    @abstractmethod
    def currency_factory(self,country)-> str:
        pass
        

class FiatCurrencyFactory(CurrencyFactory):
    def currency_factory(self,country)-> str:
        if country == USA:
            return "USD"
        elif country == Spain:
            return "EUR"
        elif country == Japan:
            return "JPY"

class VirtualCurrencyFactory(CurrencyFactory):
    def currency_factory(self,country)-> str:
        if country == USA:
            return "Bitcoin"
        elif country == Spain:
            return "Ethereum"
        elif country == Japan:
            return "Dogecoin"

def main():
    f1=FiatCurrencyFactory()
    f2=VirtualCurrencyFactory()
    print(f1.currency_factory(USA))
    print(f1.currency_factory(Spain))
    print(f1.currency_factory(Japan))

    print(f2.currency_factory(USA))
    print(f2.currency_factory(Spain))
    print(f2.currency_factory(Japan))
    


if __name__ == "__main__":
    main()
# we can see the use is that, where we use in out code is separated from the creation of the object,
# we dont know how to instatiate the currency , but the factory itself does it.

# really useful in our projects.

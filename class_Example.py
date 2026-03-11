class car:
    def __init__(self,name:str,price:float) -> None:
        self.name = name
        self.price = price

Volkswagen: car=car("VK",12000)
print(Volkswagen.name, Volkswagen.price)


Mercedes:car=car("MR",14000)
print(Mercedes.name,Mercedes.price)




class Mobile:
    shop_name = "jahania mobile"
    __total_mobiles_created = 0  
    def __init__(self, brand: str, model: str, ram: int, storage: int, price: float):
        self.__brand = brand
        self.__model = model
        self.__ram = ram        # stored in GB
        self.__storage = storage  # stored in GB
        self.__price = price
        Mobile.__total_mobiles_created += 1
    @property
    def brand(self) -> str:
        return self.__brand
    @property
    def model(self) -> str:
        return self.__model
    @property
    def ram(self) -> int:
        return self.__ram
    @property
    def storage(self) -> int:
        return self.__storage
    @storage.setter
    def storage(self, value: int):
        if value > self.__storage:
            self.__storage = value
        else:
            raise ValueError(f"New storage ({value}GB) must be greater than current storage ({self.__storage}GB).")
    @property
    def price(self) -> float:
        return self.__price
    @price.setter
    def price(self, value: float):
        if value > 0:
            self.__price = value
        else:
            raise ValueError("Price must be greater than zero.")
    @classmethod
    def get_total_mobiles_created(cls) -> int:
        return cls.__total_mobiles_created
    def display_details(self):
        print(f"Shop: {Mobile.shop_name}")
        print(f"Device: {self.brand} {self.model}")
        print(f"Specs: {self.ram}GB RAM | {self.storage}GB Storage")
        print(f"Price: ${self.price:,.2f}")
phone1 = Mobile("readmi", "c71", ram=6, storage=128, price=300000.00)
phone2 = Mobile("oppo", "A05", ram=8, storage=256, price=420000.00)
phone3 = Mobile("Google", "Pixel 8", ram=8, storage=128, price=699.00)
print(f"Total Mobiles Created: {Mobile.get_total_mobiles_created()}")
print(f"Phone 1 initial storage: {phone1.storage}GB") 
print(f"Phone 1 initial price: Rs{phone1.price}")  
phone1.price = 45666.00     
phone1.storage = 256       

print("\n Updated Phone 1 Details")
phone1.display_details()
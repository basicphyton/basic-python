class Order:
    company_name = "Global Market Inc."
    total_orders = 0  
    def __init__(self, order_id: int, customer_name: str, product_name: str, quantity: int, price: float):
        self.__order_id = order_id
        self.__customer_name = customer_name
        self.__product_name = product_name
        self.__quantity = quantity
        self.__price = price
        Order.total_orders += 1
    @property
    def order_id(self) -> int:
        return self.__order_id
    @order_id.setter
    def order_id(self, value: int):
        if value > 0:
            self.__order_id = value
        else:
            raise ValueError("Order ID must be a positive integer.")
    @property
    def customer_name(self) -> str:
        return self.__customer_name
    @customer_name.setter
    def customer_name(self, value: str):
        if value.strip():
            self.__customer_name = value
        else:
            raise ValueError("Customer name cannot be empty.")
    @property
    def product_name(self) -> str:
        return self.__product_name
    @product_name.setter
    def product_name(self, value: str):
        if value.strip():
            self.__product_name = value
        else:
            raise ValueError("Product name cannot be empty.")
    @property
    def quantity(self) -> int:
        return self.__quantity
    @quantity.setter
    def quantity(self, value: int):
        if value > 0:
            self.__quantity = value
        else:
            raise ValueError("Quantity must be greater than zero.")
    @property
    def price(self) -> float:
        return self.__price
    @price.setter
    def price(self, value: float):
        if value >= 0:
            self.__price = value
        else:
            raise ValueError("Price cannot be negative.")
    def calculate_total_bill(self) -> float:
        """Calculates the total cost by multiplying unit price by quantity."""
        return self.quantity * self.price
    def display_order_details(self):
        print(f" Company:       {Order.company_name}")
        print(f" Order ID:      #{self.order_id}")
        print(f" Customer:      {self.customer_name}")
        print(f" Product:       {self.product_name}")
        print(f" Quantity:      {self.quantity}")
        print(f" Unit Price:    Rs{self.price:,.2f}")
        print(f" Total Bill:    Rs{self.calculate_total_bill():,.2f}")
    # 1. Create order instances
order1 = Order(1001, "eman", "laptop", 2, 799494.99)
order2 = Order(1002, "awais", "watches", 1, 1200.00)
print(f"Company: {Order.company_name}")
print(f"Total Orders Created So Far: {Order.total_orders}")  # Output: 2
bill = order1.calculate_total_bill()
print(f"Order 1 Total Bill: Rs{bill:.2f}")  
order1.display_order_details()
order1.quantity = 3  
order1.display_order_details()  
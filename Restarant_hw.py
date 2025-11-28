# The system needs to have: Menu, MenuItem, Customer, Restaurant, Waiter, Order, Receipt.
# It should be possible to create an order, get it from the waiter, pay for it, and get the receipt.
# 15 minutes for implementation.
import abc


class MenuItem:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def __str__(self):
        return f'{self.name}---{self.price}'


class Menu:
    def __init__(self, items: list[MenuItem] | None = None):
        self._items = items or []

    def add_item(self, item: MenuItem):
        self._items.append(item)

    def remove_item(self, item: MenuItem):
        self._items.remove(item)

    def show_menu(self):
        return self._items

    def __str__(self):
        return self._items


class Receipt:
    def __init__(self, items: list[MenuItem], total: float):
        self.items = items
        self.total = total

    def __str__(self):
        print('---------------')
        print('Receipt:')
        text = f"Total: {self.total}\n"
        for item in self.items:
            text += f"{item.name} -- {item.price:.2f}\n"

        return text


class Order:
    def __init__(self):
        self._items = []

    def add_item(self, item: MenuItem):
        self._items.append(item)

    def get_total(self) -> float:
        total_price = 0
        for item in self._items:
            total_price += item.price

        return total_price

    def get_receipt(self) -> Receipt:
        return Receipt(
            items=self._items,
            total=self.get_total(),
        )

    @property
    def items(self) -> list[MenuItem]:
        return self._items


class PriceCalculator(abc.ABC):
    @abc.abstractmethod
    def calculate_price(self, order: Order) -> tuple[float, float]: ...


class BirthdayPriceCalculator(PriceCalculator):
    def calculate_price(self, order: Order) -> tuple[float, float]:
        original_total = order.get_total()
        return original_total, original_total * 0.9


class LunchtimePriceCalculator(PriceCalculator):
    def calculate_price(self, order: Order) -> tuple[float, float]:
        original_total = order.get_total()
        bonus_price = 0
        for item in order.items:
            if item.name.startswith("a"):
                bonus_price += item.price * 0.95
            else:
                bonus_price += item.price
        return original_total, bonus_price


class StandardPriceCalculator(PriceCalculator):
    def calculate_price(self, order: Order) -> tuple[float, float]:
        original_total = order.get_total()
        return original_total, original_total


class Customer:
    current_id = 0

    def __init__(self, name: str, money: float):
        Customer.current_id += 1
        self.id = Customer.current_id
        self.name = name
        self.money = money

    def call_waiter(self):
        print("**sound of the call button**")


    def pay_for_order(self, total_price):
        if self.money >= total_price:
            self.money -= total_price
            print('**payment was successful**')
        else:
            print('**Oh, the payment failed, not enough funds**')
            print(f'balance:{self.money}')
            print(f'price:  {total_price}')

    def __str__(self):
        return f"User: name={self.name}, money={self.money}"


class Terminal:
    def process_transaction(self, customer: Customer, order: Order, price_calculator: PriceCalculator):
        original_price, total_price = price_calculator.calculate_price(order)
        customer.pay_for_order(total_price=total_price)
        receipt = order.get_receipt()

        return receipt


class Restaurant:
    def __init__(self, name: str):
        self.name = name
    def __str__(self):
        return self.name

class Waiter:
    def __init__(self, name: str, restaurant: Restaurant):
        self.name = name
        self.restaurant = restaurant
        self.orders: dict[int, Order] = {}

    def greet(self):
        print(f'Wellcame to our restaurant "{self.restaurant}"!')

    def say(self):
        print("May I offer you this table?")
        print("Here is our menu, you can read it.")
        print("Press the call button when you are ready to place an order.")

    def create_an_order(self, customer: Customer, menu: Menu, index: int):
        order = Order()
        order.add_item(menu.show_menu()[index])

        self.orders[customer.id] = order
        print('**order was created**')

    def get_order(self):
        print("Here's your order! Enjoy your meal!")

    def bye(self):
        print("Goodbye, come visit us again!")

# Menu

menu = Menu()
menu.add_item(MenuItem('spagetti', 10.8))
menu.add_item(MenuItem('pizza', 11.0))
menu.add_item(MenuItem('soup', 7.9))
menu.add_item(MenuItem('coffee', 3.0))
menu.add_item(MenuItem('juice', 4.5))
menu.add_item(MenuItem('salad', 6.3))
# print(menu.show_menu())

# Restaurant
restaurant = Restaurant('Dilisious')

# Custimer
enough = 100.0
not_enough = 20.0
customer = Customer('Jake', enough)

# Waiter
waiter = Waiter('Sally', restaurant)
waiter.greet()
waiter.say()

customer.call_waiter()

# Order
order = Order()
order.add_item(MenuItem('pizza', 11.0))
order.add_item(MenuItem('salad', 6.3))
order.add_item(MenuItem('juice', 4.5))


waiter.create_an_order(customer, menu, 1)
waiter.create_an_order(customer, menu, 2)
waiter.get_order()
# Bonus
standart = StandardPriceCalculator().calculate_price(order)


# Terminal
terml = Terminal().process_transaction(customer, order, StandardPriceCalculator())
print(terml)
print('---------------')

waiter.bye()



















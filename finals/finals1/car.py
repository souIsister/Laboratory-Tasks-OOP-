class Car:
    def __init__(self, color: str, price: float, size: str):
        self.__color = color
        self.__price = price
        self.__size = size.upper()

    #getter
    def get_color(self):
        return self.__color

    def get_price(self):
        return self.__price

    def get_size(self):
        return self.__size

    #setter
    def set_color(self, color):
        self.__color = color

    def set_price(self, price):
        self.__price = price

    def set_size(self, size):
        self.__size = size.upper()

    def __str__(self):
        if self.__size == 'S':
            size_desc = "small"
        elif self.__size == 'M':
            size_desc = "medium"
        elif self.__size == 'L':
            size_desc = "large"
        else:
            size_desc = "unknown size"

        return f"Car ({self.__color}) - P{self.__price:.2f} - {size_desc}"

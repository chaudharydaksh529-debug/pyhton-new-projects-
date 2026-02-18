class IntegerToRoman:
    """
    A class to convert an integer to a Roman numeral.
    Implements OOP principles: encapsulation, validation, and reusability.
    """

    # Class-level constant mapping of Roman numerals
    __roman_map = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
    ]

    def __init__(self, number):
        """
        Constructor to initialize the integer value.
        :param number: Integer to be converted (1 to 3999)
        """
        self.set_number(number)

    def set_number(self, number):
        """
        Setter method with validation.
        """
        if not isinstance(number, int):
            raise TypeError("Number must be an integer.")
        if number <= 0 or number > 3999:
            raise ValueError("Number must be between 1 and 3999.")
        self.__number = number

    def get_number(self):
        """
        Getter method for the integer value.
        """
        return self.__number

    def convert(self):
        """
        Convert the integer to a Roman numeral.
        """
        num = self.__number
        roman_numeral = ""

        for value, symbol in self.__roman_map:
            while num >= value:
                roman_numeral += symbol
                num -= value

        return roman_numeral


# Example usage
if __name__ == "__main__":
    try:
        num = int(input("Enter an integer (1-3999): "))
        converter = IntegerToRoman(num)
        print(f"Roman numeral: {converter.convert()}")
    except (ValueError, TypeError) as e:
        print(f"Error: {e}")

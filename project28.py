class StringReverser:
    """A class to reverse strings character-by-character."""

    def __init__(self, text):
        # Validate that the input is a string
        if not isinstance(text, str):
            raise TypeError("Input must be a string.")
        self.text = text

    def reverse(self):
        """Reverse the string one character at a time."""
        reversed_str = ""
        for char in self.text:
            reversed_str = char + reversed_str  # Prepend each character
        return reversed_str


# Example usage
if __name__ == "__main__":
    try:
        user_input = input("Enter a string to reverse: ")
        reverser = StringReverser(user_input)
        result = reverser.reverse()
        print("Reversed string:", result)
    except Exception as e:
        print("Error:", e)

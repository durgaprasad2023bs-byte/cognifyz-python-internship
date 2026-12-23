# Level 1 - Task 1: String Reversal
def reverse_string(text):
    result = ""
    for letter in text:
        result = letter + result
    return result
word = input("Enter a String:")
print("Reversed:",reverse_string(word))

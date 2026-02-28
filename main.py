# TODO-1: Import and print the logo from art.py when the program starts.
from base64 import encode
from art import logo
print (logo)
direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

# TODO-2: What happens if the user enters a number/symbol/space?


import art

def caesar(inputted_text, shift_amount, decode_or_encode):
    if decode_or_encode == "decode":
        shift_amount *= -1
    outputted_text = ""
    for letter in inputted_text:
        if letter in alphabet:
            shifted_position = alphabet.index(letter) + shift_amount
            shifted_position %= len(alphabet)
            outputted_text += alphabet[shifted_position]
        else:
            outputted_text+= letter
    print(f"Here is the {decode_or_encode}d result: {outputted_text}!\n")
#    answer = input(f"Do you wish to try again? ")
caesar(inputted_text=text, shift_amount=shift, decode_or_encode=direction)
answer = input(f"Do you wish to try again? ")

retry = True
while retry:

    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    caesar(inputted_text=text, shift_amount=shift, decode_or_encode=direction)
    answer = input(f"Type 'yes' if you want to go again. Otherwise, type 'no'.\n").lower()

    if answer == "no":
        retry = False
        answer = ""
        print("Goodbye!")
        exit()



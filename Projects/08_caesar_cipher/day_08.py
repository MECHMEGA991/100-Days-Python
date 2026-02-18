from win32pdh import counter_status_error

from logo import *

print(logo)


def encrypt(text,shift):
    result=""

    for ch in text:
        if ('a'<=ch )and (ch<='z'):
            result+=chr((ord(ch) - ord('a') + shift)%26 +ord('a'))

        elif ('A'<=ch) and (ch<='Z'):
            result+= chr((ord(ch)- ord('A') + shift) %26 +ord('A'))

        else:
            result+=ch

    return result

def decrypt(text,shift):
    result=""
    for ch in text:
        if ('a'<=ch) and (ch<='z'):
            result+= chr((ord(ch) - ord('a') -shift) % 26 + ord('a'))
        elif ('A'<=ch) and (ch<='Z'):
            result+=chr((ord(ch) - ord('A') - shift ) %26 +ord('A'))
        else:
            result+=ch

    return result


ok=False

while not ok:
    tell = input("Type 'encode' to encrypt or 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    if tell == "encode":
        res=encrypt(text,shift)
        print(f"Here's the encoded result {res}")

    elif tell == "decode":
        res=decrypt(text,shift)
        print(f"Here's the decrypted result {res}")

    else:
        print("Invalid choice. Please type 'encode' or 'decode.'")
        continue

    check = input("Do you wish to continue?(yes/no)\n").lower()
    if check!='yes':
        ok=True

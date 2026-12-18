text = input("Mesaj girin: ")

shift = int(input("Şifre shift değerini girin (1..25): "))

while shift < 1 or shift > 25:
    print("Yanlış shift değeri!")
    shift = int(input("Tekrar girin (1..25): "))

cipher = ""

for char in text:
    if char.isalpha() and char.isascii():

        if char.isupper():
            first = ord('A')
        else:
            first = ord('a')

        code = ord(char) - first
        code = (code + shift) % 26

        cipher += chr(first + code)

    else:
        cipher += char

print(cipher)

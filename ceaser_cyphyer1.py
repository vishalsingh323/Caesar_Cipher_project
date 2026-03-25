import art
print(art.logo)
alphabet_list = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
direction = input("Type 'encode' to encrypt,Type 'decode' to decrypt \n ").lower()
text = input("type your message \n").lower()
shift = int(input("type your shift number \n"))


def caeser(original_text,shift_amount,encode_or_decode):
    cipther_text = ''
    if encode_or_decode == 'decode':
        shift_amount *= -1
    for letter in original_text:
        if letter not in alphabet_list:
            cipther_text += letter

        else:
            shifted_position = alphabet_list.index(letter) + shift_amount
            shifted_position = shifted_position % len(alphabet_list)
            cipther_text += alphabet_list[shifted_position]
    print(f'Here is the {encode_or_decode}d result : {cipther_text}')

caeser(original_text=text,shift_amount=shift,encode_or_decode=direction)

should_cointinue = True
while should_cointinue:
    direction = input("Type 'encode' to encrypt,Type 'decode' to decrypt \n ").lower()
    text = input("type your message \n").lower()
    shift = int(input("type your shift number \n"))
    caeser(original_text=text, shift_amount=shift, encode_or_decode=direction)

    restart = input("Type 'yes' if you want to go again.Otherwise,type 'no'.\n").lower()
    if restart == "no":
        should_cointinue = False
        print("Goodbye")
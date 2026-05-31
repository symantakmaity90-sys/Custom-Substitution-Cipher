
encryption_dict = {
    ' ': 'b', '!': 'Z', '"': 'F', '#': '#', '$': 'W', '%': '{', '&': 'u', "'": '*', 
    '(': 'c', ')': 'A', '*': 'O', '+': 'E', ',': 'a', '-': 'P', '.': 'Y', '/': '?', 
    '0': '|', '1': 'x', '2': '/', '3': '2', '4': 'k', '5': '~', '6': 'U', '7': ',', 
    '8': 'g', '9': 'Q', ':': '"', ';': '_', '<': '%', '=': 'H', '>': 's', '?': 'n', 
    '@': '0', 'A': 'L', 'B': 'C', 'C': '7', 'D': '!', 'E': '6', 'F': 'y', 'G': 'B', 
    'H': 'z', 'I': ']', 'J': ' ', 'K': 'w', 'L': 'i', 'M': 'R', 'N': '$', 'O': 'r', 
    'P': '.', 'Q': 'f', 'R': '9', 'S': '1', 'T': 'p', 'U': '5', 'V': 'K', 'W': 'G', 
    'X': 'T', 'Y': 'h', 'Z': "'", '[': '-', '\\': '3', ']': '=', '^': 'q', '_': '(', 
    '`': ':', 'a': 'V', 'b': 'S', 'c': '>', 'd': 'I', 'e': '\\', 'f': 'l', 'g': 'N', 
    'h': 'd', 'i': 'o', 'j': '+', 'k': '4', 'l': '}', 'm': '@', 'n': ')', 'o': 'X', 
    'p': 'J', 'q': 'v', 'r': '^', 's': 'D', 't': '<', 'u': 'm', 'v': ';', 'w': '`', 
    'x': 't', 'y': '&', 'z': '[', '{': 'M', '|': 'e', '}': '8', '~': 'j'
}

decryption_dict = {value: key for key, value in encryption_dict.items()}


def encrypt(text):
    i = ''
    for char in text:
        i += encryption_dict[char]
    return i
def decrypt(text):
    i = ''
    for char in text:
        i += decryption_dict[char]
    return i

while True:
    try:
        choice = input('For Encryption enter "1", for decryption type "2": ')
        if int(choice) == 1:
            text = input('Enter text to be encrypted: ')
            print('The encrypted text is:')
            print(encrypt(text))
            break
        elif int(choice) == 2:
            text = input('Enter text to be decrypted: ')
            print('The decrypted text is:')
            print(decrypt(text))
            break
        else:
            print('Invalid Input. Plese choose between 1 and 2.')
            continue
    except ValueError:
        print('Invalid input. Plese choose between 1 and 2.')
        continue
        
   

        
        



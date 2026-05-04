def caesar_cipher(message, key, decrypt=False):

    result = ""
    # Determine shift direction: positive for encryption, negative for decryption
    shift = key if not decrypt else -key
    
    for char in message:
        if char.isalpha():
            # Determine ASCII base ('A' for uppercase, 'a' for lowercase)
            base = ord('A') if char.isupper() else ord('a')
            # Apply shift with modulo 26 to wrap around the alphabet
            shifted = (ord(char) - base + shift) % 26
            result += chr(base + shifted)
        else:
            # Keep non-alphabetic characters unchanged
            result += char
            
    return result

# Interactive usage example
if __name__ == "__main__":
    text = input("Enter text: ")
    key = int(input("Enter shift key (1-25): "))
    mode = input("Encrypt or Decrypt? (e/d): ").lower()
    
    if mode == 'e':
        output = caesar_cipher(text, key)
        print(f"Encrypted: {output}")
    elif mode == 'd':
        output = caesar_cipher(text, key, decrypt=True)
        print(f"Decrypted: {output}")
    else:
        print("Invalid mode selected.")   
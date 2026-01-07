# Caesar Cipher Implementation
# ----------------------------
# This file provides three functions:
# 1. caesar(text, shift, encrypt=True)  -> core cipher logic
# 2. encrypt(text, shift)               -> helper for encryption
# 3. decrypt(text, shift)               -> helper for decryption
#
# The cipher shifts letters forward (encrypt) or backward (decrypt)
# while preserving uppercase and lowercase. Non-letters remain unchanged.


def caesar(text, shift, encrypt=True):
    """
    Apply a Caesar cipher to the given text.

    Parameters:
        text (str): The message to encrypt or decrypt.
        shift (int): How many letters to shift (1–25).
        encrypt (bool): True for encryption, False for decryption.

    Returns:
        str: The encrypted or decrypted text.
    """

    # Validate that shift is an integer
    if not isinstance(shift, int):
        return 'Shift must be an integer value.'

    # Validate that shift is within the allowed range
    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    # The alphabet we will shift
    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    # If decrypting, reverse the direction of the shift
    if not encrypt:
        shift = -shift

    # Create the shifted alphabet:
    # Example: shift=3 → 'defghijklmnopqrstuvwxyzabc'
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]

    # Build a translation table that maps:
    # lowercase → shifted lowercase
    # uppercase → shifted uppercase
    translation_table = str.maketrans(
        alphabet + alphabet.upper(),
        shifted_alphabet + shifted_alphabet.upper()
    )

    # Apply the translation table to the text
    encrypted_text = text.translate(translation_table)

    # Return the transformed text
    return encrypted_text


def encrypt(text, shift):
    """
    Encrypt text using a Caesar cipher.

    Parameters:
        text (str): The message to encrypt.
        shift (int): Shift amount (1–25).

    Returns:
        str: Encrypted text.
    """
    return caesar(text, shift)


def decrypt(text, shift):
    """
    Decrypt text using a Caesar cipher.

    Parameters:
        text (str): The encrypted message.
        shift (int): Shift amount used during encryption.

    Returns:
        str: Decrypted text.
    """
    return caesar(text, shift, encrypt=False)


# Example usage when running this file directly
if __name__ == "__main__":
    message = "Hello World"
    encrypted = encrypt(message, 3)
    print("Encrypted:", encrypted)

    decrypted = decrypt(encrypted, 3)
    print("Decrypted:", decrypted)
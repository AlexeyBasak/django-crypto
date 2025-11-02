# systems/ciphers/vigenere.py
from .base_core import BaseCipher

class VigenereCipher(BaseCipher):
    def _validate_key(self, key: str) -> str:
        if not key:
            raise ValueError("Ключ не может быть пустым.")
        if not all(c in self.alphabet for c in key):
            raise ValueError("Все символы ключа должны быть в алфавите.")
        return key

    def _process(self, text: str, key: str, operation: str) -> str:
        key = self._validate_key(key)
        result = []
        key_len = len(key)
        key_index = 0

        for char in text:
            if char not in self.alphabet:
                result.append(char)
                continue

            key_char = key[key_index % key_len]
            key_index += 1

            text_pos = self.alphabet.find(char)
            key_pos = self.alphabet.find(key_char)
            m = len(self.alphabet)

            if operation == 'encrypt':
                new_pos = (text_pos + key_pos) % m
            else:  # decrypt
                new_pos = (text_pos - key_pos + m) % m

            result.append(self.alphabet[new_pos])

        return "".join(result)

    def encrypt(self, plaintext: str, key: str) -> str:
        return self._process(plaintext, key, 'encrypt')

    def decrypt(self, ciphertext: str, key: str) -> str:
        return self._process(ciphertext, key, 'decrypt')
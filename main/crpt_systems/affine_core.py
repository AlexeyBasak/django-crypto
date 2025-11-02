# systems/ciphers/affine.py
from math import gcd
from .base_core import BaseCipher

class AffineCipher(BaseCipher):
    def _validate_key(self, key: str) -> tuple[int, int]:
        if len(key) != 2:
            raise ValueError("Ключ должен состоять из двух символов.")
        if not all(c in self.alphabet for c in key):
            raise ValueError("Оба символа ключа должны быть в алфавите.")
        a = self.alphabet.find(key[0])
        b = self.alphabet.find(key[1])
        m = len(self.alphabet)
        if gcd(a, m) != 1:
            raise ValueError("Первый символ ключа должен быть взаимно прост с мощностью алфавита.")
        return a, b

    def _process(self, text: str, a: int, b: int, operation: str) -> str:
        m = len(self.alphabet)
        result = []
        if operation == 'encrypt':
            for char in text:
                if char in self.alphabet:
                    x = self.alphabet.find(char)
                    new_pos = (a * x + b) % m
                    result.append(self.alphabet[new_pos])
                else:
                    result.append(char)
        else:  # decrypt
            a_inv = self._mod_inverse(a, m)
            for char in text:
                if char in self.alphabet:
                    y = self.alphabet.find(char)
                    new_pos = (a_inv * (y - b)) % m
                    result.append(self.alphabet[new_pos])
                else:
                    result.append(char)
        return "".join(result)

    def encrypt(self, plaintext: str, key: str) -> str:
        a, b = self._validate_key(key)
        return self._process(plaintext, a, b, 'encrypt')

    def decrypt(self, ciphertext: str, key: str) -> str:
        a, b = self._validate_key(key)
        return self._process(ciphertext, a, b, 'decrypt')
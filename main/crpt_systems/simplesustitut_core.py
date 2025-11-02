# systems/ciphers/substitution.py
from .base_core import BaseCipher

class SubstitutionCipher(BaseCipher):
    def _validate_key(self, key_alphabet: str) -> str:
        if len(key_alphabet) != len(self.alphabet):
            raise ValueError("Длина ключа должна совпадать с длиной алфавита.")
        if set(key_alphabet) != set(self.alphabet):
            raise ValueError("Ключ должен содержать те же символы, что и алфавит.")
        return key_alphabet

    def _process(self, text: str, key_alphabet: str, operation: str) -> str:
        key_alphabet = self._validate_key(key_alphabet)
        if operation == 'encrypt':
            trans = str.maketrans(self.alphabet, key_alphabet)
        else:  # decrypt
            trans = str.maketrans(key_alphabet, self.alphabet)
        return text.translate(trans)

    def encrypt(self, plaintext: str, key: str) -> str:
        return self._process(plaintext, key, 'encrypt')

    def decrypt(self, ciphertext: str, key: str) -> str:
        return self._process(ciphertext, key, 'decrypt')
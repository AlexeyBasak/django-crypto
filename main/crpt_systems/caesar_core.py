# systems/ciphers/caesar.py
from .base_core import BaseCipher

class CaesarCipher(BaseCipher):
    def _validate_key(self, key_char: str) -> int:
        if len(key_char) != 1:
            raise ValueError("Ключ должен быть одним символом.")
        if key_char not in self.alphabet:
            raise ValueError("Символ ключа отсутствует в алфавите.")
        return self.alphabet.find(key_char)

    def _process(self, text: str, shift: int, operation: str) -> str:
        mod = len(self.alphabet)
        key = shift if operation == 'encrypt' else -shift
        result = []
        for char in text:
            if char in self.alphabet:
                pos = self.alphabet.find(char)
                new_pos = (pos + key) % mod
                result.append(self.alphabet[new_pos])
            else:
                result.append(char)
        return "".join(result)

    def encrypt(self, plaintext: str, key: str) -> str:
        shift = self._validate_key(key)
        return self._process(plaintext, shift, 'encrypt')

    def decrypt(self, ciphertext: str, key: str) -> str:
        shift = self._validate_key(key)
        return self._process(ciphertext, shift, 'decrypt')
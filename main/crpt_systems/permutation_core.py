# systems/ciphers/permutation.py
from .base_core import BaseCipher

class PermutationCipher(BaseCipher):
    def _validate_key(self, key: str) -> str:
        if not key:
            raise ValueError("Ключ не может быть пустым.")
        if len(set(key)) != len(key):
            raise ValueError("Ключ должен состоять из уникальных символов.")
        if not all(c in self.alphabet for c in key):
            raise ValueError("Все символы ключа должны быть в алфавите.")
        return key

    def _get_key_order(self, key: str) -> list[int]:
        indexed = [(char, i) for i, char in enumerate(key)]
        sorted_indexed = sorted(indexed, key=lambda x: self.alphabet.find(x[0]))
        return [idx for _, idx in sorted_indexed]

    def _process(self, text: str, key: str, operation: str) -> str:
        key = self._validate_key(key)
        order = self._get_key_order(key)
        k = len(key)

        if operation == 'encrypt':
            # Дополнение до кратности длине ключа
            pad_needed = (-len(text)) % k or k
            pad_char = self.alphabet[pad_needed - 1] if pad_needed <= len(self.alphabet) else self.alphabet[0]
            padded = text + pad_char * pad_needed

            # Запись по строкам
            rows = [padded[i:i + k] for i in range(0, len(padded), k)]
            # Чтение по столбцам в порядке ключа
            result = []
            for col in order:
                for row in rows:
                    if col < len(row):
                        result.append(row[col])
            return "".join(result)

        else:  # decrypt
            if len(text) % k != 0:
                raise ValueError("Длина шифртекста должна быть кратна длине ключа.")
            num_rows = len(text) // k

            # Восстановление таблицы
            grid = [[''] * k for _ in range(num_rows)]
            idx = 0
            for col in order:
                for row in range(num_rows):
                    grid[row][col] = text[idx]
                    idx += 1

            # Чтение по строкам
            decrypted = ''.join(''.join(row) for row in grid)

            # Удаление padding
            if decrypted:
                last_char = decrypted[-1]
                if last_char in self.alphabet:
                    pad_indicator = self.alphabet.find(last_char) + 1
                    if 1 <= pad_indicator <= k and decrypted.endswith(last_char * pad_indicator):
                        decrypted = decrypted[:-pad_indicator]
            return decrypted

    def encrypt(self, plaintext: str, key: str) -> str:
        return self._process(plaintext, key, 'encrypt')

    def decrypt(self, ciphertext: str, key: str) -> str:
        return self._process(ciphertext, key, 'decrypt')
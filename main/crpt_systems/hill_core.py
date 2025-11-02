# systems/ciphers/hill.py
from .base_core import BaseCipher

class HillCipher(BaseCipher):
    def _validate_key(self, key: str) -> list[list[int]]:
        if len(key) != 4:
            raise ValueError("Ключ должен состоять из 4 символов.")
        if not all(c in self.alphabet for c in key):
            raise ValueError("Все символы ключа должны быть в алфавите.")
        nums = [self.alphabet.find(c) for c in key]
        matrix = [[nums[0], nums[1]], [nums[2], nums[3]]]
        m = len(self.alphabet)
        det = (matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]) % m
        if self._gcd(det, m) != 1:
            raise ValueError("Детерминант матрицы не взаимно прост с мощностью алфавита.")
        return matrix

    def _gcd(self, a, b):
        while b:
            a, b = b, a % b
        return a

    def _inverse_matrix(self, matrix: list[list[int]]) -> list[list[int]]:
        m = len(self.alphabet)
        a, b = matrix[0][0], matrix[0][1]
        c, d = matrix[1][0], matrix[1][1]
        det = (a * d - b * c) % m
        det_inv = self._mod_inverse(det, m)
        return [
            [(d * det_inv) % m, (-b * det_inv) % m],
            [(-c * det_inv) % m, (a * det_inv) % m]
        ]

    def _process(self, text: str, key_matrix: list[list[int]], operation: str) -> str:
        m = len(self.alphabet)
        alpha_chars = [c for c in text if c in self.alphabet]
        if not alpha_chars:
            return text

        # Дополнение до чётного количества
        if len(alpha_chars) % 2 != 0:
            alpha_chars.append(self.alphabet[0])

        matrix = key_matrix if operation == 'encrypt' else self._inverse_matrix(key_matrix)

        processed = []
        for i in range(0, len(alpha_chars), 2):
            x1 = self.alphabet.find(alpha_chars[i])
            x2 = self.alphabet.find(alpha_chars[i+1])
            y1 = (matrix[0][0] * x1 + matrix[1][0] * x2) % m
            y2 = (matrix[0][1] * x1 + matrix[1][1] * x2) % m
            processed.extend([self.alphabet[y1], self.alphabet[y2]])

        # Восстановление неалфавитных символов
        result = []
        iter_proc = iter(processed)
        for char in text:
            if char in self.alphabet:
                result.append(next(iter_proc))
            else:
                result.append(char)
        # Добавляем остаток (если был padding)
        result.extend(iter_proc)
        return "".join(result)

    def encrypt(self, plaintext: str, key: str) -> str:
        matrix = self._validate_key(key)
        return self._process(plaintext, matrix, 'encrypt')

    def decrypt(self, ciphertext: str, key: str) -> str:
        matrix = self._validate_key(key)
        return self._process(ciphertext, matrix, 'decrypt')
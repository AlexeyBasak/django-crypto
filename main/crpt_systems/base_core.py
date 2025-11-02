# systems/ciphers/base.py
from abc import ABC, abstractmethod
from math import gcd

class BaseCipher(ABC):
    """Базовый класс для всех криптосистем."""

    def __init__(self, alphabet: str):
        self.alphabet = self._validate_alphabet(alphabet)

    @staticmethod
    def _egcd(a: int, b: int) -> tuple[int, int, int]:
        """Расширенный алгоритм Евклида."""
        if a == 0:
            return (b, 0, 1)
        g, y, x = BaseCipher._egcd(b % a, a)
        return (g, x - (b // a) * y, y)

    @staticmethod
    def _mod_inverse(a: int, m: int) -> int:
        """Модульное обратное число."""
        g, x, _ = BaseCipher._egcd(a, m)
        if g != 1:
            raise ValueError(f"Модульное обратное не существует для a={a}, m={m}")
        return x % m

    def _validate_alphabet(self, alphabet: str) -> str:
        if not alphabet:
            raise ValueError("Алфавит не может быть пустым.")
        if len(set(alphabet)) != len(alphabet):
            raise ValueError("Алфавит содержит повторяющиеся символы.")
        return alphabet

    @abstractmethod
    def encrypt(self, plaintext: str, key) -> str:
        pass

    @abstractmethod
    def decrypt(self, ciphertext: str, key) -> str:
        pass
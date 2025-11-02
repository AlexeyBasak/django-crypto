from .caesar_core import CaesarCipher
from .affine_core import AffineCipher
from .hill_core import HillCipher
from .permutation_core import PermutationCipher
from .simplesustitut_core import SubstitutionCipher
from .vigenere_core import VigenereCipher


CIPHER_NAME_TO_CLASS = {
    "Шифр Цезаря": CaesarCipher,
    "Афинный Шифр": AffineCipher,
    "Шифр Хилла": HillCipher,
    "Шифр перестановки": PermutationCipher,
    "Шифр простой замены": SubstitutionCipher,
    "Шифр Виженера": VigenereCipher,
}


def get_cipher(cipher_name: str, alphabet: str):
    cipher_class = CIPHER_NAME_TO_CLASS.get(cipher_name)
    if cipher_class is None:
        available = ", ".join(CIPHER_NAME_TO_CLASS.keys())
        raise ValueError(
            f"Неизвестная криптосистема: '{cipher_name}'. "
            f"Доступные: {available}"
        )
    return cipher_class(alphabet)
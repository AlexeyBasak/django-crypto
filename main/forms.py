# forms.py
from django import forms


class CryptoForm(forms.Form):
    alphabet = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-textarea',
            'placeholder': 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ ',
            'rows': 2
        }),
        required=False,
        label="Алфавит (опционально)"
    )

    input = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-textarea',
            'placeholder': 'Введите текст для шифрования/дешифрования',
            'rows': 4
        }),
        required=True,
        label="Текст для обработки *"
    )

    key = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-textarea',
            'placeholder': 'Введите ключ в соответствующем формате',
            'rows': 3
        }),
        required=True,
        label="Ключ *"
    )


class FileCryptoForm(forms.Form):
    alphabet_file = forms.FileField(
        required=False,
        widget=forms.FileInput(attrs={
            'class': 'form-file',
            'accept': '.txt'
        }),
        label="Файл с алфавитом (alphabet.txt)"
    )

    input_file = forms.FileField(
        required=True,
        widget=forms.FileInput(attrs={
            'class': 'form-file',
            'accept': '.txt'
        }),
        label="Файл с текстом (in.txt) *"
    )

    key_file = forms.FileField(
        required=True,
        widget=forms.FileInput(attrs={
            'class': 'form-file',
            'accept': '.txt'
        }),
        label="Файл с ключом (key.txt) *"
    )


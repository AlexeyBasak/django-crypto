from django.shortcuts import render, HttpResponse, get_object_or_404
from .forms import CryptoForm, FileCryptoForm
from .crpt_systems.get_core import get_cipher
from .models import Operation, Cryptosystem


def index(request):
    return render(request, 'main/index.html')


def text_mode(request):
    systems = Cryptosystem.objects.all()
    if request.method == 'POST':
        form = CryptoForm(request.POST)
        cryptosystem_id = request.POST.get('crypto_system')
        operation = request.POST.get('operation')

        cryptosystem = get_object_or_404(Cryptosystem, id=cryptosystem_id)

        if not operation:
            return render(request, 'main/file_mode.html', {
                'systems': systems,
                'form': FileCryptoForm(),
                'error': 'Пожалуйста, выберите тип операции'
            })
        
        if form.is_valid():
            alphabet = form.cleaned_data['alphabet']
            if len(alphabet) == 0:
                alphabet = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ "
            input_text = form.cleaned_data['input']
            key = form.cleaned_data['key']
            try:

                cipher = get_cipher(cryptosystem.name, alphabet)

                result = ''
                if operation == 'ENC':
                    result = cipher.encrypt(input_text, key)
                else:
                    result = cipher.decrypt(input_text, key)

                Operation.objects.create(
                    cryptosystem=cryptosystem,
                    input_data=input_text,
                    output_data=result
                )
                print("Lets'go in history")
                return render(request, 'main/result.html', {
                    'success': True,
                    'mode': 'text',
                    'result_text': result
                })
            except Exception as e:
                return render(request, 'main/text_mode.html', {
                    'systems': systems,
                    'form': form,
                    'error': str(e)
                })
    else:
        form = CryptoForm()

    return render(request, 'main/text_mode.html', {'form': form, 'systems': systems})


def file_mode(request):
    systems = Cryptosystem.objects.all()
    if request.method == 'POST':
        form = FileCryptoForm(request.POST, request.FILES)
        cryptosystem_id = request.POST.get('crypto_system')
        operation = request.POST.get('operation')
        
        cryptosystem = get_object_or_404(Cryptosystem, id=cryptosystem_id)

        if not operation:
            return render(request, 'main/file_mode.html', {
                'systems': systems,
                'form': FileCryptoForm(),
                'error': 'Пожалуйста, выберите тип операции'
            })

        if form.is_valid():
            alphabet_file = form.cleaned_data.get('alphabet_file')
            input_file = form.cleaned_data['input_file']
            key_file = form.cleaned_data['key_file']
            alphabet = ""
            if alphabet_file:
                alphabet = alphabet_file.read().decode('utf-8').strip()
            if len(alphabet) == 0:
                alphabet = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ "
            input_text = input_file.read().decode('utf-8')
            key = key_file.read().decode('utf-8')
            try:
                
                cipher = get_cipher(cryptosystem.name, alphabet)

                result = ''
                if operation == 'ENC':
                    result = cipher.encrypt(input_text, key)
                else:
                    result = cipher.decrypt(input_text, key)

                output_filename = "encrypt.txt" if operation == 'ENC' else "decrypt.txt"
                response = HttpResponse(result, content_type='text/plain; charset=utf-8')
                response['Content-Disposition'] = f'attachment; filename="{output_filename}"'

                Operation.objects.create(
                    cryptosystem=cryptosystem,
                    input_data=input_text,
                    output_data=result
                )

                return response

            except Exception as e:
                return render(request, 'main/file_mode.html', {
                    'systems': systems,
                    'form': form,
                    'error': f'{str(e)}'
                })
        else:
            return render(request, 'main/file_mode.html', {
                'systems': systems,
                'form': form,
                'error': 'Исправьте ошибки в загрузке файлов'
            })

    else:
        form = FileCryptoForm()

    return render(request, 'main/file_mode.html', {'form': form, 'systems': systems,})


def result(request):
    return render(request, 'main/result.html')


def download_file(request):
    return render(request, 'main/download_file.html')


def history(request):
    operations = Operation.objects.all()
    return render(request, 'main/history.html', {'operations': operations})


def history_field(request, operation_id):
    operation = get_object_or_404(Operation, id=operation_id)
    input_data = operation.input_data
    output_data = operation.output_data
    cryptosystem = operation.cryptosystem.name
    description = operation.cryptosystem.description
    return render(request, 'main/history_field.html', {
        'input_data': input_data,
        'output_data': output_data,
        'cryptosystem': cryptosystem,
        'description': description
    })

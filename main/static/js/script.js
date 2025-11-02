// Основной скрипт для взаимодействия
document.addEventListener('DOMContentLoaded', function() {
    // Обработка выбора режима на главной странице
    const modeCards = document.querySelectorAll('.mode-card');
    const modeForm = document.getElementById('modeForm');
    const selectedMode = document.getElementById('selectedMode');

    if (modeCards.length > 0) {
        modeCards.forEach(card => {
            card.addEventListener('click', function(e) {
                if (!e.target.classList.contains('mode-select-btn')) {
                    const mode = this.getAttribute('data-mode');
                    selectedMode.value = mode;
                    modeForm.submit();
                }
            });
        });

        const modeSelectBtns = document.querySelectorAll('.mode-select-btn');
        modeSelectBtns.forEach(btn => {
            btn.addEventListener('click', function(e) {
                e.stopPropagation();
                const card = this.closest('.mode-card');
                const mode = card.getAttribute('data-mode');
                selectedMode.value = mode;
                modeForm.submit();
            });
        });
    }
});

// Обновление формата ключа при выборе криптосистемы
function updateKeyFormat() {
    const cryptoSystem = document.getElementById('crypto_system').value;
    const keyFormat = document.getElementById('key_format');
    const formats = {
        'shift': 'Целое число (например: 3)',
        'affine': 'Два целых числа через пробел (например: 5 8)',
        'substitution': 'Строка подстановки (например: ЯЮЭЬЫЪЩШЧЦХФУТСРПОНМЛКЙИЗЖЁЕДГВБА)',
        'hill': 'Квадратная матрица (например: 2 3\\n5 7 для матрицы 2x2)',
        'permutation': 'Ключ перестановки (например: 3 1 4 2)',
        'vigenere': 'Ключевое слово (например: КЛЮЧ)'
    };

    if (keyFormat && formats[cryptoSystem]) {
        keyFormat.textContent = formats[cryptoSystem];
    }
}

// Подсветка обязательных полей
function highlightRequiredFields() {
    const requiredFields = document.querySelectorAll('input[required], textarea[required], select[required]');
    requiredFields.forEach(field => {
        field.addEventListener('invalid', function() {
            this.style.borderColor = '#dc3545';
        });

        field.addEventListener('input', function() {
            if (this.checkValidity()) {
                this.style.borderColor = '#28a745';
            }
        });
    });
}

// Инициализация при загрузке
document.addEventListener('DOMContentLoaded', function() {
    highlightRequiredFields();

    // Если на странице есть выбор криптосистемы, инициализируем формат ключа
    if (document.getElementById('crypto_system')) {
        updateKeyFormat();
    }
});
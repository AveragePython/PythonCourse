# Установка среды для курса

Здесь всё, что нужно, чтобы запускать код из видео: Python, VS Code и Git.
Займёт 10–15 минут.

## 1. Python

Нужен Python 3.10 или новее.

### Windows

1. Скачайте установщик с https://www.python.org/downloads/
2. Запустите `.exe`
3. **Обязательно** отметьте «Add python.exe to PATH» — это самая частая проблема
4. Проверка в Command Prompt: `python --version`. Должно вывести `Python 3.12.x`

### macOS

Установщик с python.org или Homebrew: `brew install python`.
Проверка: `python3 --version`

### Linux (Ubuntu/Debian)

`sudo apt update`, затем `sudo apt install python3 python3-pip python3-venv`.
Проверка: `python3 --version`

## 2. VS Code

1. Скачайте с https://code.visualstudio.com/
2. Extensions (`Ctrl+Shift+X`) → установите «Python» (Microsoft)
3. `Ctrl+Shift+P` → «Python: Select Interpreter» → выберите установленный Python
4. Создайте `test.py` с одной строкой `print("Привет, курс!")`
5. Запустите `F5`. В терминале появится «Привет, курс!»

## 3. Git (опционально)

Скачайте с https://git-scm.com/ (Windows — по умолчанию).
Проверка: `git --version`

Настройка:
`git config --global user.name "Ваше Имя"`
`git config --global user.email "ваш@email.com"`

Скачать курс: `git clone [ссылка]`

## Если что-то пошло не так

- `python` не найден → переустановите с галочкой PATH или используйте `py --version`
- Windows: `python` открывает Microsoft Store → используйте `py` или отключите псевдонимы в Параметрах
- VS Code не видит Python → `Ctrl+Shift+P` → «Python: Select Interpreter» → «Enter interpreter path»
- Кракозябры/UnicodeDecodeError → сохраняйте файлы в UTF-8
- Кириллица в пути → перенесите проект в `C:\courses\python`
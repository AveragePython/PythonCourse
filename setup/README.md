# Установка среды для курса

Здесь всё, что нужно, чтобы запускать код из видео: Python, VS Code и Git.
Займёт 10–15 минут. Если что-то не получится — в конце есть раздел «Если что-то пошло не так».

**Проверено на:** Python 3.12, VS Code 1.9x, Windows 11 / macOS 14 / Ubuntu 24.04.
Подойдут и более новые версии.

---

## 1. Python

Нужен Python 3.10 или новее. Python 2 не подойдёт — он не поддерживается с 2021 года.

### Windows

1. Скачайте установщик: https://www.python.org/downloads/ (кнопка **Download Python 3.x**).
2. Запустите `.exe`.
3. **Обязательно** поставьте галочку **«Add python.exe to PATH»** внизу первого экрана установщика.
   Без неё команда `python` не будет работать из терминала — это самая частая проблема.
4. Нажмите **Install Now** и дождитесь окончания.
5. Проверка: откройте **Command Prompt** (Win+R → `cmd`) и выполните:

python --version

Должно вывести что-то вроде `Python 3.12.4`.

### macOS

Вариант А — установщик:
1. Скачайте `.pkg` с https://www.python.org/downloads/ и установите.

Вариант Б — Homebrew (если он у вас есть):
```bash
brew install python

Проверка (на macOS команда обычно python3):

python3 --version

Linux (Ubuntu / Debian)

sudo apt update
sudo apt install python3 python3-pip python3-venv

Проверка:

python3 --version

2. VS Code
Скачайте с https://code.visualstudio.com/ и установите.

Откройте VS Code → Extensions (Ctrl+Shift+X, на macOS Cmd+Shift+X).

Найдите Python (издатель — Microsoft) и нажмите Install.

Выберите интерпретатор:

Ctrl+Shift+P (macOS: Cmd+Shift+P) → введите Python: Select Interpreter;

выберите установленный Python (например, Python 3.12.x).

Если список пуст — нажмите Enter interpreter path и укажите путь вручную (см. «Если что-то пошло не так»).

3. Git (опционально)
Нужен, если: хотите клонировать репозиторий командой или предлагать правки через pull request.
Не нужен, если: вам достаточно скачать код кнопкой Code → Download ZIP на странице репозитория.

Установка:

Windows / macOS: скачайте с https://git-scm.com/ и установите (на Windows оставьте настройки по умолчанию).

Linux: sudo apt install git.

Одноразовая настройка (подставьте свои данные):

git config --global user.name "Ваше Имя"
git config --global user.email "ваш@email.com"
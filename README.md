# Multilingual Cyrillic Transliteration GUI

A lightweight desktop GUI that lets you **type using a Latin keyboard and produce Cyrillic text in real time**.

Designed for:
- Slavic, Turkic, Uralic, Caucasian & Siberian languages
- Learners, linguists, polyglots, translators
- Writing *without* switching keyboard layouts

## Features

- Live Latin → Cyrillic transliteration
- Cursor-synchronised output
- Clickable Cyrillic keypad
- Latin hints under each Cyrillic key
- Adjustable text size
- Multiple language profiles
- Fully offline & hackable

## Supported languages

Russian, Ukrainian, Belarusian, Bulgarian, Macedonian, Serbian, Montenegrin
Kazakh, Kyrgyz, Tatar, Bashkir, Chuvash, Yakut (Sakha), Tuvan, Altai
Tajik, Mongolian
Komi, Udmurt, Mari
Ossetian, Buryat, Evenki, Nenets

(Practical, keyboard-friendly transliteration schemes)

## Requirements

- Python 3.9+
- tkinter (usually included)
- pyperclip (optional, for clipboard support)

Install dependencies:
```bash
pip install -r requirements.txt
```
## Windows binary

A **Windows 10–compatible standalone binary** (no installation required) is provided in the `dist/` folder.

It was built using:

```bash
python -m PyInstaller --onefile --windowed --name Translit translit_gui.py
```
## License
This project is licensed under the GNU General Public License v3.0.
See the LICENSE file for details.

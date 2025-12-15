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
- Optional spell-checking for supported languages

## Supported languages

### Transliteration (typing) support

Russian, Ukrainian, Belarusian, Bulgarian, Macedonian, Serbian, Montenegrin
Kazakh, Kyrgyz, Tatar, Bashkir, Chuvash, Yakut (Sakha), Tuvan, Altai
Tajik, Mongolian
Komi, Udmurt, Mari
Ossetian, Buryat, Evenki, Nenets

*(Practical, keyboard-friendly transliteration schemes)*

### Spell-checking support

Spell-checking is available for the following languages when Hunspell
dictionaries are present:

- Russian
- Ukrainian
- Bulgarian
- Serbian
- Belarusian
- Macedonian
- Mongolian

The spell-checking dictionaries are standard **Hunspell** dictionaries
sourced from publicly available repositories, primarily:

- **JetBrains Hunspell Dictionaries**
  https://github.com/JetBrains/hunspell-dictionaries

- **Chromium / Mozilla Hunspell Dictionaries**
  https://github.com/cvsuser-chromium/third_party_hunspell_dictionaries

These dictionaries are **not modified** by this project and are distributed
under their respective licenses (see individual dictionary folders).

Languages without listed dictionaries will still work fully for
transliteration, but the *Check spelling* button will be disabled.

## Requirements

- Python 3.9+
- tkinter (usually included with Python)
- pyperclip (optional, for clipboard support)
- spylls (required for spell-checking)

Install dependencies:

```bash
pip install -r requirements.txt
```
## Windows binary

Make sure `spylls` is installed in the same Python environment used by PyInstaller:

```bat
python -m pip install spylls pyinstaller
py -m PyInstaller --onefile --windowed --name TranslitRU --add-data "dictionaries;dictionaries" --add-data "language_packs_extra.py;." --hidden-import spylls --hidden-import spylls.hunspell --collect-all spylls translit_gui.py
```
## License
This project is licensed under the GNU General Public License v3.0.
See the LICENSE file for details.

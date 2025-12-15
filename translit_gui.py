# Translit – English ↔ Cyrillic transliteration tool
# Copyright (C) 2025 Roman Zhvanskiy
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, version 3 of the License
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
# See the GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.


import tkinter as tk
from tkinter import ttk
from dataclasses import dataclass
from language_packs_extra import EXTRA_LANGUAGE_DATA
import os
import re
import sys

try:
    import pyperclip
except ImportError:
    pyperclip = None

try:
    from spylls.hunspell import Dictionary as SpyllsDictionary
except ImportError:
    SpyllsDictionary = None


DEBUG_SPELLCHECK = False

FONT_SIZES = [8, 9, 10, 11, 12, 14, 16, 18, 20]


@dataclass(frozen=True)
class LanguageProfile:
    name: str
    latin_to_cyr: dict
    cyr_to_lat: dict
    keypad_order: list  # list of Cyrillic chars in keypad order

LANGUAGES = {
    name: LanguageProfile(
        name=name,
        latin_to_cyr=data["latin_to_cyr"],
        cyr_to_lat=data["cyr_to_lat"],
        keypad_order=data["keys"],
    )
    for name, data in EXTRA_LANGUAGE_DATA.items()
}

DICT_FOR_LANG = {
    "Russian":   "dictionaries/ru_RU/ru_RU",
    "Ukrainian": "dictionaries/uk_UA/uk_UA",
    "Bulgarian": "dictionaries/bg_BG/bg_BG",
    "Serbian":   "dictionaries/sr/sr",
    "Belarusian":  "dictionaries/be_BY/be_BY",
    "Macedonian":  "dictionaries/mk_MK/mk_MK",
    "Mongolian":   "dictionaries/mn_MN/mn_MN",
}
def resource_path(rel_path: str) -> str:
    """Works both in dev and in PyInstaller --onefile builds."""
    base = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base, rel_path)


class SpellChecker:
    def __init__(self, dict_map: dict):
        self.dict_map = dict_map
        self._cache = {}  # lang -> spylls dict or None
        self._load_errors = {}  # lang -> exception string
        self.word_re = re.compile(r"[^\W\d_]+", re.UNICODE)

    def is_available(self, lang: str) -> bool:
        if SpyllsDictionary is None:
            return False
        if lang not in self.dict_map:
            return False
        base_rel = self.dict_map[lang]
        aff = resource_path(base_rel + ".aff")
        dic = resource_path(base_rel + ".dic")
        return os.path.exists(aff) and os.path.exists(dic)

    def _get_dict(self, lang: str):
        if lang in self._cache:
            return self._cache[lang]

        self._load_errors.pop(lang, None)

        if not self.is_available(lang):
            self._cache[lang] = None
            return None

        base = resource_path(self.dict_map[lang])

        try:
            d = SpyllsDictionary.from_files(base)   # <-- IMPORTANT
        except Exception as e:
            d = None
            self._load_errors[lang] = repr(e)

        self._cache[lang] = d
        return d

    def check_text(self, text: str, lang: str):
        """
        Returns:
          - words: list[str]
          - spans: list[tuple[int,int]] (start,end char offsets in 'text')
          - ok_flags: list[int] (1 ok, 0 misspelled)
        """
        d = self._get_dict(lang)
        words, spans, ok_flags = [], [], []

        for m in self.word_re.finditer(text):
            w = m.group(0)
            words.append(w)
            spans.append((m.start(), m.end()))
            if d is None:
                ok_flags.append(1)  # if unavailable, treat as "ok"
            else:
                ok_flags.append(1 if (d.lookup(w) or d.lookup(w.lower())) else 0)

        return words, spans, ok_flags


# -------------------------
# App state (current language)
# -------------------------
current_lang = LANGUAGES["Russian"]
LATIN_TO_CYR = current_lang.latin_to_cyr
CYR_TO_LAT = current_lang.cyr_to_lat
TOKENS = sorted(LATIN_TO_CYR.keys(), key=len, reverse=True)
spellchecker = SpellChecker(DICT_FOR_LANG)

def translit(text: str) -> str:
    out = []
    i = 0
    n = len(text)
    while i < n:
        matched = False
        for tok in TOKENS:
            L = len(tok)
            if i + L <= n and text[i:i+L].lower() == tok:
                c = LATIN_TO_CYR[tok]
                if text[i].isupper():
                    c = c.upper()
                out.append(c)
                i += L
                matched = True
                break
        if not matched:
            out.append(text[i])
            i += 1
    return "".join(out)


# === GUI ===

root = tk.Tk()
root.title("English ↔ Cyrillic (multi-language)")
root.geometry("980x600")

frm = ttk.Frame(root, padding=10)
frm.pack(fill="both", expand=True)

ttk.Label(frm, text="Latin (type or click):").grid(row=0, column=0, sticky="w")
ttk.Label(frm, text="Cyrillic output:").grid(row=0, column=1, sticky="w")

latin_txt = tk.Text(frm, wrap="word", height=14)
cyr_txt = tk.Text(frm, wrap="word", height=14)

latin_txt.grid(row=1, column=0, sticky="nsew", padx=(0, 8))
cyr_txt.grid(row=1, column=1, sticky="nsew")

frm.columnconfigure(0, weight=1)
frm.columnconfigure(1, weight=1)
frm.rowconfigure(1, weight=1)

current_font_size = tk.IntVar(value=12)

def update_text_font(size):
    size = int(size)
    latin_txt.configure(font=("TkDefaultFont", size))
    cyr_txt.configure(font=("TkDefaultFont", size))

update_text_font(current_font_size.get())

def refresh_output(event=None):
    latin_pos = latin_txt.index("insert")
    latin_offset = len(latin_txt.get("1.0", latin_pos))

    full_latin = latin_txt.get("1.0", "end-1c")
    full_cyr = translit(full_latin)

    prefix_cyr = translit(full_latin[:latin_offset])
    cyr_offset = len(prefix_cyr)

    cyr_txt.delete("1.0", "end")
    cyr_txt.insert("1.0", full_cyr)
    cyr_txt.mark_set("insert", f"1.0+{cyr_offset}c")
    clear_spell_marks()


latin_txt.bind("<KeyRelease>", refresh_output)
latin_txt.bind("<ButtonRelease-1>", refresh_output)

def copy_output():
    if pyperclip is None:
        root.clipboard_clear()
        root.clipboard_append(cyr_txt.get("1.0", "end-1c"))
        return
    pyperclip.copy(cyr_txt.get("1.0", "end-1c"))

def clear_all():
    latin_txt.delete("1.0", "end")
    cyr_txt.delete("1.0", "end")
    latin_txt.focus_set()


def update_spell_button():
    if "spell_btn" not in globals():
        return
    if spellchecker.is_available(current_lang.name):
        spell_btn.state(["!disabled"])
    else:
        spell_btn.state(["disabled"])


def clear_spell_marks():
    cyr_txt.tag_remove("misspelled", "1.0", "end")

def do_spellcheck():
    clear_spell_marks()

    lang = current_lang.name
    d = spellchecker._get_dict(lang)
    if DEBUG_SPELLCHECK:
        print(f"[spell] language={lang!r} available={spellchecker.is_available(lang)} dict_loaded={d is not None}")
    if d is None:
        err = spellchecker._load_errors.get(lang)
        if err and DEBUG_SPELLCHECK:
            print(f"[spell] dictionary load error: {err}")
        return

    text = cyr_txt.get("1.0", "end-1c")
    words, spans, ok_flags = spellchecker.check_text(text, lang)

    miss = [(w, sp) for w, sp, ok in zip(words, spans, ok_flags) if ok == 0]
    if DEBUG_SPELLCHECK:

        print(f"[spell] words={len(words)} misspelled={len(miss)}")
        if miss:
            print("[spell] misspelled words:", ", ".join(w for w, _ in miss))

    tags_added = 0
    for (start, end), ok in zip(spans, ok_flags):
        if ok == 0:
            cyr_txt.tag_add("misspelled", f"1.0+{start}c", f"1.0+{end}c")
            tags_added += 1
    if DEBUG_SPELLCHECK:

        print(f"[spell] tags_added={tags_added}")

def insert_pair(cyr):
    lat = CYR_TO_LAT.get(cyr, "")
    latin_txt.insert("insert", lat)
    refresh_output()
    latin_txt.focus_set()


# ---- Top control bar (buttons + slider + language dropdown) ----
btns = ttk.Frame(frm)
btns.grid(row=2, column=0, columnspan=2, sticky="ew", pady=6)
btns.columnconfigure(0, weight=1)

ttk.Button(btns, text="Copy Cyrillic", command=copy_output).pack(side="left")
ttk.Button(btns, text="Clear", command=clear_all).pack(side="left", padx=8)
spell_btn = ttk.Button(btns, text="Check spelling", command=do_spellcheck)
spell_btn.pack(side="left", padx=(8, 0))
update_spell_button()   # <-- add this here

# Language dropdown (right side)
lang_var = tk.StringVar(value=current_lang.name)
lang_box = ttk.Combobox(
    btns,
    textvariable=lang_var,
    values=list(LANGUAGES.keys()),
    state="readonly",
    width=12
)
lang_box.pack(side="right", padx=(8, 0))
ttk.Label(btns, text="Language:").pack(side="right", padx=(0, 6))

# Font size slider (right side, before language)
font_frame = ttk.Frame(btns)
font_frame.pack(side="right", padx=(0, 18))

ttk.Label(font_frame, text="Text size:").pack(side="left", padx=(0, 6))

def on_font_slider(val):
    idx = int(round(float(val)))
    idx = max(0, min(idx, len(FONT_SIZES) - 1))
    current_font_size.set(FONT_SIZES[idx])
    update_text_font(FONT_SIZES[idx])

font_slider = ttk.Scale(
    font_frame,
    from_=0,
    to=len(FONT_SIZES) - 1,
    orient="horizontal",
    length=160,
    command=on_font_slider
)
font_slider.set(FONT_SIZES.index(12))
font_slider.pack(side="left")

size_label = ttk.Label(font_frame, textvariable=current_font_size, width=3)
size_label.pack(side="left", padx=(6, 0))

# Spellcheck styling (Tk doesn't reliably support "thick underline";
# underline + red is the consistent option)
#cyr_txt.tag_configure("misspelled", underline=True, foreground="red")
cyr_txt.tag_configure("misspelled", underline=True, foreground="red", background="#ffe6e6")#debug

# ---- Keypad ----
keypad = ttk.LabelFrame(frm, text="Keypad")
keypad.grid(row=3, column=0, columnspan=2, sticky="ew", pady=6)

LATIN_COLOR = "#0055CC"
cols = 12

def rebuild_keypad():
    # Clear existing keys
    for child in keypad.winfo_children():
        child.destroy()

    profile = LANGUAGES[lang_var.get()]
    keys = profile.keypad_order

    for i, ch in enumerate(keys):
        lat = profile.cyr_to_lat.get(ch, "")
        r, c = divmod(i, cols)

        cell = ttk.Frame(keypad, padding=0)
        cell.grid(row=r, column=c, padx=2, pady=2, sticky="nsew")

        btn = tk.Button(
            cell,
            text=ch,
            width=4,
            height=1,
            command=lambda ch=ch: insert_pair(ch),
            font=("TkDefaultFont", 12),
        )
        btn.pack(fill="x")

        hint = tk.Label(
            cell,
            text=lat,
            font=("TkDefaultFont", 10),
            fg=LATIN_COLOR if lat else "black",
        )
        hint.pack(fill="x")
        hint.bind("<Button-1>", lambda e, ch=ch: insert_pair(ch))

def apply_language(event=None):
    global current_lang, LATIN_TO_CYR, CYR_TO_LAT, TOKENS
    current_lang = LANGUAGES[lang_var.get()]
    LATIN_TO_CYR = current_lang.latin_to_cyr
    CYR_TO_LAT = current_lang.cyr_to_lat
    TOKENS = sorted(LATIN_TO_CYR.keys(), key=len, reverse=True)

    keypad.configure(text=f"Keypad ({current_lang.name})")
    rebuild_keypad()
    refresh_output()
    update_spell_button()
    clear_spell_marks()

lang_box.bind("<<ComboboxSelected>>", apply_language)

# Initial build
rebuild_keypad()
refresh_output()

latin_txt.focus_set()
root.mainloop()

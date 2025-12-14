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

try:
    import pyperclip
except ImportError:
    pyperclip = None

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


# -------------------------
# App state (current language)
# -------------------------
current_lang = LANGUAGES["Russian"]
LATIN_TO_CYR = current_lang.latin_to_cyr
CYR_TO_LAT = current_lang.cyr_to_lat
TOKENS = sorted(LATIN_TO_CYR.keys(), key=len, reverse=True)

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

lang_box.bind("<<ComboboxSelected>>", apply_language)

# Initial build
rebuild_keypad()
refresh_output()

latin_txt.focus_set()
root.mainloop()

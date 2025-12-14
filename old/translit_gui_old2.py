import tkinter as tk
from tkinter import ttk
import pyperclip
FONT_SIZES = [8, 9, 10, 11, 12, 14, 16, 18, 20]

# === YOUR TABLE ===

LATIN_TO_CYR = {
    "#": "№",
    "a": "а",
    "b": "б",
    "v": "в", "w": "в",
    "g": "г",
    "d": "д",
    "e": "е",
    "yo": "ё", "ö": "ё", "jo": "ё",
    "zh": "ж",
    "z": "з",
    "i": "и",
    "j": "й",
    "k": "к",
    "l": "л",
    "m": "м",
    "n": "н",
    "o": "о",
    "p": "п",
    "r": "р",
    "s": "с",
    "t": "т",
    "u": "у",
    "f": "ф",
    "h": "х", "x": "х",
    "c": "ц",
    "ch": "ч",
    "sh": "ш",
    "shh": "щ",
    '"': "ъ",
    "'": "ь",
    "y": "ы",
    "je": "э", "ä": "э",
    "ju": "ю", "yu": "ю", "ü": "ю",
    "ja": "я", "ya": "я", "q": "я",
}

# Preferred Latin equivalent per Cyrillic (used for buttons)
CYR_TO_LAT = {
    "№": "#",
    "а": "a",
    "б": "b",
    "в": "v",
    "г": "g",
    "д": "d",
    "е": "e",
    "ё": "yo",
    "ж": "zh",
    "з": "z",
    "и": "i",
    "й": "j",
    "к": "k",
    "л": "l",
    "м": "m",
    "н": "n",
    "о": "o",
    "п": "p",
    "р": "r",
    "с": "s",
    "т": "t",
    "у": "u",
    "ф": "f",
    "х": "h",
    "ц": "c",
    "ч": "ch",
    "ш": "sh",
    "щ": "shh",
    "ъ": '"',
    "ы": "y",
    "ь": "'",
    "э": "je",
    "ю": "ju",
    "я": "ja",
}

TOKENS = sorted(LATIN_TO_CYR.keys(), key=len, reverse=True)

def translit(text: str) -> str:
    out = []
    i = 0
    n = len(text)

    while i < n:
        for tok in TOKENS:
            if text[i:i+len(tok)].lower() == tok:
                c = LATIN_TO_CYR[tok]
                if text[i].isupper():
                    c = c.upper()
                out.append(c)
                i += len(tok)
                break
        else:
            out.append(text[i])
            i += 1

    return "".join(out)

# === GUI ===

root = tk.Tk()
root.title("English ↔ Cyrillic (table + synced keypad)")
root.geometry("980x560")

style = ttk.Style(root)


frm = ttk.Frame(root, padding=10)
frm.pack(fill="both", expand=True)

ttk.Label(frm, text="Latin (type or click):").grid(row=0, column=0, sticky="w")
ttk.Label(frm, text="Cyrillic output:").grid(row=0, column=1, sticky="w")

latin_txt = tk.Text(frm, wrap="word", height=14)
cyr_txt = tk.Text(frm, wrap="word", height=14)

latin_txt.grid(row=1, column=0, sticky="nsew", padx=(0, 8))
cyr_txt.grid(row=1, column=1, sticky="nsew")

current_font_size = tk.IntVar(value=12)

def update_text_font(size):
    size = int(size)
    latin_txt.configure(font=("TkDefaultFont", size))
    cyr_txt.configure(font=("TkDefaultFont", size))

update_text_font(current_font_size.get())

frm.columnconfigure(0, weight=1)
frm.columnconfigure(1, weight=1)
frm.rowconfigure(1, weight=1)

def refresh_output(event=None):
    # Get cursor position as an integer offset from start in the Latin text
    latin_pos = latin_txt.index("insert")
    latin_offset = len(latin_txt.get("1.0", latin_pos))

    full_latin = latin_txt.get("1.0", "end-1c")
    full_cyr = translit(full_latin)

    # Compute Cyrillic cursor offset by transliterating only the prefix
    prefix_cyr = translit(full_latin[:latin_offset])
    cyr_offset = len(prefix_cyr)

    cyr_txt.delete("1.0", "end")
    cyr_txt.insert("1.0", full_cyr)
    cyr_txt.mark_set("insert", f"1.0+{cyr_offset}c")

latin_txt.bind("<KeyRelease>", refresh_output)
latin_txt.bind("<ButtonRelease-1>", refresh_output)  # mouse clicks reposition cursor

def copy_output():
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
# Buttons
btns = ttk.Frame(frm)
btns.grid(row=2, column=0, columnspan=2, sticky="w", pady=6)

ttk.Button(btns, text="Copy Cyrillic", command=copy_output).pack(side="left")
ttk.Button(btns, text="Clear", command=clear_all).pack(side="left", padx=8)
# Font size slider
# Font size slider (placed in the same button bar)
font_frame = ttk.Frame(btns)
font_frame.pack(side="right")

ttk.Label(font_frame, text="Text size:").pack(side="left", padx=(0, 6))

font_slider = ttk.Scale(
    font_frame,
    from_=0,
    to=len(FONT_SIZES) - 1,
    orient="horizontal",
    length=160,
    command=lambda i: (
        current_font_size.set(FONT_SIZES[int(float(i))]),
        update_text_font(FONT_SIZES[int(float(i))])
    )
)

font_slider.set(FONT_SIZES.index(12))
font_slider.pack(side="left")

size_label = ttk.Label(font_frame, textvariable=current_font_size, width=3)
size_label.pack(side="left", padx=(6, 0))

# Keypad
keypad = ttk.LabelFrame(frm, text="Cyrillic keypad (adds Latin + Cyrillic)")
keypad.grid(row=3, column=0, columnspan=2, sticky="ew", pady=6)

CYR_KEYS = list(CYR_TO_LAT.keys())
cols = 12
LATIN_COLOR = "#0055CC"  # visible blue


for i, ch in enumerate(CYR_KEYS):
    lat = CYR_TO_LAT.get(ch, "")
    r, c = divmod(i, cols)

    cell = ttk.Frame(keypad, padding=0)
    cell.grid(row=r, column=c, padx=2, pady=2, sticky="nsew")

    # Big Cyrillic button
    btn = tk.Button(
        cell,
        text=ch,
        width=4,
        height=1,
        command=lambda ch=ch: insert_pair(ch),
        font=("TkDefaultFont", 12),
    )
    btn.pack(fill="x")

    # Small Latin hint label underneath
    hint = tk.Label(
        cell,
        text=lat,
        font=("TkDefaultFont", 10),
        fg=LATIN_COLOR if lat else "black",
    )
    hint.pack(fill="x")
    hint.bind("<Button-1>", lambda e, ch=ch: insert_pair(ch))


latin_txt.focus_set()
root.mainloop()

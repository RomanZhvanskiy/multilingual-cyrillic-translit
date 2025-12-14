import tkinter as tk
from tkinter import ttk
import pyperclip

# Latin (English keyboard) -> Cyrillic using YOUR table
LATIN_TO_CYR = {
    "#": "№",            # 1
    "a": "а",            # 2
    "b": "б",            # 3
    "v": "в", "w": "в",  # 4
    "g": "г",            # 5
    "d": "д",            # 6
    "e": "е",            # 7
    "yo": "ё", "ö": "ё", "jo": "ё",  # 8
    "zh": "ж",           # 9
    "z": "з",            # 10
    "i": "и",            # 11
    "j": "й",            # 12
    "k": "к",            # 13
    "l": "л",            # 14
    "m": "м",            # 15
    "n": "н",            # 16
    "o": "о",            # 17
    "p": "п",            # 18
    "r": "р",            # 19
    "s": "с",            # 20
    "t": "т",            # 21
    "u": "у",            # 22
    "f": "ф",            # 23
    "h": "х", "x": "х",  # 24
    "c": "ц",            # 25
    "ch": "ч",           # 26
    "sh": "ш",           # 27
    "shh": "щ",          # 28
    '"': "ъ",            # 29
    "y": "ы",            # 30
    # 31: ь has no Latin equivalent in your table (but we will provide a button for it)
    "je": "э", "ä": "э",              # 32
    "ju": "ю", "yu": "ю", "ü": "ю",   # 33
    "ja": "я", "ya": "я", "q": "я",   # 34
}

# Longest tokens first so shh beats sh, yo beats y, etc.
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
                cyr = LATIN_TO_CYR[tok]
                # simple case preservation: if first char uppercase -> uppercase Cyrillic
                if text[i].isupper():
                    cyr = cyr.upper()
                out.append(cyr)
                i += L
                matched = True
                break

        if not matched:
            out.append(text[i])
            i += 1

    return "".join(out)

# --- GUI ---
root = tk.Tk()
root.title("English → Cyrillic (your table + keypad)")
root.geometry("980x560")

frm = ttk.Frame(root, padding=10)
frm.pack(fill="both", expand=True)

ttk.Label(frm, text="Type (Latin / English keyboard):").grid(row=0, column=0, sticky="w")
ttk.Label(frm, text="Cyrillic output:").grid(row=0, column=1, sticky="w")

in_txt = tk.Text(frm, wrap="word", height=14)
out_txt = tk.Text(frm, wrap="word", height=14)
in_txt.grid(row=1, column=0, sticky="nsew", padx=(0, 8))
out_txt.grid(row=1, column=1, sticky="nsew")

frm.columnconfigure(0, weight=1)
frm.columnconfigure(1, weight=1)
frm.rowconfigure(1, weight=1)

def refresh_output(event=None):
    src = in_txt.get("1.0", "end-1c")
    dst = translit(src)
    out_txt.delete("1.0", "end")
    out_txt.insert("1.0", dst)

def copy_output():
    pyperclip.copy(out_txt.get("1.0", "end-1c"))

def insert_char(ch: str):
    """
    Insert the clicked Cyrillic char into the INPUT box at the cursor.
    If there's a selection, replace it.
    """
    try:
        sel_start = in_txt.index("sel.first")
        sel_end = in_txt.index("sel.last")
        in_txt.delete(sel_start, sel_end)
        in_txt.insert(sel_start, ch)
        in_txt.mark_set("insert", f"{sel_start}+{len(ch)}c")
    except tk.TclError:
        # no selection
        in_txt.insert("insert", ch)

    in_txt.focus_set()
    refresh_output()

# Buttons row (copy/clear)
btns = ttk.Frame(frm)
btns.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(10, 6))

ttk.Button(btns, text="Copy Cyrillic to clipboard", command=copy_output).pack(side="left")
ttk.Button(
    btns,
    text="Clear",
    command=lambda: (in_txt.delete("1.0", "end"), refresh_output(), in_txt.focus_set())
).pack(side="left", padx=8)

# --- Cyrillic keypad ---
keypad = ttk.LabelFrame(frm, text="Cyrillic keypad (click to insert into input)")
keypad.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(6, 0))
keypad.columnconfigure(tuple(range(12)), weight=1)

# One button per Cyrillic character (includes № and letters; also adds ь as a button)
# Order is roughly keyboard-friendly / alphabet-ish
CYR_KEYS = [
    "№",
    "а","б","в","г","д","е","ё","ж","з","и","й",
    "к","л","м","н","о","п","р","с","т","у","ф",
    "х","ц","ч","ш","щ","ъ","ы","ь","э","ю","я",
]

# Lay out in a neat grid
cols = 12
for idx, ch in enumerate(CYR_KEYS):
    r = idx // cols
    c = idx % cols
    b = ttk.Button(keypad, text=ch, width=3, command=lambda ch=ch: insert_char(ch))
    b.grid(row=r, column=c, padx=2, pady=2, sticky="ew")

# Live update while typing
in_txt.bind("<KeyRelease>", refresh_output)
refresh_output()
root.mainloop()


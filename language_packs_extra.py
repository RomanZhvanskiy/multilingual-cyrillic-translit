# language_packs_extra.py
# Extra language packs for the transliteration GUI.
#
# Exports:
#   EXTRA_LANGUAGE_DATA: dict[str, dict] with keys:
#       - "latin_to_cyr"
#       - "cyr_to_lat"
#       - "keys" (keypad order list)

def _base_ru_like_latin_to_cyr():
    # Shared “Russian-like” core you already use
    return {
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


def _base_ru_like_cyr_to_lat():
    return {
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


def _merge_dict(a, b):
    out = dict(a)
    out.update(b)
    return out

# =========================
# Russian (your exact table)
# =========================
RU_LATIN_TO_CYR = _base_ru_like_latin_to_cyr()
RU_CYR_TO_LAT = _base_ru_like_cyr_to_lat()
RU_KEYS = [
    "№",
    "а","б","в","г","д","е","ё","ж","з","и","й",
    "к","л","м","н","о","п","р","с","т","у","ф",
    "х","ц","ч","ш","щ","ъ","ы","ь","э","ю","я",
]



# =========================
# Ukrainian (practical typing)
# =========================
UA_LATIN_TO_CYR = {
    "#": "№",
    "a": "а",
    "b": "б",
    "v": "в", "w": "в",
    "h": "г",
    "g": "ґ",
    "d": "д",
    "e": "е",
    "ye": "є", "je": "є",
    "zh": "ж",
    "z": "з",
    "y": "и",
    "i": "і",
    "yi": "ї", "ji": "ї", "ï": "ї",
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
    "kh": "х", "x": "х",
    "c": "ц",
    "ch": "ч",
    "sh": "ш",
    "shh": "щ",
    "'": "ь",
    "yu": "ю", "ju": "ю", "ü": "ю",
    "ya": "я", "ja": "я", "q": "я",
}
UA_CYR_TO_LAT = {
    "№": "#",
    "а": "a",
    "б": "b",
    "в": "v",
    "г": "h",
    "ґ": "g",
    "д": "d",
    "е": "e",
    "є": "ye",
    "ж": "zh",
    "з": "z",
    "и": "y",
    "і": "i",
    "ї": "yi",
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
    "х": "kh",
    "ц": "c",
    "ч": "ch",
    "ш": "sh",
    "щ": "shh",
    "ь": "'",
    "ю": "yu",
    "я": "ya",
}
UA_KEYS = [
    "№",
    "а","б","в","г","ґ","д","е","є","ж","з","и","і","ї","й",
    "к","л","м","н","о","п","р","с","т","у","ф",
    "х","ц","ч","ш","щ","ь","ю","я",
]



# =========================
# Belarusian (practical typing)
# =========================
BY_LATIN_TO_CYR = {
    "#": "№",
    "a": "а",
    "b": "б",
    "v": "в",
    "w": "ў",
    "h": "г", "g": "г",
    "d": "д",
    "e": "е",
    "yo": "ё", "ö": "ё", "jo": "ё",
    "zh": "ж",
    "z": "з",
    "i": "і",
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
    "kh": "х", "x": "х",
    "c": "ц",
    "ch": "ч",
    "sh": "ш",
    "shh": "щ",
    '"': "ъ",
    "'": "ь",
    "y": "ы",
    "e'": "э", "je": "э", "ä": "э",
    "yu": "ю", "ju": "ю", "ü": "ю",
    "ya": "я", "ja": "я", "q": "я",
}
BY_CYR_TO_LAT = {
    "№": "#",
    "а": "a",
    "б": "b",
    "в": "v",
    "г": "h",
    "д": "d",
    "е": "e",
    "ё": "yo",
    "ж": "zh",
    "з": "z",
    "і": "i",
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
    "ў": "w",
    "ф": "f",
    "х": "kh",
    "ц": "c",
    "ч": "ch",
    "ш": "sh",
    "щ": "shh",
    "ъ": '"',
    "ы": "y",
    "ь": "'",
    "э": "je",
    "ю": "yu",
    "я": "ya",
}
BY_KEYS = [
    "№",
    "а","б","в","г","д","е","ё","ж","з","і","й",
    "к","л","м","н","о","п","р","с","т","у","ў","ф",
    "х","ц","ч","ш","щ","ъ","ы","ь","э","ю","я",
]


# =========================
# Bulgarian (practical typing)
# =========================
BG_LATIN_TO_CYR = {
    "#": "№",
    "a": "а",
    "b": "б",
    "v": "в", "w": "в",
    "g": "г",
    "d": "д",
    "e": "е",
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
    "sht": "щ", "shh": "щ",
    "y": "ъ",
    "'": "ь",
    "yu": "ю", "ju": "ю",
    "ya": "я", "ja": "я", "q": "я",
    "i`": "ѝ",
}
BG_CYR_TO_LAT = {
    "№": "#",
    "а": "a",
    "б": "b",
    "в": "v",
    "г": "g",
    "д": "d",
    "е": "e",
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
    "щ": "sht",
    "ъ": "y",
    "ь": "'",
    "ю": "yu",
    "я": "ya",
    "ѝ": "i`",
}
BG_KEYS = [
    "№",
    "а","б","в","г","д","е","ж","з","и","й",
    "к","л","м","н","о","п","р","с","т","у","ф",
    "х","ц","ч","ш","щ","ъ","ь","ю","я","ѝ",
]


# =========================
# Macedonian
# =========================
MK_LATIN_TO_CYR = {
    "#": "№",
    "a": "а","b": "б","v": "в",
    "g": "г","d": "д","gj": "ѓ",
    "e": "е","zh": "ж","z": "з","dz": "ѕ",
    "i": "и","j": "ј",
    "k": "к","kj": "ќ",
    "l": "л","lj": "љ",
    "m": "м","n": "н","nj": "њ",
    "o": "о","p": "п","r": "р","s": "с","t": "т","u": "у","f": "ф",
    "h": "х","x": "х",
    "c": "ц","ch": "ч",
    "dzh": "џ","sh": "ш",
}
MK_CYR_TO_LAT = {
    "№": "#",
    "а": "a","б": "b","в": "v",
    "г": "g","д": "d","ѓ": "gj",
    "е": "e","ж": "zh","з": "z","ѕ": "dz",
    "и": "i","ј": "j",
    "к": "k","ќ": "kj",
    "л": "l","љ": "lj",
    "м": "m","н": "n","њ": "nj",
    "о": "o","п": "p","р": "r","с": "s","т": "t","у": "u","ф": "f",
    "х": "h","ц": "c","ч": "ch","џ": "dzh","ш": "sh",
}
MK_KEYS = [
    "№",
    "а","б","в","г","д","ѓ","е","ж","з","ѕ","и","ј",
    "к","ќ","л","љ","м","н","њ","о","п","р","с","т","у","ф",
    "х","ц","ч","џ","ш",
]


# =========================
# Serbian (practical typing)
# =========================
# Notes:
# - љ (lj), њ (nj), џ (dzh), ђ (dj), ћ (tj), ј (j)
SR_LATIN_TO_CYR = {
    "#": "№",
    "a": "а",
    "b": "б",
    "v": "в",
    "g": "г",
    "d": "д",
    "dj": "ђ",
    "e": "е",
    "zh": "ж",
    "z": "з",
    "i": "и",
    "j": "ј",
    "k": "к",
    "l": "л",
    "lj": "љ",
    "m": "м",
    "n": "н",
    "nj": "њ",
    "o": "о",
    "p": "п",
    "r": "р",
    "s": "с",
    "t": "т",
    "tj": "ћ",
    "u": "у",
    "f": "ф",
    "h": "х", "x": "х",
    "c": "ц",
    "ch": "ч",
    "dzh": "џ",
    "sh": "ш",
}

SR_CYR_TO_LAT = {
    "№": "#",
    "а": "a",
    "б": "b",
    "в": "v",
    "г": "g",
    "д": "d",
    "ђ": "dj",
    "е": "e",
    "ж": "zh",
    "з": "z",
    "и": "i",
    "ј": "j",
    "к": "k",
    "л": "l",
    "љ": "lj",
    "м": "m",
    "н": "n",
    "њ": "nj",
    "о": "o",
    "п": "p",
    "р": "r",
    "с": "s",
    "т": "t",
    "ћ": "tj",
    "у": "u",
    "ф": "f",
    "х": "h",
    "ц": "c",
    "ч": "ch",
    "џ": "dzh",
    "ш": "sh",
}

SR_KEYS = [
    "№",
    "а","б","в","г","д","ђ","е","ж","з","и","ј",
    "к","л","љ","м","н","њ","о","п","р","с","т","ћ","у","ф",
    "х","ц","ч","џ","ш",
]


# =========================
# Montenegrin (practical typing)
# =========================
# Notes:
# - Same base as Serbian
# - Includes Ś/Ź sounds; Cyrillic is typically written as С́ and З́ (letter + combining acute)
#   We'll encode them as "с\u0301" and "з\u0301".
MN_S_ACUTE = "с\u0301"
MN_Z_ACUTE = "з\u0301"

MN_LATIN_TO_CYR = dict(SR_LATIN_TO_CYR)
MN_LATIN_TO_CYR.update({
    "sj": MN_S_ACUTE,
    "zj": MN_Z_ACUTE,
})

MN_CYR_TO_LAT = dict(SR_CYR_TO_LAT)
MN_CYR_TO_LAT.update({
    MN_S_ACUTE: "sj",
    MN_Z_ACUTE: "zj",
})

MN_KEYS = [
    "№",
    "а","б","в","г","д","ђ","е","ж","з", MN_Z_ACUTE, "и","ј",
    "к","л","љ","м","н","њ","о","п","р","с", MN_S_ACUTE, "т","ћ","у","ф",
    "х","ц","ч","џ","ш",
]


# -----------------------
# Turkic (Cyrillic) packs
# -----------------------

# Kazakh Cyrillic has: Ә Ғ Қ Ң Ө Ұ Ү Һ І (plus Russian letters)
KZ_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {
        # Common practical typing choices:
        "ae": "ә", "ä": "ә",
        "gh": "ғ",
        "q": "қ",              # note: q already maps to я in RU base; override for Kazakh
        "ng": "ң",
        "oe": "ө", "ö": "ө",
        "u'": "ұ",
        "ue": "ү", "ü": "ү",   # note: ü mapped to ю in RU base; override for Kazakh
        "hh": "һ",
        "ii": "і",             # keep i->и; ii->і
    }
)

KZ_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {
        "ә": "ä",
        "ғ": "gh",
        "қ": "q",
        "ң": "ng",
        "ө": "ö",
        "ұ": "u'",
        "ү": "ü",
        "һ": "hh",
        "і": "ii",
    }
)

KZ_KEYS = [
    "№",
    "а","ә","б","в","г","ғ","д","е","ё","ж","з","и","й",
    "к","қ","л","м","н","ң","о","ө","п","р","с","т","у","ұ","ү","ф","х","һ",
    "ц","ч","ш","щ","ъ","ы","ь","э","ю","я",
]

# Kyrgyz adds: Ң Ө Ү
KY_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {
        "ng": "ң",
        "oe": "ө", "ö": "ө",
        "ue": "ү", "ü": "ү",   # override ü from RU base
    }
)
KY_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {"ң": "ng", "ө": "ö", "ү": "ü"}
)
KY_KEYS = [
    "№",
    "а","б","в","г","д","е","ё","ж","з","и","й",
    "к","л","м","н","ң","о","ө","п","р","с","т","у","ү","ф","х",
    "ц","ч","ш","щ","ъ","ы","ь","э","ю","я",
]

# Tatar adds: Ә Ө Ү Ң Һ
TT_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {
        "ae": "ә", "ä": "ә",
        "oe": "ө", "ö": "ө",
        "ue": "ү", "ü": "ү",
        "ng": "ң",
        "hh": "һ",
    }
)
TT_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {"ә": "ä", "ө": "ö", "ү": "ü", "ң": "ng", "һ": "hh"}
)
TT_KEYS = [
    "№",
    "а","ә","б","в","г","д","е","ё","ж","з","и","й",
    "к","л","м","н","ң","о","ө","п","р","с","т","у","ү","ф","х","һ",
    "ц","ч","ш","щ","ъ","ы","ь","э","ю","я",
]

# Bashkir adds: Ә Ө Ү Ғ Ҡ Ң Һ Ҙ Ҫ
BA_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {
        "ae": "ә", "ä": "ә",
        "oe": "ө", "ö": "ө",
        "ue": "ү", "ü": "ү",
        "gh": "ғ",
        "q": "ҡ",          # override q
        "ng": "ң",
        "hh": "һ",
        "dz": "ҙ",
        "s'": "ҫ",
    }
)
BA_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {
        "ә": "ä", "ө": "ö", "ү": "ü",
        "ғ": "gh", "ҡ": "q", "ң": "ng", "һ": "hh",
        "ҙ": "dz", "ҫ": "s'",
    }
)
BA_KEYS = [
    "№",
    "а","ә","б","в","г","ғ","д","е","ё","ж","з","и","й",
    "к","ҡ","л","м","н","ң","о","ө","п","р","с","ҫ","т","у","ү","ф","х","һ","ҙ",
    "ц","ч","ш","щ","ъ","ы","ь","э","ю","я",
]

# Chuvash adds: Ӑ Ӗ Ҫ Ӳ
CV_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {
        "a'": "ӑ",
        "e'": "ӗ",
        "s'": "ҫ",
        "u'": "ӳ",
    }
)
CV_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {"ӑ": "a'", "ӗ": "e'", "ҫ": "s'", "ӳ": "u'"}
)
CV_KEYS = [
    "№",
    "а","ӑ","б","в","г","д","е","ё","ӗ","ж","з","и","й",
    "к","л","м","н","о","п","р","с","ҫ","т","у","ӳ","ф","х",
    "ц","ч","ш","щ","ъ","ы","ь","э","ю","я",
]

# Yakut / Sakha adds commonly: Ҕ Ҥ Ө Ү Һ І (also has long vowels etc; kept basic)
SA_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {
        "gh": "ҕ",
        "ng": "ҥ",
        "oe": "ө", "ö": "ө",
        "ue": "ү", "ü": "ү",
        "hh": "һ",
        "ii": "і",
    }
)
SA_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {"ҕ": "gh", "ҥ": "ng", "ө": "ö", "ү": "ü", "һ": "hh", "і": "ii"}
)
SA_KEYS = [
    "№",
    "а","б","в","г","ҕ","д","е","ё","ж","з","и","і","й",
    "к","л","м","н","ҥ","о","ө","п","р","с","т","у","ү","ф","х","һ",
    "ц","ч","ш","щ","ъ","ы","ь","э","ю","я",
]

# Tuvan adds: Ң Ө Ү
TY_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {"ng": "ң", "oe": "ө", "ö": "ө", "ue": "ү", "ü": "ү"}
)
TY_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {"ң": "ng", "ө": "ö", "ү": "ü"}
)
TY_KEYS = KY_KEYS[:]  # same extra set

# Southern Altai (Altai) often uses: Ӧ Ӱ Ҥ (and Russian letters)
ALT_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {"ng": "ҥ", "oe": "ӧ", "ö": "ӧ", "ue": "ӱ", "ü": "ӱ"}
)
ALT_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {"ҥ": "ng", "ӧ": "ö", "ӱ": "ü"}
)
ALT_KEYS = [
    "№",
    "а","б","в","г","д","е","ё","ж","з","и","й",
    "к","л","м","н","ҥ","о","ӧ","п","р","с","т","у","ӱ","ф","х",
    "ц","ч","ш","щ","ъ","ы","ь","э","ю","я",
]


# -----------------------
# Iranian (Cyrillic)
# -----------------------
# Tajik adds: ӣ ғ қ ӯ ҳ ҷ (and uses Russian-ish base letters)
TG_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {
        "gh": "ғ",
        "q": "қ",        # override q
        "u'": "ӯ",
        "hh": "ҳ",
        "i'": "ӣ",
        "dj": "ҷ",
    }
)
TG_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {"ғ": "gh", "қ": "q", "ӯ": "u'", "ҳ": "hh", "ӣ": "i'", "ҷ": "dj"}
)
TG_KEYS = [
    "№",
    "а","б","в","г","ғ","д","е","ё","ж","з","и","ӣ","й",
    "к","қ","л","м","н","о","п","р","с","т","у","ӯ","ф","х","ҳ",
    "ц","ч","ҷ","ш","щ","ъ","ы","ь","э","ю","я",
]


# -----------------------
# Mongolic (Cyrillic)
# -----------------------
# Mongolian Cyrillic has Ө Ү
MN_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {"oe": "ө", "ö": "ө", "ue": "ү", "ü": "ү"}
)
MN_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {"ө": "ö", "ү": "ü"}
)
MN_KEYS = KY_KEYS[:]  # same extra set


# -----------------------
# Uralic / Permic etc.
# -----------------------
# Komi uses Ӧ Ӵ and also І
KO_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {
        "oe": "ӧ", "ö": "ӧ",
        "i'": "і",
        "ch'": "ӵ",
    }
)
KO_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {"ӧ": "ö", "і": "i'", "ӵ": "ch'"}
)
KO_KEYS = [
    "№",
    "а","б","в","г","д","е","ё","ж","з","и","і","й",
    "к","л","м","н","о","ӧ","п","р","с","т","у","ф","х",
    "ц","ч","ӵ","ш","щ","ъ","ы","ь","э","ю","я",
]

# Udmurt uses Ӝ Ӟ Ӥ Ӧ Ӵ (kept practical)
UD_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {
        "dzh": "ӝ",
        "dz": "ӟ",
        "ii": "ӥ",        # keep i->и, ii->ӥ
        "oe": "ӧ", "ö": "ӧ",
        "ch'": "ӵ",
    }
)
UD_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {"ӝ": "dzh", "ӟ": "dz", "ӥ": "ii", "ӧ": "ö", "ӵ": "ch'"}
)
UD_KEYS = [
    "№",
    "а","б","в","г","д","е","ё","ж","ӝ","з","ӟ","и","ӥ","й",
    "к","л","м","н","о","ӧ","п","р","с","т","у","ф","х",
    "ц","ч","ӵ","ш","щ","ъ","ы","ь","э","ю","я",
]

# Mari (Meadow Mari) has ӓ ӧ ӱ ӹ (ӹ is tricky; we map "yy" to ӹ)
MR_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {
        "ae": "ӓ", "ä": "ӓ",
        "oe": "ӧ", "ö": "ӧ",
        "ue": "ӱ", "ü": "ӱ",
        "yy": "ӹ",
    }
)
MR_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {"ӓ": "ä", "ӧ": "ö", "ӱ": "ü", "ӹ": "yy"}
)
MR_KEYS = [
    "№",
    "а","ӓ","б","в","г","д","е","ё","ж","з","и","й",
    "к","л","м","н","о","ӧ","п","р","с","т","у","ӱ","ф","х",
    "ц","ч","ш","щ","ъ","ы","ӹ","ь","э","ю","я",
]


# -----------------------
# Caucasus / Siberia (selected)
# -----------------------
# Ossetian uses Ӕ ӕ
OS_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {"ae": "ӕ", "æ": "ӕ"}
)
OS_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {"ӕ": "æ", "Ӕ": "æ"}  # keypad uses uppercase anyway; keep simple
)
OS_KEYS = [
    "№",
    "а","ӕ","б","в","г","д","е","ё","ж","з","и","й",
    "к","л","м","н","о","п","р","с","т","у","ф","х",
    "ц","ч","ш","щ","ъ","ы","ь","э","ю","я",
]

# Buryat has Ү Ө Һ (common)
BU_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {"oe": "ө", "ö": "ө", "ue": "ү", "ü": "ү", "hh": "һ"}
)
BU_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {"ө": "ö", "ү": "ü", "һ": "hh"}
)
BU_KEYS = [
    "№",
    "а","б","в","г","д","е","ё","ж","з","и","й",
    "к","л","м","н","о","ө","п","р","с","т","у","ү","ф","х","һ",
    "ц","ч","ш","щ","ъ","ы","ь","э","ю","я",
]

# Evenki adds Ӈ ӈ (we type as ng)
EV_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {"ng": "ӈ"}
)
EV_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {"ӈ": "ng"}
)
EV_KEYS = [
    "№",
    "а","б","в","г","д","е","ё","ж","з","и","й",
    "к","л","м","н","ӈ","о","п","р","с","т","у","ф","х",
    "ц","ч","ш","щ","ъ","ы","ь","э","ю","я",
]

# Nenets can get very involved; keep a minimal “works for the key letter” pack: ӈ
NE_LATIN_TO_CYR = _merge_dict(
    _base_ru_like_latin_to_cyr(),
    {"ng": "ӈ"}
)
NE_CYR_TO_LAT = _merge_dict(
    _base_ru_like_cyr_to_lat(),
    {"ӈ": "ng"}
)
NE_KEYS = EV_KEYS[:]  # same extra letter


EXTRA_LANGUAGE_DATA = {
    "Russian": {"latin_to_cyr": RU_LATIN_TO_CYR, "cyr_to_lat": RU_CYR_TO_LAT, "keys": RU_KEYS},
    "Ukrainian": {"latin_to_cyr": UA_LATIN_TO_CYR, "cyr_to_lat": UA_CYR_TO_LAT, "keys": UA_KEYS},
    "Belarusian": {"latin_to_cyr": BY_LATIN_TO_CYR, "cyr_to_lat": BY_CYR_TO_LAT, "keys": BY_KEYS},
    "Bulgarian": {"latin_to_cyr": BG_LATIN_TO_CYR, "cyr_to_lat": BG_CYR_TO_LAT, "keys": BG_KEYS},
    "Macedonian": {"latin_to_cyr": MK_LATIN_TO_CYR, "cyr_to_lat": MK_CYR_TO_LAT, "keys": MK_KEYS},
    "Serbian": {"latin_to_cyr": SR_LATIN_TO_CYR, "cyr_to_lat": SR_CYR_TO_LAT, "keys": SR_KEYS},
    "Montenegrin": {"latin_to_cyr": MN_LATIN_TO_CYR, "cyr_to_lat": MN_CYR_TO_LAT, "keys": MN_KEYS},
    "Kazakh": {"latin_to_cyr": KZ_LATIN_TO_CYR, "cyr_to_lat": KZ_CYR_TO_LAT, "keys": KZ_KEYS},
    "Kyrgyz": {"latin_to_cyr": KY_LATIN_TO_CYR, "cyr_to_lat": KY_CYR_TO_LAT, "keys": KY_KEYS},
    "Tatar": {"latin_to_cyr": TT_LATIN_TO_CYR, "cyr_to_lat": TT_CYR_TO_LAT, "keys": TT_KEYS},
    "Bashkir": {"latin_to_cyr": BA_LATIN_TO_CYR, "cyr_to_lat": BA_CYR_TO_LAT, "keys": BA_KEYS},
    "Chuvash": {"latin_to_cyr": CV_LATIN_TO_CYR, "cyr_to_lat": CV_CYR_TO_LAT, "keys": CV_KEYS},
    "Yakut (Sakha)": {"latin_to_cyr": SA_LATIN_TO_CYR, "cyr_to_lat": SA_CYR_TO_LAT, "keys": SA_KEYS},
    "Tuvan": {"latin_to_cyr": TY_LATIN_TO_CYR, "cyr_to_lat": TY_CYR_TO_LAT, "keys": TY_KEYS},
    "Altai": {"latin_to_cyr": ALT_LATIN_TO_CYR, "cyr_to_lat": ALT_CYR_TO_LAT, "keys": ALT_KEYS},
    "Tajik": {"latin_to_cyr": TG_LATIN_TO_CYR, "cyr_to_lat": TG_CYR_TO_LAT, "keys": TG_KEYS},
    "Mongolian": {"latin_to_cyr": MN_LATIN_TO_CYR, "cyr_to_lat": MN_CYR_TO_LAT, "keys": MN_KEYS},
    "Komi": {"latin_to_cyr": KO_LATIN_TO_CYR, "cyr_to_lat": KO_CYR_TO_LAT, "keys": KO_KEYS},
    "Udmurt": {"latin_to_cyr": UD_LATIN_TO_CYR, "cyr_to_lat": UD_CYR_TO_LAT, "keys": UD_KEYS},
    "Mari": {"latin_to_cyr": MR_LATIN_TO_CYR, "cyr_to_lat": MR_CYR_TO_LAT, "keys": MR_KEYS},
    "Ossetian": {"latin_to_cyr": OS_LATIN_TO_CYR, "cyr_to_lat": OS_CYR_TO_LAT, "keys": OS_KEYS},
    "Buryat": {"latin_to_cyr": BU_LATIN_TO_CYR, "cyr_to_lat": BU_CYR_TO_LAT, "keys": BU_KEYS},
    "Evenki": {"latin_to_cyr": EV_LATIN_TO_CYR, "cyr_to_lat": EV_CYR_TO_LAT, "keys": EV_KEYS},
    "Nenets": {"latin_to_cyr": NE_LATIN_TO_CYR, "cyr_to_lat": NE_CYR_TO_LAT, "keys": NE_KEYS},
}

"""مولّد تلقائياً — مكتبة jsonstreams لـ APL.

مكتبة jsonstreams للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonstreams، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONSTREAMS_FUNCS = {
    "جسونستريمس_JSON_ستريمس_خطأ": "jsonstreams.JSONStreamsError",
    "جسونستريمس_أساس_وريتير": "jsonstreams.BaseWriter",
    "جسونستريمس_أساس_وريتير_اكتب_كل": "jsonstreams.BaseWriter.write_all",
    "جسونستريمس_أساس_وريتير_راو_اكتب": "jsonstreams.BaseWriter.raw_write",
    "جسونستريمس_أساس_وريتير_ضبط_فاصلة": "jsonstreams.BaseWriter.set_comma",
    "جسونستريمس_اري": "jsonstreams.Array",
    "جسونستريمس_اري_أغلق": "jsonstreams.Array.close",
    "جسونستريمس_اري_اكتب": "jsonstreams.Array.write",
    "جسونستريمس_اري_سوباري": "jsonstreams.Array.subarray",
    "جسونستريمس_اري_سوبوبجيكت": "jsonstreams.Array.subobject",
    "جسونستريمس_اري_وريتير": "jsonstreams.ArrayWriter",
    "جسونستريمس_اري_يتيروريت": "jsonstreams.Array.iterwrite",
    "جسونستريمس_افتح": "jsonstreams.Open",
    "جسونستريمس_افتح_أغلق": "jsonstreams.Open.close",
    "جسونستريمس_افتح_اكتب": "jsonstreams.Open.write",
    "جسونستريمس_تدفق": "jsonstreams.Stream",
    "جسونستريمس_تدفق_أغلق": "jsonstreams.Stream.close",
    "جسونستريمس_تدفق_اكتب": "jsonstreams.Stream.write",
    "جسونستريمس_تدفق_كلوسيد_خطأ": "jsonstreams.StreamClosedError",
    "جسونستريمس_تدفق_يتيروريت": "jsonstreams.Stream.iterwrite",
    "جسونستريمس_موديفي_ورونج_تدفق_خطأ": "jsonstreams.ModifyWrongStreamError",
    "جسونستريمس_نوع": "jsonstreams.Type",
    "جسونستريمس_وبجيكت": "jsonstreams.Object",
    "جسونستريمس_وبجيكت_أغلق": "jsonstreams.Object.close",
    "جسونستريمس_وبجيكت_اكتب": "jsonstreams.Object.write",
    "جسونستريمس_وبجيكت_سوباري": "jsonstreams.Object.subarray",
    "جسونستريمس_وبجيكت_سوبوبجيكت": "jsonstreams.Object.subobject",
    "جسونستريمس_وبجيكت_وريتير": "jsonstreams.ObjectWriter",
    "جسونستريمس_وبجيكت_وريتير_اكتب_مفتاح": "jsonstreams.ObjectWriter.write_key",
    "جسونستريمس_وبجيكت_يتيروريت": "jsonstreams.Object.iterwrite",
    "جسونستريمس_ينفاليد_نوع_خطأ": "jsonstreams.InvalidTypeError",
}

JSONSTREAMS_CONSTS = {
}

IMPORT_MODULES = ['jsonstreams']
IMPORT_CHECK = r"(?<![\w.])(?:jsonstreams)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONSTREAMS_HELP = [
    "# jsonstreams - مكتبة jsonstreams للغة APL",
]

_JSONSTREAMS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonstreams_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONSTREAMS_CONSTS:
        return JSONSTREAMS_CONSTS[word]
    if word in JSONSTREAMS_FUNCS:
        return JSONSTREAMS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONSTREAMS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONSTREAMS_TOKEN.sub(_jsonstreams_replace, text)

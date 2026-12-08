"""مولّد تلقائياً — مكتبة ndtiler لـ APL.

مكتبة ndtiler للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ndtiler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NDTILER_FUNCS = {
    "ندتيلير_تيل_ند": "ndtiler.tile_nd",
    "ندتيلير_جلب_تيل_عدد": "ndtiler.get_tile_count",
    "ندتيلير_جلب_ستريد": "ndtiler.get_stride",
    "ندتيلير_جلب_وفيرفلو": "ndtiler.get_overflow",
    "ندتيلير_جلب_وفيرلاب_فروم_ستريد": "ndtiler.get_overlap_from_stride",
    "ندتيلير_ديناميك_تيل_ند": "ndtiler.dynamic_tile_nd",
}

NDTILER_CONSTS = {
}

IMPORT_MODULES = ['ndtiler']
IMPORT_CHECK = r"(?<![\w.])(?:ndtiler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NDTILER_HELP = [
    "# ndtiler - مكتبة ndtiler للغة APL",
]

_NDTILER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ndtiler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NDTILER_CONSTS:
        return NDTILER_CONSTS[word]
    if word in NDTILER_FUNCS:
        return NDTILER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NDTILER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NDTILER_TOKEN.sub(_ndtiler_replace, text)

"""مولّد تلقائياً — مكتبة missingno لـ APL.

مكتبة missingno للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية missingno، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MISSINGNO_FUNCS = {
    "ميسينجنو_ميسينجنو_بار": "missingno.missingno.bar",
    "ميسينجنو_ميسينجنو_ديندروجرام": "missingno.missingno.dendrogram",
    "ميسينجنو_ميسينجنو_ماتريكس": "missingno.missingno.matrix",
    "ميسينجنو_ميسينجنو_هيتماب": "missingno.missingno.heatmap",
    "ميسينجنو_وتيلس_نوليتي_رتّب": "missingno.utils.nullity_sort",
    "ميسينجنو_وتيلس_نوليتي_صفّي": "missingno.utils.nullity_filter",
}

MISSINGNO_CONSTS = {
}

IMPORT_MODULES = ['missingno', 'missingno.missingno', 'missingno.utils']
IMPORT_CHECK = r"(?<![\w.])(?:missingno)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MISSINGNO_HELP = [
    "# missingno - مكتبة missingno للغة APL",
]

_MISSINGNO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _missingno_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MISSINGNO_CONSTS:
        return MISSINGNO_CONSTS[word]
    if word in MISSINGNO_FUNCS:
        return MISSINGNO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MISSINGNO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MISSINGNO_TOKEN.sub(_missingno_replace, text)

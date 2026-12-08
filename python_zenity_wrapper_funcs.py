"""مولّد تلقائياً — مكتبة python_zenity_wrapper لـ APL.

مكتبة demo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية demo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_ZENITY_WRAPPER_FUNCS = {
    "ديمو_جلب_ديمو_ديسكريبتيون": "demo.get_demo_description",
    "ديمو_جلب_ديمو_فيليس": "demo.get_demo_files",
    "ديمو_شغّل_ديمو": "demo.run_demo",
    "ديمو_فورمات_ديمو_اسم": "demo.format_demo_name",
    "ديمو_مين": "demo.main",
}

PYTHON_ZENITY_WRAPPER_CONSTS = {
}

IMPORT_MODULES = ['demo']
IMPORT_CHECK = r"(?<![\w.])(?:demo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_ZENITY_WRAPPER_HELP = [
    "# python_zenity_wrapper - مكتبة demo للغة APL",
]

_PYTHON_ZENITY_WRAPPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_zenity_wrapper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_ZENITY_WRAPPER_CONSTS:
        return PYTHON_ZENITY_WRAPPER_CONSTS[word]
    if word in PYTHON_ZENITY_WRAPPER_FUNCS:
        return PYTHON_ZENITY_WRAPPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_ZENITY_WRAPPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_ZENITY_WRAPPER_TOKEN.sub(_python_zenity_wrapper_replace, text)

"""مولّد تلقائياً — مكتبة django_defender لـ APL.

مكتبة defender للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية defender، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_DEFENDER_FUNCS = {
    "ديفيندير_ابس_ديفيندير_اب_إعداد": "defender.apps.DefenderAppConfig",
    "ديفيندير_سيجنالس_بلوك_سيجنال": "defender.signals.BlockSignal",
    "ديفيندير_سيجنالس_سيند_وسيرنام_بلوك_سيجنال": "defender.signals.send_username_block_signal",
    "ديفيندير_سيجنالس_سيند_وسيرنام_ونبلوك_سيجنال": "defender.signals.send_username_unblock_signal",
    "ديفيندير_سيجنالس_سيند_يب_بلوك_سيجنال": "defender.signals.send_ip_block_signal",
    "ديفيندير_سيجنالس_سيند_يب_ونبلوك_سيجنال": "defender.signals.send_ip_unblock_signal",
    "ديفيندير_ميجراتيونس_0001_ينيتيال_ميجراتيون": "defender.migrations.0001_initial.Migration",
}

DJANGO_DEFENDER_CONSTS = {
}

IMPORT_MODULES = ['defender', 'defender.apps', 'defender.migrations.0001_initial', 'defender.signals']
IMPORT_CHECK = r"(?<![\w.])(?:defender)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_DEFENDER_HELP = [
    "# django_defender - مكتبة defender للغة APL",
]

_DJANGO_DEFENDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_defender_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_DEFENDER_CONSTS:
        return DJANGO_DEFENDER_CONSTS[word]
    if word in DJANGO_DEFENDER_FUNCS:
        return DJANGO_DEFENDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_DEFENDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_DEFENDER_TOKEN.sub(_django_defender_replace, text)

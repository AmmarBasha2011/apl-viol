"""مولّد تلقائياً — مكتبة viol لـ APL.

مكتبة viol للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية viol، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VIOL_FUNCS = {
    "فيول_سيرفير_سيرفير": "viol.server.Server",
    "فيول_كور_كومبونينت_أساس": "viol.core.ComponentBase",
    "فيول_كور_كومبونينت_أساس_ريندير": "viol.core.ComponentBase.render",
    "فيول_كور_كومبونينت_قائمة": "viol.core.ComponentList",
    "فيول_كور_كومبونينت_قائمة_ريندير": "viol.core.ComponentList.render",
    "فيول_كور_كومبونينت_قائمة_فروم_تيمبلات": "viol.core.ComponentList.from_template",
    "فيول_كور_ونوراب": "viol.core.unwrap",
    "فيول_كور_يفينت": "viol.core.Event",
    "فيول_كور_يفينت_ريندير": "viol.core.Event.render",
    "فيول_كومبونينتس_بوتون_بوتون": "viol.components.button.Button",
    "فيول_كومبونينتس_بوتون_بوتون_ريندير": "viol.components.button.Button.render",
    "فيول_كومبونينتس_نافبار_ناف_عناصر": "viol.components.navbar.nav_items",
    "فيول_كومبونينتس_نافبار_ناف_عنصر": "viol.components.navbar.NavItem",
    "فيول_كومبونينتس_نافبار_ناف_عنصر_ريندير": "viol.components.navbar.NavItem.render",
    "فيول_كومبونينتس_نافبار_نافبار": "viol.components.navbar.Navbar",
    "فيول_كومبونينتس_نافبار_نافبار_براند": "viol.components.navbar.NavbarBrand",
    "فيول_كومبونينتس_نافبار_نافبار_براند_ريندير": "viol.components.navbar.NavbarBrand.render",
    "فيول_كومبونينتس_نافبار_نافبار_ريندير": "viol.components.navbar.Navbar.render",
}

VIOL_CONSTS = {
}

IMPORT_MODULES = ['viol', 'viol.components.button', 'viol.components.navbar', 'viol.core', 'viol.server']
IMPORT_CHECK = r"(?<![\w.])(?:viol)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VIOL_HELP = [
    "# viol - مكتبة viol للغة APL",
]

_VIOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _viol_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VIOL_CONSTS:
        return VIOL_CONSTS[word]
    if word in VIOL_FUNCS:
        return VIOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VIOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VIOL_TOKEN.sub(_viol_replace, text)

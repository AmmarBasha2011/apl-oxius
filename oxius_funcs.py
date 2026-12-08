"""مولّد تلقائياً — مكتبة oxius لـ APL.

مكتبة oxius للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oxius، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OXIUS_FUNCS = {
    "وكسيوس_ذاكرة_مؤقتة_وكسيوس_ذاكرة_مؤقتة": "oxius.cache.oxiusCache",
    "وكسيوس_ذاكرة_مؤقتة_وكسيوس_ذاكرة_مؤقتة_أغلق": "oxius.cache.oxiusCache.close",
    "وكسيوس_ذاكرة_مؤقتة_وكسيوس_ذاكرة_مؤقتة_احذف": "oxius.cache.oxiusCache.delete",
    "وكسيوس_ذاكرة_مؤقتة_وكسيوس_ذاكرة_مؤقتة_امسح": "oxius.cache.oxiusCache.clear",
    "وكسيوس_ذاكرة_مؤقتة_وكسيوس_ذاكرة_مؤقتة_جلب": "oxius.cache.oxiusCache.get",
    "وكسيوس_ذاكرة_مؤقتة_وكسيوس_ذاكرة_مؤقتة_ضبط": "oxius.cache.oxiusCache.set",
    "وكسيوس_ذاكرة_مؤقتة_وكسيوس_ذاكرة_مؤقتة_كلينوب": "oxius.cache.oxiusCache.cleanup",
    "وكسيوس_ريسبونس_ريسبونس": "oxius.response.Response",
    "وكسيوس_ريسبونس_ريسبونس_جسون": "oxius.response.Response.json",
    "وكسيوس_ريسبونس_ريسبونس_نص": "oxius.response.Response.text",
    "وكسيوس_كلينت_كلينت_سيسيون": "oxius.client.ClientSession",
    "وكسيوس_كلينت_كلينت_سيسيون_أغلق": "oxius.client.ClientSession.close",
    "وكسيوس_كلينت_كلينت_سيسيون_احذف": "oxius.client.ClientSession.delete",
    "وكسيوس_كلينت_كلينت_سيسيون_بوت": "oxius.client.ClientSession.put",
    "وكسيوس_كلينت_كلينت_سيسيون_بوست": "oxius.client.ClientSession.post",
    "وكسيوس_كلينت_كلينت_سيسيون_جلب": "oxius.client.ClientSession.get",
    "وكسيوس_كلينت_كلينت_سيسيون_خيارات": "oxius.client.ClientSession.options",
    "وكسيوس_كلينت_كلينت_سيسيون_رأس": "oxius.client.ClientSession.head",
    "وكسيوس_كلينت_كلينت_سيسيون_ريكويست": "oxius.client.ClientSession.request",
    "وكسيوس_وتيلس_بويلد_هيديرس": "oxius.utils.build_headers",
    "وكسيوس_يكسيبتيونس_HTTP_استثناء": "oxius.exceptions.HTTPException",
    "وكسيوس_يكسيبتيونس_ديكود_استثناء": "oxius.exceptions.DecodeException",
    "وكسيوس_يكسيبتيونس_كونيكتيون_استثناء": "oxius.exceptions.ConnectionException",
    "وكسيوس_يكسيبتيونس_مهلة_استثناء": "oxius.exceptions.TimeoutException",
    "وكسيوس_يكسيبتيونس_وكسيوس_استثناء": "oxius.exceptions.oxiusException",
}

OXIUS_CONSTS = {
}

IMPORT_MODULES = ['oxius', 'oxius.cache', 'oxius.client', 'oxius.exceptions', 'oxius.response', 'oxius.utils']
IMPORT_CHECK = r"(?<![\w.])(?:oxius)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OXIUS_HELP = [
    "# oxius - مكتبة oxius للغة APL",
]

_OXIUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oxius_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OXIUS_CONSTS:
        return OXIUS_CONSTS[word]
    if word in OXIUS_FUNCS:
        return OXIUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OXIUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OXIUS_TOKEN.sub(_oxius_replace, text)

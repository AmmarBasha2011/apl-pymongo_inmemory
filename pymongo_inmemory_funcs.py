"""مولّد تلقائياً — مكتبة pymongo_inmemory لـ APL.

مكتبة pymongo_inmemory للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymongo_inmemory، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMONGO_INMEMORY_FUNCS = {
    "بيمونجو_ينميموري_دونلودير_دونلود": "pymongo_inmemory.downloader.download",
    "بيمونجو_ينميموري_دونلودير_كانت_دونلود": "pymongo_inmemory.downloader.CantDownload",
    "بيمونجو_ينميموري_دونلودير_وبيراتينج_سيستيم_نوت_فاوند": "pymongo_inmemory.downloader.OperatingSystemNotFound",
    "بيمونجو_ينميموري_دونلودير_ينفاليد_دونلوديد_ملف": "pymongo_inmemory.downloader.InvalidDownloadedFile",
    "بيمونجو_ينميموري_كونتيكست_كونتيكست": "pymongo_inmemory.context.Context",
    "بيمونجو_ينميموري_كونتيكست_كونف": "pymongo_inmemory.context.conf",
    "بيمونجو_ينميموري_كونتيكست_وبيراتينج_سيستيم_نوت_فاوند": "pymongo_inmemory.context.OperatingSystemNotFound",
    "بيمونجو_ينميموري_مونجود_كلين_قبل_كيل": "pymongo_inmemory.mongod.clean_before_kill",
    "بيمونجو_ينميموري_مونجود_كلينوب": "pymongo_inmemory.mongod.cleanup",
    "بيمونجو_ينميموري_مونجود_مونجود": "pymongo_inmemory.mongod.Mongod",
    "بيمونجو_ينميموري_مونجود_مونجود_إعداد": "pymongo_inmemory.mongod.MongodConfig",
    "بيمونجو_ينميموري_مونجود_مونجود_إيقاف": "pymongo_inmemory.mongod.Mongod.stop",
    "بيمونجو_ينميموري_مونجود_مونجود_بدء": "pymongo_inmemory.mongod.Mongod.start",
    "بيمونجو_ينميموري_مونجود_مونجود_لوجس": "pymongo_inmemory.mongod.Mongod.logs",
    "بيمونجو_ينميموري_مونجود_مونجود_مونجودومب": "pymongo_inmemory.mongod.Mongod.mongodump",
}

PYMONGO_INMEMORY_CONSTS = {
    "بيمونجو_ينميموري_كونتيكست_CACHE_فولدير": "pymongo_inmemory.context.CACHE_FOLDER",
}

IMPORT_MODULES = ['pymongo_inmemory', 'pymongo_inmemory.context', 'pymongo_inmemory.downloader', 'pymongo_inmemory.mongod']
IMPORT_CHECK = r"(?<![\w.])(?:pymongo_inmemory)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMONGO_INMEMORY_HELP = [
    "# pymongo_inmemory - مكتبة pymongo_inmemory للغة APL",
]

_PYMONGO_INMEMORY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymongo_inmemory_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMONGO_INMEMORY_CONSTS:
        return PYMONGO_INMEMORY_CONSTS[word]
    if word in PYMONGO_INMEMORY_FUNCS:
        return PYMONGO_INMEMORY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMONGO_INMEMORY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMONGO_INMEMORY_TOKEN.sub(_pymongo_inmemory_replace, text)

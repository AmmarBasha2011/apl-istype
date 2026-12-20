"""مولّد تلقائياً — مكتبة istype لـ APL.

مكتبة istype للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية istype، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ISTYPE_FUNCS = {
    "أي_ستايب_طابق": "istype.match",
    "أي_ستايب_ينتيرنال_أي_سوبكلاس_تشيك": "istype.internal.any.subclass_check",
    "أي_ستايب_ينتيرنال_أي_ينستانك_تشيك": "istype.internal.any.instance_check",
    "أي_ستايب_ينتيرنال_تيبيفار_نوع_فار_معلومات": "istype.internal.typevar.TypeVarInfo",
    "أي_ستايب_ينتيرنال_تيبيفار_نوع_فار_معلومات_حدّث_نوع": "istype.internal.typevar.TypeVarInfo.update_type",
    "أي_ستايب_ينتيرنال_تيبيفار_ينستانك_تشيك": "istype.internal.typevar.instance_check",
    "أي_ستايب_ينتيرنال_جينيريك_الياس_اتحاد_ينستانك_تشيك": "istype.internal.generic_alias.union_instance_check",
    "أي_ستايب_ينتيرنال_جينيريك_الياس_صف_ينستانك_تشيك": "istype.internal.generic_alias.tuple_instance_check",
    "أي_ستايب_ينتيرنال_جينيريك_الياس_كلاس_فار_ينستانك_تشيك": "istype.internal.generic_alias.class_var_instance_check",
    "أي_ستايب_ينتيرنال_جينيريك_الياس_كوليكتيونس_ينستانك_تشيك": "istype.internal.generic_alias.collections_instance_check",
    "أي_ستايب_ينتيرنال_جينيريك_الياس_مابينج_ينستانك_تشيك": "istype.internal.generic_alias.mapping_instance_check",
    "أي_ستايب_ينتيرنال_جينيريك_الياس_نوع_ينستانك_تشيك": "istype.internal.generic_alias.type_instance_check",
    "أي_ستايب_ينتيرنال_صف_ينستانك_تشيك": "istype.internal.tuple.instance_check",
    "أي_ستايب_ينتيرنال_كومون_راوتير": "istype.internal.common.Router",
    "أي_ستايب_ينتيرنال_كومون_راوتير_جلب": "istype.internal.common.Router.get",
    "أي_ستايب_ينتيرنال_كومون_راوتير_راوت": "istype.internal.common.Router.route",
    "أي_ستايب_ينتيرنال_كومون_طابق_كونتيكست": "istype.internal.common.MatchContext",
    "أي_ستايب_ينتيرنال_كومون_طابق_كونتيكست_ثين_استدعاء": "istype.internal.common.MatchContext.then_call",
    "أي_ستايب_ينتيرنال_كومون_طابق_كونتيكست_كورينت_استدعاء": "istype.internal.common.MatchContext.current_call",
    "أي_ستايب_ينتيرنال_كومون_نوع_ماتشير": "istype.internal.common.TypeMatcher",
    "أي_ستايب_ينتيرنال_كومون_نوع_ماتشير_بيثون_سوبكلاستشيك": "istype.internal.common.TypeMatcher.python_subclasscheck",
    "أي_ستايب_ينتيرنال_كومون_نوع_ماتشير_بيثون_ينستانسيتشيك": "istype.internal.common.TypeMatcher.python_instancecheck",
    "أي_ستايب_ينتيرنال_كومون_نوع_ماتشير_هوك_سوبكلاس_تشيك": "istype.internal.common.TypeMatcher.hook_subclass_check",
    "أي_ستايب_ينتيرنال_كومون_نوع_ماتشير_هوك_ينستانك_تشيك": "istype.internal.common.TypeMatcher.hook_instance_check",
    "أي_ستايب_ينتيرنال_كومون_نوع_ماتشير_يسوبكلاس": "istype.internal.common.TypeMatcher.issubclass",
    "أي_ستايب_ينتيرنال_كومون_نوع_ماتشير_يسينستانك": "istype.internal.common.TypeMatcher.isinstance",
}

ISTYPE_CONSTS = {
}

IMPORT_MODULES = ['istype', 'istype.internal.any', 'istype.internal.common', 'istype.internal.generic_alias', 'istype.internal.tuple', 'istype.internal.typevar']
IMPORT_CHECK = r"(?<![\w.])(?:istype)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ISTYPE_HELP = [
    "# istype - مكتبة istype للغة APL",
]

_ISTYPE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _istype_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ISTYPE_CONSTS:
        return ISTYPE_CONSTS[word]
    if word in ISTYPE_FUNCS:
        return ISTYPE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ISTYPE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ISTYPE_TOKEN.sub(_istype_replace, text)

"""مولّد تلقائياً — مكتبة linkhub لـ APL.

مكتبة linkhub للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية linkhub، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LINKHUB_FUNCS = {
    "لينخوب_اوث_URL": "linkhub.authURL",
    "لينخوب_جلب_بارتنير_URL": "linkhub.getPartnerURL",
    "لينخوب_جلب_بارتنير_بالانك": "linkhub.getPartnerBalance",
    "لينخوب_جلب_بالانك": "linkhub.getBalance",
    "لينخوب_جلب_وقت": "linkhub.getTime",
    "لينخوب_جينيرات_توكين": "linkhub.generateToken",
    "لينخوب_لينخوب_توكين": "linkhub.linkhub.Token",
    "لينخوب_لينخوب_توكين_بارتنير_بالانك": "linkhub.linkhub.Token.partnerBalance",
    "لينخوب_لينخوب_توكين_بالانك": "linkhub.linkhub.Token.balance",
    "لينخوب_لينخوب_توكين_جلب": "linkhub.linkhub.Token.get",
    "لينخوب_لينخوب_توكين_جلب_بارتنير_URL": "linkhub.linkhub.Token.getPartnerURL",
    "لينخوب_لينخوب_توكين_جلب_وقت": "linkhub.linkhub.Token.getTime",
    "لينخوب_لينخوب_توكين_سيرفيك_URL": "linkhub.linkhub.Token.serviceURL",
    "لينخوب_لينخوب_سينجليتون": "linkhub.linkhub.Singleton",
    "لينخوب_لينخوب_لينخوب_استثناء": "linkhub.linkhub.LinkhubException",
    "لينخوب_لينخوب_وتيلس": "linkhub.linkhub.Utils",
    "لينخوب_لينخوب_وتيلس_ب_64_شا_256": "linkhub.linkhub.Utils.b64_sha256",
    "لينخوب_لينخوب_وتيلس_ب_64_هماك_شا_256": "linkhub.linkhub.Utils.b64_hmac_sha256",
    "لينخوب_لينخوب_وتيلس_جسون_2_وبج": "linkhub.linkhub.Utils.json2obj",
}

LINKHUB_CONSTS = {
}

IMPORT_MODULES = ['linkhub', 'linkhub.linkhub']
IMPORT_CHECK = r"(?<![\w.])(?:linkhub)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LINKHUB_HELP = [
    "# linkhub - مكتبة linkhub للغة APL",
]

_LINKHUB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _linkhub_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LINKHUB_CONSTS:
        return LINKHUB_CONSTS[word]
    if word in LINKHUB_FUNCS:
        return LINKHUB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LINKHUB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LINKHUB_TOKEN.sub(_linkhub_replace, text)

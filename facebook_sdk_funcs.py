"""مولّد تلقائياً — مكتبة facebook_sdk لـ APL.

مكتبة facebook للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية facebook، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FACEBOOK_SDK_FUNCS = {
    "فاسيبوك_بارس_سيجنيد_ريكويست": "facebook.parse_signed_request",
    "فاسيبوك_جراف_API": "facebook.GraphAPI",
    "فاسيبوك_جراف_API_احذف_ريكويست": "facebook.GraphAPI.delete_request",
    "فاسيبوك_جراف_API_احذف_وبجيكت": "facebook.GraphAPI.delete_object",
    "فاسيبوك_جراف_API_بوت_فوتو": "facebook.GraphAPI.put_photo",
    "فاسيبوك_جراف_API_بوت_كومينت": "facebook.GraphAPI.put_comment",
    "فاسيبوك_جراف_API_بوت_ليك": "facebook.GraphAPI.put_like",
    "فاسيبوك_جراف_API_بوت_وبجيكت": "facebook.GraphAPI.put_object",
    "فاسيبوك_جراف_API_جلب_اب_اكسيس_توكين": "facebook.GraphAPI.get_app_access_token",
    "فاسيبوك_جراف_API_جلب_اكسيس_توكين_فروم_كود": "facebook.GraphAPI.get_access_token_from_code",
    "فاسيبوك_جراف_API_جلب_اوث_ورل": "facebook.GraphAPI.get_auth_url",
    "فاسيبوك_جراف_API_جلب_بيرميسيونس": "facebook.GraphAPI.get_permissions",
    "فاسيبوك_جراف_API_جلب_فيرسيون": "facebook.GraphAPI.get_version",
    "فاسيبوك_جراف_API_جلب_كل_كونيكتيونس": "facebook.GraphAPI.get_all_connections",
    "فاسيبوك_جراف_API_جلب_كونيكتيونس": "facebook.GraphAPI.get_connections",
    "فاسيبوك_جراف_API_جلب_وبجيكت": "facebook.GraphAPI.get_object",
    "فاسيبوك_جراف_API_جلب_وبجيكتس": "facebook.GraphAPI.get_objects",
    "فاسيبوك_جراف_API_خطأ": "facebook.GraphAPIError",
    "فاسيبوك_جراف_API_ديبوج_اكسيس_توكين": "facebook.GraphAPI.debug_access_token",
    "فاسيبوك_جراف_API_ريكويست": "facebook.GraphAPI.request",
    "فاسيبوك_جراف_API_سيرتش": "facebook.GraphAPI.search",
    "فاسيبوك_جراف_API_مدّد_اكسيس_توكين": "facebook.GraphAPI.extend_access_token",
    "فاسيبوك_جلب_وسير_فروم_كوكي": "facebook.get_user_from_cookie",
}

FACEBOOK_SDK_CONSTS = {
    "فاسيبوك_فاسيبوك_GRAPH_URL": "facebook.FACEBOOK_GRAPH_URL",
    "فاسيبوك_فاسيبوك_OAUTH_ديالوج_PATH": "facebook.FACEBOOK_OAUTH_DIALOG_PATH",
    "فاسيبوك_فاسيبوك_WWW_URL": "facebook.FACEBOOK_WWW_URL",
}

IMPORT_MODULES = ['facebook']
IMPORT_CHECK = r"(?<![\w.])(?:facebook)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FACEBOOK_SDK_HELP = [
    "# facebook_sdk - مكتبة facebook للغة APL",
]

_FACEBOOK_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _facebook_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FACEBOOK_SDK_CONSTS:
        return FACEBOOK_SDK_CONSTS[word]
    if word in FACEBOOK_SDK_FUNCS:
        return FACEBOOK_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FACEBOOK_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FACEBOOK_SDK_TOKEN.sub(_facebook_sdk_replace, text)

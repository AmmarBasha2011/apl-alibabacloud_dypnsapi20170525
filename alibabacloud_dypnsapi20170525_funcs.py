"""مولّد تلقائياً — مكتبة alibabacloud_dypnsapi20170525 لـ APL.

مكتبة alibabacloud_dypnsapi20170525 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية alibabacloud_dypnsapi20170525، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALIBABACLOUD_DYPNSAPI20170525_FUNCS = {
    "مكتبة_كلينت_كلينت": "alibabacloud_dypnsapi20170525.client.Client",
    "مكتبة_كلينت_كلينت_إنشاء_ستشيم_إعداد": "alibabacloud_dypnsapi20170525.client.Client.create_scheme_config",
    "مكتبة_كلينت_كلينت_إنشاء_ستشيم_إعداد_اسينك": "alibabacloud_dypnsapi20170525.client.Client.create_scheme_config_async",
    "مكتبة_كلينت_كلينت_إنشاء_ستشيم_إعداد_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.create_scheme_config_with_options",
    "مكتبة_كلينت_كلينت_إنشاء_ستشيم_إعداد_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.create_scheme_config_with_options_async",
    "مكتبة_كلينت_كلينت_إنشاء_فيريفي_ستشيم": "alibabacloud_dypnsapi20170525.client.Client.create_verify_scheme",
    "مكتبة_كلينت_كلينت_إنشاء_فيريفي_ستشيم_اسينك": "alibabacloud_dypnsapi20170525.client.Client.create_verify_scheme_async",
    "مكتبة_كلينت_كلينت_إنشاء_فيريفي_ستشيم_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.create_verify_scheme_with_options",
    "مكتبة_كلينت_كلينت_إنشاء_فيريفي_ستشيم_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.create_verify_scheme_with_options_async",
    "مكتبة_كلينت_كلينت_احذف_فيريفي_ستشيم": "alibabacloud_dypnsapi20170525.client.Client.delete_verify_scheme",
    "مكتبة_كلينت_كلينت_احذف_فيريفي_ستشيم_اسينك": "alibabacloud_dypnsapi20170525.client.Client.delete_verify_scheme_async",
    "مكتبة_كلينت_كلينت_احذف_فيريفي_ستشيم_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.delete_verify_scheme_with_options",
    "مكتبة_كلينت_كلينت_احذف_فيريفي_ستشيم_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.delete_verify_scheme_with_options_async",
    "مكتبة_كلينت_كلينت_تشيك_سمس_فيريفي_كود": "alibabacloud_dypnsapi20170525.client.Client.check_sms_verify_code",
    "مكتبة_كلينت_كلينت_تشيك_سمس_فيريفي_كود_اسينك": "alibabacloud_dypnsapi20170525.client.Client.check_sms_verify_code_async",
    "مكتبة_كلينت_كلينت_تشيك_سمس_فيريفي_كود_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.check_sms_verify_code_with_options",
    "مكتبة_كلينت_كلينت_تشيك_سمس_فيريفي_كود_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.check_sms_verify_code_with_options_async",
    "مكتبة_كلينت_كلينت_جلب_اوث_توكين": "alibabacloud_dypnsapi20170525.client.Client.get_auth_token",
    "مكتبة_كلينت_كلينت_جلب_اوث_توكين_اسينك": "alibabacloud_dypnsapi20170525.client.Client.get_auth_token_async",
    "مكتبة_كلينت_كلينت_جلب_اوث_توكين_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.get_auth_token_with_options",
    "مكتبة_كلينت_كلينت_جلب_اوث_توكين_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.get_auth_token_with_options_async",
    "مكتبة_كلينت_كلينت_جلب_اوثوريزاتيون_ورل": "alibabacloud_dypnsapi20170525.client.Client.get_authorization_url",
    "مكتبة_كلينت_كلينت_جلب_اوثوريزاتيون_ورل_اسينك": "alibabacloud_dypnsapi20170525.client.Client.get_authorization_url_async",
    "مكتبة_كلينت_كلينت_جلب_اوثوريزاتيون_ورل_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.get_authorization_url_with_options",
    "مكتبة_كلينت_كلينت_جلب_اوثوريزاتيون_ورل_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.get_authorization_url_with_options_async",
    "مكتبة_كلينت_كلينت_جلب_سمس_اوث_توكينس": "alibabacloud_dypnsapi20170525.client.Client.get_sms_auth_tokens",
    "مكتبة_كلينت_كلينت_جلب_سمس_اوث_توكينس_اسينك": "alibabacloud_dypnsapi20170525.client.Client.get_sms_auth_tokens_async",
    "مكتبة_كلينت_كلينت_جلب_سمس_اوث_توكينس_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.get_sms_auth_tokens_with_options",
    "مكتبة_كلينت_كلينت_جلب_سمس_اوث_توكينس_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.get_sms_auth_tokens_with_options_async",
    "مكتبة_كلينت_كلينت_جلب_فوسيون_اوث_توكين": "alibabacloud_dypnsapi20170525.client.Client.get_fusion_auth_token",
    "مكتبة_كلينت_كلينت_جلب_فوسيون_اوث_توكين_اسينك": "alibabacloud_dypnsapi20170525.client.Client.get_fusion_auth_token_async",
    "مكتبة_كلينت_كلينت_جلب_فوسيون_اوث_توكين_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.get_fusion_auth_token_with_options",
    "مكتبة_كلينت_كلينت_جلب_فوسيون_اوث_توكين_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.get_fusion_auth_token_with_options_async",
    "مكتبة_كلينت_كلينت_جلب_فون_ويث_توكين": "alibabacloud_dypnsapi20170525.client.Client.get_phone_with_token",
    "مكتبة_كلينت_كلينت_جلب_فون_ويث_توكين_اسينك": "alibabacloud_dypnsapi20170525.client.Client.get_phone_with_token_async",
    "مكتبة_كلينت_كلينت_جلب_فون_ويث_توكين_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.get_phone_with_token_with_options",
    "مكتبة_كلينت_كلينت_جلب_فون_ويث_توكين_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.get_phone_with_token_with_options_async",
    "مكتبة_كلينت_كلينت_جلب_موبيل": "alibabacloud_dypnsapi20170525.client.Client.get_mobile",
    "مكتبة_كلينت_كلينت_جلب_موبيل_اسينك": "alibabacloud_dypnsapi20170525.client.Client.get_mobile_async",
    "مكتبة_كلينت_كلينت_جلب_موبيل_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.get_mobile_with_options",
    "مكتبة_كلينت_كلينت_جلب_موبيل_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.get_mobile_with_options_async",
    "مكتبة_كلينت_كلينت_جلب_يندبوينت": "alibabacloud_dypnsapi20170525.client.Client.get_endpoint",
    "مكتبة_كلينت_كلينت_ديسكريب_فيريفي_ستشيم": "alibabacloud_dypnsapi20170525.client.Client.describe_verify_scheme",
    "مكتبة_كلينت_كلينت_ديسكريب_فيريفي_ستشيم_اسينك": "alibabacloud_dypnsapi20170525.client.Client.describe_verify_scheme_async",
    "مكتبة_كلينت_كلينت_ديسكريب_فيريفي_ستشيم_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.describe_verify_scheme_with_options",
    "مكتبة_كلينت_كلينت_ديسكريب_فيريفي_ستشيم_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.describe_verify_scheme_with_options_async",
    "مكتبة_كلينت_كلينت_سيند_سمس_فيريفي_كود": "alibabacloud_dypnsapi20170525.client.Client.send_sms_verify_code",
    "مكتبة_كلينت_كلينت_سيند_سمس_فيريفي_كود_اسينك": "alibabacloud_dypnsapi20170525.client.Client.send_sms_verify_code_async",
    "مكتبة_كلينت_كلينت_سيند_سمس_فيريفي_كود_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.send_sms_verify_code_with_options",
    "مكتبة_كلينت_كلينت_سيند_سمس_فيريفي_كود_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.send_sms_verify_code_with_options_async",
    "مكتبة_كلينت_كلينت_فيريفي_سمس_كود": "alibabacloud_dypnsapi20170525.client.Client.verify_sms_code",
    "مكتبة_كلينت_كلينت_فيريفي_سمس_كود_اسينك": "alibabacloud_dypnsapi20170525.client.Client.verify_sms_code_async",
    "مكتبة_كلينت_كلينت_فيريفي_سمس_كود_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.verify_sms_code_with_options",
    "مكتبة_كلينت_كلينت_فيريفي_سمس_كود_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.verify_sms_code_with_options_async",
    "مكتبة_كلينت_كلينت_فيريفي_فون_ويث_توكين": "alibabacloud_dypnsapi20170525.client.Client.verify_phone_with_token",
    "مكتبة_كلينت_كلينت_فيريفي_فون_ويث_توكين_اسينك": "alibabacloud_dypnsapi20170525.client.Client.verify_phone_with_token_async",
    "مكتبة_كلينت_كلينت_فيريفي_فون_ويث_توكين_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.verify_phone_with_token_with_options",
    "مكتبة_كلينت_كلينت_فيريفي_فون_ويث_توكين_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.verify_phone_with_token_with_options_async",
    "مكتبة_كلينت_كلينت_فيريفي_موبيل": "alibabacloud_dypnsapi20170525.client.Client.verify_mobile",
    "مكتبة_كلينت_كلينت_فيريفي_موبيل_اسينك": "alibabacloud_dypnsapi20170525.client.Client.verify_mobile_async",
    "مكتبة_كلينت_كلينت_فيريفي_موبيل_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.verify_mobile_with_options",
    "مكتبة_كلينت_كلينت_فيريفي_موبيل_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.verify_mobile_with_options_async",
    "مكتبة_كلينت_كلينت_فيريفي_ويث_فوسيون_اوث_توكين": "alibabacloud_dypnsapi20170525.client.Client.verify_with_fusion_auth_token",
    "مكتبة_كلينت_كلينت_فيريفي_ويث_فوسيون_اوث_توكين_اسينك": "alibabacloud_dypnsapi20170525.client.Client.verify_with_fusion_auth_token_async",
    "مكتبة_كلينت_كلينت_فيريفي_ويث_فوسيون_اوث_توكين_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.verify_with_fusion_auth_token_with_options",
    "مكتبة_كلينت_كلينت_فيريفي_ويث_فوسيون_اوث_توكين_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.verify_with_fusion_auth_token_with_options_async",
    "مكتبة_كلينت_كلينت_كويري_جات_فيريفي_بيلينج_بوبليك": "alibabacloud_dypnsapi20170525.client.Client.query_gate_verify_billing_public",
    "مكتبة_كلينت_كلينت_كويري_جات_فيريفي_بيلينج_بوبليك_اسينك": "alibabacloud_dypnsapi20170525.client.Client.query_gate_verify_billing_public_async",
    "مكتبة_كلينت_كلينت_كويري_جات_فيريفي_بيلينج_بوبليك_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.query_gate_verify_billing_public_with_options",
    "مكتبة_كلينت_كلينت_كويري_جات_فيريفي_بيلينج_بوبليك_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.query_gate_verify_billing_public_with_options_async",
    "مكتبة_كلينت_كلينت_كويري_جات_فيريفي_ستاتيستيك_بوبليك": "alibabacloud_dypnsapi20170525.client.Client.query_gate_verify_statistic_public",
    "مكتبة_كلينت_كلينت_كويري_جات_فيريفي_ستاتيستيك_بوبليك_اسينك": "alibabacloud_dypnsapi20170525.client.Client.query_gate_verify_statistic_public_async",
    "مكتبة_كلينت_كلينت_كويري_جات_فيريفي_ستاتيستيك_بوبليك_ويث_خيارات": "alibabacloud_dypnsapi20170525.client.Client.query_gate_verify_statistic_public_with_options",
    "مكتبة_كلينت_كلينت_كويري_جات_فيريفي_ستاتيستيك_بوبليك_ويث_خيارات_اسينك": "alibabacloud_dypnsapi20170525.client.Client.query_gate_verify_statistic_public_with_options_async",
}

ALIBABACLOUD_DYPNSAPI20170525_CONSTS = {
}

IMPORT_MODULES = ['alibabacloud_dypnsapi20170525', 'alibabacloud_dypnsapi20170525.client']
IMPORT_CHECK = r"(?<![\w.])(?:alibabacloud_dypnsapi20170525)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALIBABACLOUD_DYPNSAPI20170525_HELP = [
    "# alibabacloud_dypnsapi20170525 - مكتبة alibabacloud_dypnsapi20170525 للغة APL",
]

_ALIBABACLOUD_DYPNSAPI20170525_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _alibabacloud_dypnsapi20170525_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALIBABACLOUD_DYPNSAPI20170525_CONSTS:
        return ALIBABACLOUD_DYPNSAPI20170525_CONSTS[word]
    if word in ALIBABACLOUD_DYPNSAPI20170525_FUNCS:
        return ALIBABACLOUD_DYPNSAPI20170525_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALIBABACLOUD_DYPNSAPI20170525_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALIBABACLOUD_DYPNSAPI20170525_TOKEN.sub(_alibabacloud_dypnsapi20170525_replace, text)

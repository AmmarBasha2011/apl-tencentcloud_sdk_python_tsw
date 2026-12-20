"""مولّد تلقائياً — مكتبة tencentcloud_sdk_python_tsw لـ APL.

مكتبة tencentcloud_sdk_python_tsw للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tencentcloud، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TENCENTCLOUD_SDK_PYTHON_TSW_FUNCS = {
    "تينسنت_كلاود_تي_إس_دبليو_تسو_ف_20200924_موديلس_اجينت_شيل": "tencentcloud.tsw.v20200924.models.AgentShell",
    "تينسنت_كلاود_تي_إس_دبليو_تسو_ف_20200924_موديلس_ديسكريب_اجينت_شيل_ريسبونس": "tencentcloud.tsw.v20200924.models.DescribeAgentShellResponse",
    "تينسنت_كلاود_تي_إس_دبليو_تسو_ف_20200924_موديلس_ديسكريب_اجينت_شيل_ريكويست": "tencentcloud.tsw.v20200924.models.DescribeAgentShellRequest",
    "تينسنت_كلاود_تي_إس_دبليو_تسو_ف_20210412_موديلس_ديسكريب_توكين_ريسبونس": "tencentcloud.tsw.v20210412.models.DescribeTokenResponse",
    "تينسنت_كلاود_تي_إس_دبليو_تسو_ف_20210412_موديلس_ديسكريب_توكين_ريكويست": "tencentcloud.tsw.v20210412.models.DescribeTokenRequest",
    "تينسنت_كلاود_تي_إس_دبليو_تسو_ف_20210412_موديلس_ديسكريب_سيرفيك_اليرت_وبجيكت_ريسبونس": "tencentcloud.tsw.v20210412.models.DescribeServiceAlertObjectResponse",
    "تينسنت_كلاود_تي_إس_دبليو_تسو_ف_20210412_موديلس_ديسكريب_سيرفيك_اليرت_وبجيكت_ريكويست": "tencentcloud.tsw.v20210412.models.DescribeServiceAlertObjectRequest",
    "تينسنت_كلاود_تي_إس_دبليو_تسو_ف_20210412_موديلس_ديسكريب_كومبونينت_اليرت_وبجيكت_ريسبونس": "tencentcloud.tsw.v20210412.models.DescribeComponentAlertObjectResponse",
    "تينسنت_كلاود_تي_إس_دبليو_تسو_ف_20210412_موديلس_ديسكريب_كومبونينت_اليرت_وبجيكت_ريكويست": "tencentcloud.tsw.v20210412.models.DescribeComponentAlertObjectRequest",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_إعادة_محاولة_اسينك_ستاندارد_ريترير": "tencentcloud.common.retry_async.StandardRetryer",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_إعادة_محاولة_اسينك_ستاندارد_ريترير_باكوف": "tencentcloud.common.retry_async.StandardRetryer.backoff",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_إعادة_محاولة_اسينك_ستاندارد_ريترير_سيند_ريكويست": "tencentcloud.common.retry_async.StandardRetryer.send_request",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_إعادة_محاولة_اسينك_ستاندارد_ريترير_شاولد_إعادة_محاولة": "tencentcloud.common.retry_async.StandardRetryer.should_retry",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_إعادة_محاولة_اسينك_ستاندارد_ريترير_عند_إعادة_محاولة": "tencentcloud.common.retry_async.StandardRetryer.on_retry",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_إعادة_محاولة_اسينك_نوب_ريترير": "tencentcloud.common.retry_async.NoopRetryer",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_إعادة_محاولة_اسينك_نوب_ريترير_سيند_ريكويست": "tencentcloud.common.retry_async.NoopRetryer.send_request",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_إعادة_محاولة_ستاندارد_ريترير": "tencentcloud.common.retry.StandardRetryer",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_إعادة_محاولة_ستاندارد_ريترير_باكوف": "tencentcloud.common.retry.StandardRetryer.backoff",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_إعادة_محاولة_ستاندارد_ريترير_سيند_ريكويست": "tencentcloud.common.retry.StandardRetryer.send_request",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_إعادة_محاولة_ستاندارد_ريترير_شاولد_إعادة_محاولة": "tencentcloud.common.retry.StandardRetryer.should_retry",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_إعادة_محاولة_ستاندارد_ريترير_عند_إعادة_محاولة": "tencentcloud.common.retry.StandardRetryer.on_retry",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_إعادة_محاولة_نوب_ريترير": "tencentcloud.common.retry.NoopRetryer",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_إعادة_محاولة_نوب_ريترير_سيند_ريكويست": "tencentcloud.common.retry.NoopRetryer.send_request",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_استثناء_تينسينت_كلاود_سدك_استثناء_تينسينت_كلاود_SDK_استثناء": "tencentcloud.common.exception.tencent_cloud_sdk_exception.TencentCloudSDKException",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_استثناء_تينسينت_كلاود_سدك_استثناء_تينسينت_كلاود_SDK_استثناء_جلب_ريكويست_يد": "tencentcloud.common.exception.tencent_cloud_sdk_exception.TencentCloudSDKException.get_request_id",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_استثناء_تينسينت_كلاود_سدك_استثناء_تينسينت_كلاود_SDK_استثناء_جلب_كود": "tencentcloud.common.exception.tencent_cloud_sdk_exception.TencentCloudSDKException.get_code",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_استثناء_تينسينت_كلاود_سدك_استثناء_تينسينت_كلاود_SDK_استثناء_جلب_ميساج": "tencentcloud.common.exception.tencent_cloud_sdk_exception.TencentCloudSDKException.get_message",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_بروفيل_كلينت_بروفيل_ريجيون_بريكير_بروفيل": "tencentcloud.common.profile.client_profile.RegionBreakerProfile",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_بروفيل_كلينت_بروفيل_ريجيون_بريكير_بروفيل_تشيك_يندبوينت": "tencentcloud.common.profile.client_profile.RegionBreakerProfile.check_endpoint",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_بروفيل_كلينت_بروفيل_كلينت_بروفيل": "tencentcloud.common.profile.client_profile.ClientProfile",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_بروفيل_هتب_بروفيل_هتب_بروفيل": "tencentcloud.common.profile.http_profile.HttpProfile",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيجن_سيجن": "tencentcloud.common.sign.Sign",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيجن_سيجن_سيجن": "tencentcloud.common.sign.Sign.sign",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيجن_سيجن_سيجن_تك_3": "tencentcloud.common.sign.Sign.sign_tc3",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_سيركويت_بريكير": "tencentcloud.common.circuit_breaker.CircuitBreaker",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_سيركويت_بريكير_إلى_جديد_جينيراتيون": "tencentcloud.common.circuit_breaker.CircuitBreaker.to_new_generation",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_سيركويت_بريكير_بعد_ريكويستس": "tencentcloud.common.circuit_breaker.CircuitBreaker.after_requests",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_سيركويت_بريكير_ريدي_إلى_افتح": "tencentcloud.common.circuit_breaker.CircuitBreaker.ready_to_open",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_سيركويت_بريكير_سويتش_حالة": "tencentcloud.common.circuit_breaker.CircuitBreaker.switch_state",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_سيركويت_بريكير_عند_سوكسيس": "tencentcloud.common.circuit_breaker.CircuitBreaker.on_success",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_سيركويت_بريكير_عند_فيلور": "tencentcloud.common.circuit_breaker.CircuitBreaker.on_failure",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_سيركويت_بريكير_قبل_ريكويستس": "tencentcloud.common.circuit_breaker.CircuitBreaker.before_requests",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_سيركويت_بريكير_كورينت_حالة": "tencentcloud.common.circuit_breaker.CircuitBreaker.current_state",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_كاونتير": "tencentcloud.common.circuit_breaker.Counter",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_كاونتير_امسح": "tencentcloud.common.circuit_breaker.Counter.clear",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_كاونتير_جلب_فيلور_معدل": "tencentcloud.common.circuit_breaker.Counter.get_failure_rate",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_كاونتير_عند_سوكسيس": "tencentcloud.common.circuit_breaker.Counter.on_success",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_كاونتير_عند_فيلور": "tencentcloud.common.circuit_breaker.Counter.on_failure",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_مجرد_موديل_مجرد_موديل": "tencentcloud.common.abstract_model.AbstractModel",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_مجرد_موديل_مجرد_موديل_إلى_جسون_نص": "tencentcloud.common.abstract_model.AbstractModel.to_json_string",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_مجرد_موديل_مجرد_موديل_فروم_جسون_نص": "tencentcloud.common.abstract_model.AbstractModel.from_json_string",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_بر_كون_HTTPS_بر_كون_بول": "tencentcloud.common.http.pre_conn.HTTPSPreConnPool",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_بر_كون_HTTP_بر_كون_بول": "tencentcloud.common.http.pre_conn.HTTPPreConnPool",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_بر_كون_بر_كون_ادابتير": "tencentcloud.common.http.pre_conn.PreConnAdapter",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_بر_كون_بر_كون_ادابتير_ينيت_بولماناجير": "tencentcloud.common.http.pre_conn.PreConnAdapter.init_poolmanager",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_بر_كون_بر_كون_بول_ماناجير": "tencentcloud.common.http.pre_conn.PreConnPoolManager",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_ريكويست_ابي_ريكويست": "tencentcloud.common.http.request.ApiRequest",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_ريكويست_ابي_ريكويست_سيند_ريكويست": "tencentcloud.common.http.request.ApiRequest.send_request",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_ريكويست_ابي_ريكويست_ضبط_ديبوج": "tencentcloud.common.http.request.ApiRequest.set_debug",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_ريكويست_ابي_ريكويست_ضبط_ريق_مهلة": "tencentcloud.common.http.request.ApiRequest.set_req_timeout",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_ريكويست_ابي_ريكويست_ضبط_كيب_اليف": "tencentcloud.common.http.request.ApiRequest.set_keep_alive",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_ريكويست_ابي_ريكويست_هل_كيب_اليف": "tencentcloud.common.http.request.ApiRequest.is_keep_alive",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_ريكويست_اسينك_ريسبونس_بريتي_فورماتير": "tencentcloud.common.http.request_async.ResponsePrettyFormatter",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_ريكويست_اسينك_ريسبونس_بريتي_فورماتير_استر": "tencentcloud.common.http.request_async.ResponsePrettyFormatter.astr",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_ريكويست_اسينك_ريسبونس_بريتي_فورماتير_نص_فير": "tencentcloud.common.http.request_async.ResponsePrettyFormatter.str_ver",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_ريكويست_اسينك_ريكويست_بريتي_فورماتير": "tencentcloud.common.http.request_async.RequestPrettyFormatter",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_ريكويست_بروكسي_كونيكتيون": "tencentcloud.common.http.request.ProxyConnection",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_ريكويست_بروكسي_كونيكتيون_ريكويست": "tencentcloud.common.http.request.ProxyConnection.request",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_ريكويست_ريسبونس_بريتي_فورماتير": "tencentcloud.common.http.request.ResponsePrettyFormatter",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_ريكويست_ريسبونس_بريتي_فورماتير_نص_فير": "tencentcloud.common.http.request.ResponsePrettyFormatter.str_ver",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_هتب_ريكويست_ريكويست_ينتيرنال": "tencentcloud.common.http.request.RequestInternal",
}

TENCENTCLOUD_SDK_PYTHON_TSW_CONSTS = {
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_STATE_HALF_OPEN": "tencentcloud.common.circuit_breaker.STATE_HALF_OPEN",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_STATE_OPEN": "tencentcloud.common.circuit_breaker.STATE_OPEN",
    "تينسنت_كلاود_تي_إس_دبليو_كومون_سيركويت_بريكير_STATE_كلوسيد": "tencentcloud.common.circuit_breaker.STATE_CLOSED",
}

IMPORT_MODULES = ['tencentcloud', 'tencentcloud.common.abstract_model', 'tencentcloud.common.circuit_breaker', 'tencentcloud.common.exception.tencent_cloud_sdk_exception', 'tencentcloud.common.http.pre_conn', 'tencentcloud.common.http.request', 'tencentcloud.common.http.request_async', 'tencentcloud.common.profile.client_profile', 'tencentcloud.common.profile.http_profile', 'tencentcloud.common.retry', 'tencentcloud.common.retry_async', 'tencentcloud.common.sign', 'tencentcloud.tsw.v20200924.models', 'tencentcloud.tsw.v20210412.models']
IMPORT_CHECK = r"(?<![\w.])(?:tencentcloud)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TENCENTCLOUD_SDK_PYTHON_TSW_HELP = [
    "# tencentcloud_sdk_python_tsw - مكتبة tencentcloud_sdk_python_tsw للغة APL",
]

_TENCENTCLOUD_SDK_PYTHON_TSW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tencentcloud_sdk_python_tsw_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TENCENTCLOUD_SDK_PYTHON_TSW_CONSTS:
        return TENCENTCLOUD_SDK_PYTHON_TSW_CONSTS[word]
    if word in TENCENTCLOUD_SDK_PYTHON_TSW_FUNCS:
        return TENCENTCLOUD_SDK_PYTHON_TSW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TENCENTCLOUD_SDK_PYTHON_TSW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TENCENTCLOUD_SDK_PYTHON_TSW_TOKEN.sub(_tencentcloud_sdk_python_tsw_replace, text)

"""مولّد تلقائياً — مكتبة syncstream لـ APL.

مكتبة syncstream للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية syncstream، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SYNCSTREAM_FUNCS = {
    "سينكستريم_أساس_ريديريكت_تارجيت": "syncstream.base.RedirectTarget",
    "سينكستريم_أساس_ريديريكت_تارجيت_اكتب": "syncstream.base.RedirectTarget.write",
    "سينكستريم_أساس_ريديريكت_ستداوت": "syncstream.base.redirect_stdout",
    "سينكستريم_أساس_ريديريكت_ستدير": "syncstream.base.redirect_stderr",
    "سينكستريم_أساس_سيرياليزيد_ميساج": "syncstream.base.SerializedMessage",
    "سينكستريم_أساس_مجمّع_ميساج": "syncstream.base.GroupedMessage",
    "سينكستريم_أساس_مجمّع_ميساج_ديسيرياليز": "syncstream.base.GroupedMessage.deserialize",
    "سينكستريم_أساس_مجمّع_ميساج_سيرياليز": "syncstream.base.GroupedMessage.serialize",
    "سينكستريم_أساس_هل_سيرياليزيد_مجمّع_ميساج": "syncstream.base.is_serialized_grouped_message",
    "سينكستريم_أساس_هل_نهاية_سطر_بريك": "syncstream.base.is_end_line_break",
    "سينكستريم_مبروك_سطر_بروك_بوفير": "syncstream.mproc.LineProcBuffer",
    "سينكستريم_مبروك_سطر_بروك_بوفير_إيقاف_كل_ميرورس": "syncstream.mproc.LineProcBuffer.stop_all_mirrors",
    "سينكستريم_مبروك_سطر_بروك_بوفير_اكتب": "syncstream.mproc.LineProcBuffer.write",
    "سينكستريم_مبروك_سطر_بروك_بوفير_انتظار": "syncstream.mproc.LineProcBuffer.wait",
    "سينكستريم_مبروك_سطر_بروك_بوفير_ريسيت_ستاتيس": "syncstream.mproc.LineProcBuffer.reset_states",
    "سينكستريم_مبروك_سطر_بروك_بوفير_ريسيف": "syncstream.mproc.LineProcBuffer.receive",
    "سينكستريم_مبروك_سطر_بروك_بوفير_فورك_إيقاف": "syncstream.mproc.LineProcBuffer.force_stop",
    "سينكستريم_مبروك_سطر_بروك_ميرور": "syncstream.mproc.LineProcMirror",
    "سينكستريم_مبروك_سطر_بروك_ميرور_أغلق": "syncstream.mproc.LineProcMirror.close",
    "سينكستريم_مبروك_سطر_بروك_ميرور_ابحث": "syncstream.mproc.LineProcMirror.seek",
    "سينكستريم_مبروك_سطر_بروك_ميرور_اقرأ": "syncstream.mproc.LineProcMirror.read",
    "سينكستريم_مبروك_سطر_بروك_ميرور_اكتب": "syncstream.mproc.LineProcMirror.write",
    "سينكستريم_مبروك_سطر_بروك_ميرور_امسح": "syncstream.mproc.LineProcMirror.clear",
    "سينكستريم_مبروك_سطر_بروك_ميرور_جديد_سطر": "syncstream.mproc.LineProcMirror.new_line",
    "سينكستريم_مبروك_سطر_بروك_ميرور_ريدابل": "syncstream.mproc.LineProcMirror.readable",
    "سينكستريم_مبروك_سطر_بروك_ميرور_سيكابل": "syncstream.mproc.LineProcMirror.seekable",
    "سينكستريم_مبروك_سطر_بروك_ميرور_سيند_بيانات": "syncstream.mproc.LineProcMirror.send_data",
    "سينكستريم_مبروك_سطر_بروك_ميرور_سيند_خطأ": "syncstream.mproc.LineProcMirror.send_error",
    "سينكستريم_مبروك_سطر_بروك_ميرور_سيند_وارنينج": "syncstream.mproc.LineProcMirror.send_warning",
    "سينكستريم_مبروك_سطر_بروك_ميرور_سيند_يوف": "syncstream.mproc.LineProcMirror.send_eof",
    "سينكستريم_مبروك_سطر_بروك_ميرور_فلوش": "syncstream.mproc.LineProcMirror.flush",
    "سينكستريم_مبروك_سطر_بروك_ميرور_فيلينو": "syncstream.mproc.LineProcMirror.fileno",
    "سينكستريم_مبروك_سطر_بروك_ميرور_وريتابل": "syncstream.mproc.LineProcMirror.writable",
    "سينكستريم_مبروك_سطر_بروك_ميرور_يساتي": "syncstream.mproc.LineProcMirror.isatty",
    "سينكستريم_مبروك_سطر_بوفير": "syncstream.mproc.LineBuffer",
    "سينكستريم_ملف_سطر_ملف_بوفير": "syncstream.file.LineFileBuffer",
    "سينكستريم_ملف_سطر_ملف_بوفير_أغلق": "syncstream.file.LineFileBuffer.close",
    "سينكستريم_ملف_سطر_ملف_بوفير_ابحث": "syncstream.file.LineFileBuffer.seek",
    "سينكستريم_ملف_سطر_ملف_بوفير_اقرأ": "syncstream.file.LineFileBuffer.read",
    "سينكستريم_ملف_سطر_ملف_بوفير_اكتب": "syncstream.file.LineFileBuffer.write",
    "سينكستريم_ملف_سطر_ملف_بوفير_امسح": "syncstream.file.LineFileBuffer.clear",
    "سينكستريم_ملف_سطر_ملف_بوفير_بارس_أسطر": "syncstream.file.LineFileBuffer.parse_lines",
    "سينكستريم_ملف_سطر_ملف_بوفير_جديد_سطر": "syncstream.file.LineFileBuffer.new_line",
    "سينكستريم_ملف_سطر_ملف_بوفير_ريدابل": "syncstream.file.LineFileBuffer.readable",
    "سينكستريم_ملف_سطر_ملف_بوفير_سيكابل": "syncstream.file.LineFileBuffer.seekable",
    "سينكستريم_ملف_سطر_ملف_بوفير_سيند_يكسك": "syncstream.file.LineFileBuffer.send_exc",
    "سينكستريم_ملف_سطر_ملف_بوفير_فلوش": "syncstream.file.LineFileBuffer.flush",
    "سينكستريم_ملف_سطر_ملف_بوفير_فيلينو": "syncstream.file.LineFileBuffer.fileno",
    "سينكستريم_ملف_سطر_ملف_بوفير_وريتابل": "syncstream.file.LineFileBuffer.writable",
    "سينكستريم_ملف_سطر_ملف_بوفير_يساتي": "syncstream.file.LineFileBuffer.isatty",
    "سينكستريم_هوست_سطر_هوست_بوفير": "syncstream.host.LineHostBuffer",
    "سينكستريم_هوست_سطر_هوست_بوفير_إيقاف_كل_ميرورس": "syncstream.host.LineHostBuffer.stop_all_mirrors",
    "سينكستريم_هوست_سطر_هوست_بوفير_اقرأ_سيرياليزيد": "syncstream.host.LineHostBuffer.read_serialized",
    "سينكستريم_هوست_سطر_هوست_بوفير_اكتب": "syncstream.host.LineHostBuffer.write",
    "سينكستريم_هوست_سطر_هوست_بوفير_ريسيت_ستاتيس": "syncstream.host.LineHostBuffer.reset_states",
    "سينكستريم_هوست_سطر_هوست_بوفير_سيرف": "syncstream.host.LineHostBuffer.serve",
    "سينكستريم_هوست_سطر_هوست_ريدير": "syncstream.host.LineHostReader",
    "سينكستريم_هوست_سطر_هوست_ريدير_إيقاف_كل_ميرورس": "syncstream.host.LineHostReader.stop_all_mirrors",
    "سينكستريم_هوست_سطر_هوست_ريدير_اقرأ": "syncstream.host.LineHostReader.read",
    "سينكستريم_هوست_سطر_هوست_ريدير_امسح": "syncstream.host.LineHostReader.clear",
    "سينكستريم_هوست_سطر_هوست_ريدير_ريسيت_ستاتيس": "syncstream.host.LineHostReader.reset_states",
    "سينكستريم_هوست_سطر_هوست_ميرور": "syncstream.host.LineHostMirror",
    "سينكستريم_هوست_سطر_هوست_ميرور_أغلق": "syncstream.host.LineHostMirror.close",
    "سينكستريم_هوست_سطر_هوست_ميرور_ابحث": "syncstream.host.LineHostMirror.seek",
    "سينكستريم_هوست_سطر_هوست_ميرور_اقرأ": "syncstream.host.LineHostMirror.read",
    "سينكستريم_هوست_سطر_هوست_ميرور_اكتب": "syncstream.host.LineHostMirror.write",
    "سينكستريم_هوست_سطر_هوست_ميرور_امسح": "syncstream.host.LineHostMirror.clear",
    "سينكستريم_هوست_سطر_هوست_ميرور_تشيك_ستاتيس": "syncstream.host.LineHostMirror.check_states",
    "سينكستريم_هوست_سطر_هوست_ميرور_جديد_سطر": "syncstream.host.LineHostMirror.new_line",
    "سينكستريم_هوست_سطر_هوست_ميرور_ريدابل": "syncstream.host.LineHostMirror.readable",
    "سينكستريم_هوست_سطر_هوست_ميرور_سيكابل": "syncstream.host.LineHostMirror.seekable",
    "سينكستريم_هوست_سطر_هوست_ميرور_سيند_بيانات": "syncstream.host.LineHostMirror.send_data",
    "سينكستريم_هوست_سطر_هوست_ميرور_سيند_خطأ": "syncstream.host.LineHostMirror.send_error",
    "سينكستريم_هوست_سطر_هوست_ميرور_سيند_وارنينج": "syncstream.host.LineHostMirror.send_warning",
    "سينكستريم_هوست_سطر_هوست_ميرور_سيند_يوف": "syncstream.host.LineHostMirror.send_eof",
    "سينكستريم_هوست_سطر_هوست_ميرور_فلوش": "syncstream.host.LineHostMirror.flush",
    "سينكستريم_هوست_سطر_هوست_ميرور_فيلينو": "syncstream.host.LineHostMirror.fileno",
    "سينكستريم_هوست_سطر_هوست_ميرور_وريتابل": "syncstream.host.LineHostMirror.writable",
    "سينكستريم_هوست_سطر_هوست_ميرور_يساتي": "syncstream.host.LineHostMirror.isatty",
    "سينكستريم_وتيلس_جلب_كسول_اتريبوت": "syncstream.utils.get_lazy_attribute",
    "سينكستريم_وتيلس_كانسيل_نوع": "syncstream.utils.cancel_type",
    "سينكستريم_وتيلس_كسول_يمبورت": "syncstream.utils.lazy_import",
    "سينكستريم_وتيلس_مودول_ريبلاك_خطأ": "syncstream.utils.ModuleReplaceError",
    "سينكستريم_وتيلس_هل_مودول_ينفاليد": "syncstream.utils.is_module_invalid",
    "سينكستريم_ويبتولس_أغلق_ريكويست_سيسيون": "syncstream.webtools.close_request_session",
    "سينكستريم_ويبتولس_ساف_بول_ماناجير": "syncstream.webtools.SafePoolManager",
    "سينكستريم_ويبتولس_ساف_بول_ماناجير_ريكويست": "syncstream.webtools.SafePoolManager.request",
    "سينكستريم_ويبتولس_ساف_ريكويست": "syncstream.webtools.SafeRequest",
    "سينكستريم_ويبتولس_كلين_هتب_ماناجير": "syncstream.webtools.clean_http_manager",
}

SYNCSTREAM_CONSTS = {
    "سينكستريم_TYPE_تشيكينج": "syncstream.TYPE_CHECKING",
}

IMPORT_MODULES = ['syncstream', 'syncstream.base', 'syncstream.file', 'syncstream.host', 'syncstream.mproc', 'syncstream.utils', 'syncstream.webtools']
IMPORT_CHECK = r"(?<![\w.])(?:syncstream)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SYNCSTREAM_HELP = [
    "# syncstream - مكتبة syncstream للغة APL",
]

_SYNCSTREAM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _syncstream_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SYNCSTREAM_CONSTS:
        return SYNCSTREAM_CONSTS[word]
    if word in SYNCSTREAM_FUNCS:
        return SYNCSTREAM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SYNCSTREAM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SYNCSTREAM_TOKEN.sub(_syncstream_replace, text)

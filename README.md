Last updated: 2026-12-08

# مكتبة syncstream للغة APL

مكتبة syncstream للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `syncstream`.

## التثبيت

```
عمار مكتبة تحميل syncstream
```

أو من داخل مشروعك:

```apl
استورد syncstream
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `syncstream`، فلازم تكون متسطبة:

```
pip install syncstream
```

## الكلمات اللي بتضيفها

**90 عنصراً عربياً** (الدوال: 89، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سينكستريم_أساس_ريديريكت_تارجيت` | `syncstream.base.RedirectTarget` | دالة |
| `سينكستريم_أساس_ريديريكت_تارجيت_اكتب` | `syncstream.base.RedirectTarget.write` | دالة |
| `سينكستريم_أساس_ريديريكت_ستداوت` | `syncstream.base.redirect_stdout` | دالة |
| `سينكستريم_أساس_ريديريكت_ستدير` | `syncstream.base.redirect_stderr` | دالة |
| `سينكستريم_أساس_سيرياليزيد_ميساج` | `syncstream.base.SerializedMessage` | دالة |
| `سينكستريم_أساس_مجمّع_ميساج` | `syncstream.base.GroupedMessage` | دالة |
| `سينكستريم_أساس_مجمّع_ميساج_ديسيرياليز` | `syncstream.base.GroupedMessage.deserialize` | دالة |
| `سينكستريم_أساس_مجمّع_ميساج_سيرياليز` | `syncstream.base.GroupedMessage.serialize` | دالة |
| `سينكستريم_أساس_هل_سيرياليزيد_مجمّع_ميساج` | `syncstream.base.is_serialized_grouped_message` | دالة |
| `سينكستريم_أساس_هل_نهاية_سطر_بريك` | `syncstream.base.is_end_line_break` | دالة |
| `سينكستريم_مبروك_سطر_بروك_بوفير` | `syncstream.mproc.LineProcBuffer` | دالة |
| `سينكستريم_مبروك_سطر_بروك_بوفير_إيقاف_كل_ميرورس` | `syncstream.mproc.LineProcBuffer.stop_all_mirrors` | دالة |
| `سينكستريم_مبروك_سطر_بروك_بوفير_اكتب` | `syncstream.mproc.LineProcBuffer.write` | دالة |
| `سينكستريم_مبروك_سطر_بروك_بوفير_انتظار` | `syncstream.mproc.LineProcBuffer.wait` | دالة |
| `سينكستريم_مبروك_سطر_بروك_بوفير_ريسيت_ستاتيس` | `syncstream.mproc.LineProcBuffer.reset_states` | دالة |
| `سينكستريم_مبروك_سطر_بروك_بوفير_ريسيف` | `syncstream.mproc.LineProcBuffer.receive` | دالة |
| `سينكستريم_مبروك_سطر_بروك_بوفير_فورك_إيقاف` | `syncstream.mproc.LineProcBuffer.force_stop` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور` | `syncstream.mproc.LineProcMirror` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور_أغلق` | `syncstream.mproc.LineProcMirror.close` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور_ابحث` | `syncstream.mproc.LineProcMirror.seek` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور_اقرأ` | `syncstream.mproc.LineProcMirror.read` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور_اكتب` | `syncstream.mproc.LineProcMirror.write` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور_امسح` | `syncstream.mproc.LineProcMirror.clear` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور_جديد_سطر` | `syncstream.mproc.LineProcMirror.new_line` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور_ريدابل` | `syncstream.mproc.LineProcMirror.readable` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور_سيكابل` | `syncstream.mproc.LineProcMirror.seekable` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور_سيند_بيانات` | `syncstream.mproc.LineProcMirror.send_data` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور_سيند_خطأ` | `syncstream.mproc.LineProcMirror.send_error` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور_سيند_وارنينج` | `syncstream.mproc.LineProcMirror.send_warning` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور_سيند_يوف` | `syncstream.mproc.LineProcMirror.send_eof` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور_فلوش` | `syncstream.mproc.LineProcMirror.flush` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور_فيلينو` | `syncstream.mproc.LineProcMirror.fileno` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور_وريتابل` | `syncstream.mproc.LineProcMirror.writable` | دالة |
| `سينكستريم_مبروك_سطر_بروك_ميرور_يساتي` | `syncstream.mproc.LineProcMirror.isatty` | دالة |
| `سينكستريم_مبروك_سطر_بوفير` | `syncstream.mproc.LineBuffer` | دالة |
| `سينكستريم_ملف_سطر_ملف_بوفير` | `syncstream.file.LineFileBuffer` | دالة |
| `سينكستريم_ملف_سطر_ملف_بوفير_أغلق` | `syncstream.file.LineFileBuffer.close` | دالة |
| `سينكستريم_ملف_سطر_ملف_بوفير_ابحث` | `syncstream.file.LineFileBuffer.seek` | دالة |
| `سينكستريم_ملف_سطر_ملف_بوفير_اقرأ` | `syncstream.file.LineFileBuffer.read` | دالة |
| `سينكستريم_ملف_سطر_ملف_بوفير_اكتب` | `syncstream.file.LineFileBuffer.write` | دالة |
| `سينكستريم_ملف_سطر_ملف_بوفير_امسح` | `syncstream.file.LineFileBuffer.clear` | دالة |
| `سينكستريم_ملف_سطر_ملف_بوفير_بارس_أسطر` | `syncstream.file.LineFileBuffer.parse_lines` | دالة |
| `سينكستريم_ملف_سطر_ملف_بوفير_جديد_سطر` | `syncstream.file.LineFileBuffer.new_line` | دالة |
| `سينكستريم_ملف_سطر_ملف_بوفير_ريدابل` | `syncstream.file.LineFileBuffer.readable` | دالة |
| `سينكستريم_ملف_سطر_ملف_بوفير_سيكابل` | `syncstream.file.LineFileBuffer.seekable` | دالة |
| `سينكستريم_ملف_سطر_ملف_بوفير_سيند_يكسك` | `syncstream.file.LineFileBuffer.send_exc` | دالة |
| `سينكستريم_ملف_سطر_ملف_بوفير_فلوش` | `syncstream.file.LineFileBuffer.flush` | دالة |
| `سينكستريم_ملف_سطر_ملف_بوفير_فيلينو` | `syncstream.file.LineFileBuffer.fileno` | دالة |
| `سينكستريم_ملف_سطر_ملف_بوفير_وريتابل` | `syncstream.file.LineFileBuffer.writable` | دالة |
| `سينكستريم_ملف_سطر_ملف_بوفير_يساتي` | `syncstream.file.LineFileBuffer.isatty` | دالة |
| `سينكستريم_هوست_سطر_هوست_بوفير` | `syncstream.host.LineHostBuffer` | دالة |
| `سينكستريم_هوست_سطر_هوست_بوفير_إيقاف_كل_ميرورس` | `syncstream.host.LineHostBuffer.stop_all_mirrors` | دالة |
| `سينكستريم_هوست_سطر_هوست_بوفير_اقرأ_سيرياليزيد` | `syncstream.host.LineHostBuffer.read_serialized` | دالة |
| `سينكستريم_هوست_سطر_هوست_بوفير_اكتب` | `syncstream.host.LineHostBuffer.write` | دالة |
| `سينكستريم_هوست_سطر_هوست_بوفير_ريسيت_ستاتيس` | `syncstream.host.LineHostBuffer.reset_states` | دالة |
| `سينكستريم_هوست_سطر_هوست_بوفير_سيرف` | `syncstream.host.LineHostBuffer.serve` | دالة |
| `سينكستريم_هوست_سطر_هوست_ريدير` | `syncstream.host.LineHostReader` | دالة |
| `سينكستريم_هوست_سطر_هوست_ريدير_إيقاف_كل_ميرورس` | `syncstream.host.LineHostReader.stop_all_mirrors` | دالة |
| `سينكستريم_هوست_سطر_هوست_ريدير_اقرأ` | `syncstream.host.LineHostReader.read` | دالة |
| `سينكستريم_هوست_سطر_هوست_ريدير_امسح` | `syncstream.host.LineHostReader.clear` | دالة |
| `سينكستريم_هوست_سطر_هوست_ريدير_ريسيت_ستاتيس` | `syncstream.host.LineHostReader.reset_states` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور` | `syncstream.host.LineHostMirror` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_أغلق` | `syncstream.host.LineHostMirror.close` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_ابحث` | `syncstream.host.LineHostMirror.seek` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_اقرأ` | `syncstream.host.LineHostMirror.read` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_اكتب` | `syncstream.host.LineHostMirror.write` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_امسح` | `syncstream.host.LineHostMirror.clear` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_تشيك_ستاتيس` | `syncstream.host.LineHostMirror.check_states` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_جديد_سطر` | `syncstream.host.LineHostMirror.new_line` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_ريدابل` | `syncstream.host.LineHostMirror.readable` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_سيكابل` | `syncstream.host.LineHostMirror.seekable` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_سيند_بيانات` | `syncstream.host.LineHostMirror.send_data` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_سيند_خطأ` | `syncstream.host.LineHostMirror.send_error` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_سيند_وارنينج` | `syncstream.host.LineHostMirror.send_warning` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_سيند_يوف` | `syncstream.host.LineHostMirror.send_eof` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_فلوش` | `syncstream.host.LineHostMirror.flush` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_فيلينو` | `syncstream.host.LineHostMirror.fileno` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_وريتابل` | `syncstream.host.LineHostMirror.writable` | دالة |
| `سينكستريم_هوست_سطر_هوست_ميرور_يساتي` | `syncstream.host.LineHostMirror.isatty` | دالة |
| `سينكستريم_وتيلس_جلب_كسول_اتريبوت` | `syncstream.utils.get_lazy_attribute` | دالة |
| `سينكستريم_وتيلس_كانسيل_نوع` | `syncstream.utils.cancel_type` | دالة |
| `سينكستريم_وتيلس_كسول_يمبورت` | `syncstream.utils.lazy_import` | دالة |
| `سينكستريم_وتيلس_مودول_ريبلاك_خطأ` | `syncstream.utils.ModuleReplaceError` | دالة |
| `سينكستريم_وتيلس_هل_مودول_ينفاليد` | `syncstream.utils.is_module_invalid` | دالة |
| `سينكستريم_ويبتولس_أغلق_ريكويست_سيسيون` | `syncstream.webtools.close_request_session` | دالة |
| `سينكستريم_ويبتولس_ساف_بول_ماناجير` | `syncstream.webtools.SafePoolManager` | دالة |
| `سينكستريم_ويبتولس_ساف_بول_ماناجير_ريكويست` | `syncstream.webtools.SafePoolManager.request` | دالة |
| `سينكستريم_ويبتولس_ساف_ريكويست` | `syncstream.webtools.SafeRequest` | دالة |
| `سينكستريم_ويبتولس_كلين_هتب_ماناجير` | `syncstream.webtools.clean_http_manager` | دالة |
| `سينكستريم_TYPE_تشيكينج` | `syncstream.TYPE_CHECKING` | ثابت |

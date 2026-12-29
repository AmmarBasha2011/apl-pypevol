Last updated: 2026-12-08

# مكتبة pypevol للغة APL

مكتبة pypevol للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pypevol`.

## التثبيت

```
عمار مكتبة تحميل pypevol
```

أو من داخل مشروعك:

```apl
استورد pypevol
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pypevol`، فلازم تكون متسطبة:

```
pip install pypevol
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 60، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيبيفول_اناليزير_باكاج_اناليزير` | `pypevol.analyzer.PackageAnalyzer` | دالة |
| `بيبيفول_اناليزير_باكاج_اناليزير_اناليز_باكاج` | `pypevol.analyzer.PackageAnalyzer.analyze_package` | دالة |
| `بيبيفول_اناليزير_باكاج_اناليزير_جلب_باكاج_فيرسيونس` | `pypevol.analyzer.PackageAnalyzer.get_package_versions` | دالة |
| `بيبيفول_بارسير_API_فيسيتور` | `pypevol.parser.APIVisitor` | دالة |
| `بيبيفول_بارسير_API_فيسيتور_فيسيت_اسيجن` | `pypevol.parser.APIVisitor.visit_Assign` | دالة |
| `بيبيفول_بارسير_API_فيسيتور_فيسيت_اسينك_فونكتيون_ديف` | `pypevol.parser.APIVisitor.visit_AsyncFunctionDef` | دالة |
| `بيبيفول_بارسير_API_فيسيتور_فيسيت_ان_اسيجن` | `pypevol.parser.APIVisitor.visit_AnnAssign` | دالة |
| `بيبيفول_بارسير_API_فيسيتور_فيسيت_فونكتيون_ديف` | `pypevol.parser.APIVisitor.visit_FunctionDef` | دالة |
| `بيبيفول_بارسير_API_فيسيتور_فيسيت_كلاس_ديف` | `pypevol.parser.APIVisitor.visit_ClassDef` | دالة |
| `بيبيفول_بارسير_بارس_كونتيكست` | `pypevol.parser.ParseContext` | دالة |
| `بيبيفول_بارسير_ساورك_بارسير` | `pypevol.parser.SourceParser` | دالة |
| `بيبيفول_بارسير_ساورك_بارسير_بارس_باكاج` | `pypevol.parser.SourceParser.parse_package` | دالة |
| `بيبيفول_بارسير_ساورك_بارسير_بارس_ملف` | `pypevol.parser.SourceParser.parse_file` | دالة |
| `بيبيفول_ريبورتس_ريبورت_جينيراتور` | `pypevol.reports.ReportGenerator` | دالة |
| `بيبيفول_ريبورتس_ريبورت_جينيراتور_جينيرات_سينجل_باكاج_ريبورت` | `pypevol.reports.ReportGenerator.generate_single_package_report` | دالة |
| `بيبيفول_ريبورتس_ريبورت_جينيراتور_جينيرات_مولتي_باكاج_ريبورت` | `pypevol.reports.ReportGenerator.generate_multi_package_report` | دالة |
| `بيبيفول_فيتشير_بي_PI_فيتشير` | `pypevol.fetcher.PyPIFetcher` | دالة |
| `بيبيفول_فيتشير_بي_PI_فيتشير_جلب_باكاج_فيرسيونس` | `pypevol.fetcher.PyPIFetcher.get_package_versions` | دالة |
| `بيبيفول_فيتشير_بي_PI_فيتشير_جلب_باكاج_ميتاداتا` | `pypevol.fetcher.PyPIFetcher.get_package_metadata` | دالة |
| `بيبيفول_فيتشير_بي_PI_فيتشير_جلب_سبيسيفيك_فيرسيونس` | `pypevol.fetcher.PyPIFetcher.get_specific_versions` | دالة |
| `بيبيفول_فيتشير_بي_PI_فيتشير_جلب_فيرسيون_مدى` | `pypevol.fetcher.PyPIFetcher.get_version_range` | دالة |
| `بيبيفول_فيتشير_بي_PI_فيتشير_جلب_فيرسيون_معلومات` | `pypevol.fetcher.PyPIFetcher.get_version_info` | دالة |
| `بيبيفول_فيتشير_بي_PI_فيتشير_جلب_كل_فيرسيونس` | `pypevol.fetcher.PyPIFetcher.get_all_versions` | دالة |
| `بيبيفول_فيتشير_بي_PI_فيتشير_دونلود_اند_يكستراكت_فيرسيون` | `pypevol.fetcher.PyPIFetcher.download_and_extract_version` | دالة |
| `بيبيفول_فيتشير_بي_PI_فيتشير_دونلود_ملف` | `pypevol.fetcher.PyPIFetcher.download_file` | دالة |
| `بيبيفول_فيتشير_بي_PI_فيتشير_كلينوب_تيمب_فيليس` | `pypevol.fetcher.PyPIFetcher.cleanup_temp_files` | دالة |
| `بيبيفول_فيتشير_بي_PI_فيتشير_يكستراكت_باكاج` | `pypevol.fetcher.PyPIFetcher.extract_package` | دالة |
| `بيبيفول_موديلس_API_تشانج` | `pypevol.models.APIChange` | دالة |
| `بيبيفول_موديلس_API_تشانج_إلى_قاموس` | `pypevol.models.APIChange.to_dict` | دالة |
| `بيبيفول_موديلس_API_نوع` | `pypevol.models.APIType` | دالة |
| `بيبيفول_موديلس_API_يليمينت` | `pypevol.models.APIElement` | دالة |
| `بيبيفول_موديلس_API_يليمينت_إلى_قاموس` | `pypevol.models.APIElement.to_dict` | دالة |
| `بيبيفول_موديلس_API_يليمينت_جلب_سيجناتور` | `pypevol.models.APIElement.get_signature` | دالة |
| `بيبيفول_موديلس_اناليسيس_نتيجة` | `pypevol.models.AnalysisResult` | دالة |
| `بيبيفول_موديلس_اناليسيس_نتيجة_إلى_جسون` | `pypevol.models.AnalysisResult.to_json` | دالة |
| `بيبيفول_موديلس_اناليسيس_نتيجة_إلى_قاموس` | `pypevol.models.AnalysisResult.to_dict` | دالة |
| `بيبيفول_موديلس_اناليسيس_نتيجة_جلب_ابي_تشانجيس` | `pypevol.models.AnalysisResult.get_api_changes` | دالة |
| `بيبيفول_موديلس_اناليسيس_نتيجة_جلب_ابي_ليفيسيكل` | `pypevol.models.AnalysisResult.get_api_lifecycle` | دالة |
| `بيبيفول_موديلس_اناليسيس_نتيجة_جلب_ابيس_حسب_اسم` | `pypevol.models.AnalysisResult.get_apis_by_name` | دالة |
| `بيبيفول_موديلس_اناليسيس_نتيجة_جلب_سوماري` | `pypevol.models.AnalysisResult.get_summary` | دالة |
| `بيبيفول_موديلس_اناليسيس_نتيجة_جلب_فيرسيون_ابيس` | `pypevol.models.AnalysisResult.get_version_apis` | دالة |
| `بيبيفول_موديلس_اناليسيس_نتيجة_جينيرات_سوماري` | `pypevol.models.AnalysisResult.generate_summary` | دالة |
| `بيبيفول_موديلس_اناليسيس_نتيجة_فروم_جسون` | `pypevol.models.AnalysisResult.from_json` | دالة |
| `بيبيفول_موديلس_اناليسيس_نتيجة_فروم_قاموس` | `pypevol.models.AnalysisResult.from_dict` | دالة |
| `بيبيفول_موديلس_تشانج_نوع` | `pypevol.models.ChangeType` | دالة |
| `بيبيفول_موديلس_فيرسيون_معلومات` | `pypevol.models.VersionInfo` | دالة |
| `بيبيفول_موديلس_فيرسيون_معلومات_إلى_قاموس` | `pypevol.models.VersionInfo.to_dict` | دالة |
| `بيبيفول_وتيلس_بارس_حجم` | `pypevol.utils.parse_size` | دالة |
| `بيبيفول_وتيلس_جلب_افتراضي_إعداد` | `pypevol.utils.get_default_config` | دالة |
| `بيبيفول_وتيلس_جلب_ذاكرة_مؤقتة_حجم` | `pypevol.utils.get_cache_size` | دالة |
| `بيبيفول_وتيلس_حمّل_إعداد` | `pypevol.utils.load_config` | دالة |
| `بيبيفول_وتيلس_ديب_ميرج` | `pypevol.utils.deep_merge` | دالة |
| `بيبيفول_وتيلس_سيتوب_تسجيل` | `pypevol.utils.setup_logging` | دالة |
| `بيبيفول_وتيلس_فاليدات_باكاج_اسم` | `pypevol.utils.validate_package_name` | دالة |
| `بيبيفول_وتيلس_فورمات_حجم` | `pypevol.utils.format_size` | دالة |
| `بيبيفول_وتيلس_كلين_ذاكرة_مؤقتة_حسب_حجم` | `pypevol.utils.clean_cache_by_size` | دالة |
| `بيبيفول_وتيلس_كلينوب_ديريكتوري` | `pypevol.utils.cleanup_directory` | دالة |
| `بيبيفول_وتيلس_ميرج_ويث_ديفاولتس` | `pypevol.utils.merge_with_defaults` | دالة |
| `بيبيفول_وتيلس_نورماليز_فيرسيون` | `pypevol.utils.normalize_version` | دالة |
| `بيبيفول_وتيلس_ينسور_ديريكتوري` | `pypevol.utils.ensure_directory` | دالة |

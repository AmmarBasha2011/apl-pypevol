"""مولّد تلقائياً — مكتبة pypevol لـ APL.

مكتبة pypevol للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pypevol، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYPEVOL_FUNCS = {
    "بيبيفول_اناليزير_باكاج_اناليزير": "pypevol.analyzer.PackageAnalyzer",
    "بيبيفول_اناليزير_باكاج_اناليزير_اناليز_باكاج": "pypevol.analyzer.PackageAnalyzer.analyze_package",
    "بيبيفول_اناليزير_باكاج_اناليزير_جلب_باكاج_فيرسيونس": "pypevol.analyzer.PackageAnalyzer.get_package_versions",
    "بيبيفول_بارسير_API_فيسيتور": "pypevol.parser.APIVisitor",
    "بيبيفول_بارسير_API_فيسيتور_فيسيت_اسيجن": "pypevol.parser.APIVisitor.visit_Assign",
    "بيبيفول_بارسير_API_فيسيتور_فيسيت_اسينك_فونكتيون_ديف": "pypevol.parser.APIVisitor.visit_AsyncFunctionDef",
    "بيبيفول_بارسير_API_فيسيتور_فيسيت_ان_اسيجن": "pypevol.parser.APIVisitor.visit_AnnAssign",
    "بيبيفول_بارسير_API_فيسيتور_فيسيت_فونكتيون_ديف": "pypevol.parser.APIVisitor.visit_FunctionDef",
    "بيبيفول_بارسير_API_فيسيتور_فيسيت_كلاس_ديف": "pypevol.parser.APIVisitor.visit_ClassDef",
    "بيبيفول_بارسير_بارس_كونتيكست": "pypevol.parser.ParseContext",
    "بيبيفول_بارسير_ساورك_بارسير": "pypevol.parser.SourceParser",
    "بيبيفول_بارسير_ساورك_بارسير_بارس_باكاج": "pypevol.parser.SourceParser.parse_package",
    "بيبيفول_بارسير_ساورك_بارسير_بارس_ملف": "pypevol.parser.SourceParser.parse_file",
    "بيبيفول_ريبورتس_ريبورت_جينيراتور": "pypevol.reports.ReportGenerator",
    "بيبيفول_ريبورتس_ريبورت_جينيراتور_جينيرات_سينجل_باكاج_ريبورت": "pypevol.reports.ReportGenerator.generate_single_package_report",
    "بيبيفول_ريبورتس_ريبورت_جينيراتور_جينيرات_مولتي_باكاج_ريبورت": "pypevol.reports.ReportGenerator.generate_multi_package_report",
    "بيبيفول_فيتشير_بي_PI_فيتشير": "pypevol.fetcher.PyPIFetcher",
    "بيبيفول_فيتشير_بي_PI_فيتشير_جلب_باكاج_فيرسيونس": "pypevol.fetcher.PyPIFetcher.get_package_versions",
    "بيبيفول_فيتشير_بي_PI_فيتشير_جلب_باكاج_ميتاداتا": "pypevol.fetcher.PyPIFetcher.get_package_metadata",
    "بيبيفول_فيتشير_بي_PI_فيتشير_جلب_سبيسيفيك_فيرسيونس": "pypevol.fetcher.PyPIFetcher.get_specific_versions",
    "بيبيفول_فيتشير_بي_PI_فيتشير_جلب_فيرسيون_مدى": "pypevol.fetcher.PyPIFetcher.get_version_range",
    "بيبيفول_فيتشير_بي_PI_فيتشير_جلب_فيرسيون_معلومات": "pypevol.fetcher.PyPIFetcher.get_version_info",
    "بيبيفول_فيتشير_بي_PI_فيتشير_جلب_كل_فيرسيونس": "pypevol.fetcher.PyPIFetcher.get_all_versions",
    "بيبيفول_فيتشير_بي_PI_فيتشير_دونلود_اند_يكستراكت_فيرسيون": "pypevol.fetcher.PyPIFetcher.download_and_extract_version",
    "بيبيفول_فيتشير_بي_PI_فيتشير_دونلود_ملف": "pypevol.fetcher.PyPIFetcher.download_file",
    "بيبيفول_فيتشير_بي_PI_فيتشير_كلينوب_تيمب_فيليس": "pypevol.fetcher.PyPIFetcher.cleanup_temp_files",
    "بيبيفول_فيتشير_بي_PI_فيتشير_يكستراكت_باكاج": "pypevol.fetcher.PyPIFetcher.extract_package",
    "بيبيفول_موديلس_API_تشانج": "pypevol.models.APIChange",
    "بيبيفول_موديلس_API_تشانج_إلى_قاموس": "pypevol.models.APIChange.to_dict",
    "بيبيفول_موديلس_API_نوع": "pypevol.models.APIType",
    "بيبيفول_موديلس_API_يليمينت": "pypevol.models.APIElement",
    "بيبيفول_موديلس_API_يليمينت_إلى_قاموس": "pypevol.models.APIElement.to_dict",
    "بيبيفول_موديلس_API_يليمينت_جلب_سيجناتور": "pypevol.models.APIElement.get_signature",
    "بيبيفول_موديلس_اناليسيس_نتيجة": "pypevol.models.AnalysisResult",
    "بيبيفول_موديلس_اناليسيس_نتيجة_إلى_جسون": "pypevol.models.AnalysisResult.to_json",
    "بيبيفول_موديلس_اناليسيس_نتيجة_إلى_قاموس": "pypevol.models.AnalysisResult.to_dict",
    "بيبيفول_موديلس_اناليسيس_نتيجة_جلب_ابي_تشانجيس": "pypevol.models.AnalysisResult.get_api_changes",
    "بيبيفول_موديلس_اناليسيس_نتيجة_جلب_ابي_ليفيسيكل": "pypevol.models.AnalysisResult.get_api_lifecycle",
    "بيبيفول_موديلس_اناليسيس_نتيجة_جلب_ابيس_حسب_اسم": "pypevol.models.AnalysisResult.get_apis_by_name",
    "بيبيفول_موديلس_اناليسيس_نتيجة_جلب_سوماري": "pypevol.models.AnalysisResult.get_summary",
    "بيبيفول_موديلس_اناليسيس_نتيجة_جلب_فيرسيون_ابيس": "pypevol.models.AnalysisResult.get_version_apis",
    "بيبيفول_موديلس_اناليسيس_نتيجة_جينيرات_سوماري": "pypevol.models.AnalysisResult.generate_summary",
    "بيبيفول_موديلس_اناليسيس_نتيجة_فروم_جسون": "pypevol.models.AnalysisResult.from_json",
    "بيبيفول_موديلس_اناليسيس_نتيجة_فروم_قاموس": "pypevol.models.AnalysisResult.from_dict",
    "بيبيفول_موديلس_تشانج_نوع": "pypevol.models.ChangeType",
    "بيبيفول_موديلس_فيرسيون_معلومات": "pypevol.models.VersionInfo",
    "بيبيفول_موديلس_فيرسيون_معلومات_إلى_قاموس": "pypevol.models.VersionInfo.to_dict",
    "بيبيفول_وتيلس_بارس_حجم": "pypevol.utils.parse_size",
    "بيبيفول_وتيلس_جلب_افتراضي_إعداد": "pypevol.utils.get_default_config",
    "بيبيفول_وتيلس_جلب_ذاكرة_مؤقتة_حجم": "pypevol.utils.get_cache_size",
    "بيبيفول_وتيلس_حمّل_إعداد": "pypevol.utils.load_config",
    "بيبيفول_وتيلس_ديب_ميرج": "pypevol.utils.deep_merge",
    "بيبيفول_وتيلس_سيتوب_تسجيل": "pypevol.utils.setup_logging",
    "بيبيفول_وتيلس_فاليدات_باكاج_اسم": "pypevol.utils.validate_package_name",
    "بيبيفول_وتيلس_فورمات_حجم": "pypevol.utils.format_size",
    "بيبيفول_وتيلس_كلين_ذاكرة_مؤقتة_حسب_حجم": "pypevol.utils.clean_cache_by_size",
    "بيبيفول_وتيلس_كلينوب_ديريكتوري": "pypevol.utils.cleanup_directory",
    "بيبيفول_وتيلس_ميرج_ويث_ديفاولتس": "pypevol.utils.merge_with_defaults",
    "بيبيفول_وتيلس_نورماليز_فيرسيون": "pypevol.utils.normalize_version",
    "بيبيفول_وتيلس_ينسور_ديريكتوري": "pypevol.utils.ensure_directory",
}

PYPEVOL_CONSTS = {
}

IMPORT_MODULES = ['pypevol', 'pypevol.analyzer', 'pypevol.fetcher', 'pypevol.models', 'pypevol.parser', 'pypevol.reports', 'pypevol.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pypevol)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYPEVOL_HELP = [
    "# pypevol - مكتبة pypevol للغة APL",
]

_PYPEVOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pypevol_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYPEVOL_CONSTS:
        return PYPEVOL_CONSTS[word]
    if word in PYPEVOL_FUNCS:
        return PYPEVOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYPEVOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYPEVOL_TOKEN.sub(_pypevol_replace, text)

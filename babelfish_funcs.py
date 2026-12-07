"""مولّد تلقائياً — مكتبة babelfish لـ APL.

مكتبة babelfish للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية babelfish، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BABELFISH_FUNCS = {
    "بابيلفيش_سكريبت_سكريبت": "babelfish.script.Script",
    "بابيلفيش_سكريبت_يسو_سكريبت": "babelfish.script.IsoScript",
    "بابيلفيش_كاونتري_كاونتري": "babelfish.country.Country",
    "بابيلفيش_كاونتري_كاونتري_فرومكود": "babelfish.country.Country.fromcode",
    "بابيلفيش_كاونتري_كاونتري_كونفيرتير_ماناجير": "babelfish.country.CountryConverterManager",
    "بابيلفيش_كاونتري_كاونتري_ميتا": "babelfish.country.CountryMeta",
    "بابيلفيش_كاونتري_يسو_كاونتري": "babelfish.country.IsoCountry",
    "بابيلفيش_كومبات_تكرار_ينتري_بوينتس": "babelfish.compat.iter_entry_points",
    "بابيلفيش_كومبات_ريساورك_تدفق": "babelfish.compat.resource_stream",
    "بابيلفيش_كومبات_ينتري_بوينت": "babelfish.compat.EntryPoint",
    "بابيلفيش_كومبات_ينتري_بوينت_بارس": "babelfish.compat.EntryPoint.parse",
    "بابيلفيش_كومبات_ينتري_بوينت_ريسولف": "babelfish.compat.EntryPoint.resolve",
    "بابيلفيش_كونفيرتيرس_اسم_اسم_كونفيرتير": "babelfish.converters.name.NameConverter",
    "بابيلفيش_كونفيرتيرس_الفا_2_الفا_2_كونفيرتير": "babelfish.converters.alpha2.Alpha2Converter",
    "بابيلفيش_كونفيرتيرس_الفا_3_ب_الفا_3_B_كونفيرتير": "babelfish.converters.alpha3b.Alpha3BConverter",
    "بابيلفيش_كونفيرتيرس_الفا_3_ت_الفا_3_T_كونفيرتير": "babelfish.converters.alpha3t.Alpha3TConverter",
    "بابيلفيش_كونفيرتيرس_سكوب_سكوب_كونفيرتير": "babelfish.converters.scope.ScopeConverter",
    "بابيلفيش_كونفيرتيرس_سكوب_سكوب_كونفيرتير_كونفيرت": "babelfish.converters.scope.ScopeConverter.convert",
    "بابيلفيش_كونفيرتيرس_كاس_ينسينسيتيف_قاموس": "babelfish.converters.CaseInsensitiveDict",
    "بابيلفيش_كونفيرتيرس_كاس_ينسينسيتيف_قاموس_انسخ": "babelfish.converters.CaseInsensitiveDict.copy",
    "بابيلفيش_كونفيرتيرس_كاس_ينسينسيتيف_قاموس_لوير_عناصر": "babelfish.converters.CaseInsensitiveDict.lower_items",
    "بابيلفيش_كونفيرتيرس_كاونتري_اعكس_كونفيرتير": "babelfish.converters.CountryReverseConverter",
    "بابيلفيش_كونفيرتيرس_كاونتري_اعكس_كونفيرتير_اعكس": "babelfish.converters.CountryReverseConverter.reverse",
    "بابيلفيش_كونفيرتيرس_كاونتري_كونفيرتير": "babelfish.converters.CountryConverter",
    "بابيلفيش_كونفيرتيرس_كاونتري_كونفيرتير_كونفيرت": "babelfish.converters.CountryConverter.convert",
    "بابيلفيش_كونفيرتيرس_كاونترينام_كاونتري_اسم_كونفيرتير": "babelfish.converters.countryname.CountryNameConverter",
    "بابيلفيش_كونفيرتيرس_كاونترينام_كاونتري_اسم_كونفيرتير_اعكس": "babelfish.converters.countryname.CountryNameConverter.reverse",
    "بابيلفيش_كونفيرتيرس_كاونترينام_كاونتري_اسم_كونفيرتير_كونفيرت": "babelfish.converters.countryname.CountryNameConverter.convert",
    "بابيلفيش_كونفيرتيرس_كونفيرتير_ماناجير": "babelfish.converters.ConverterManager",
    "بابيلفيش_كونفيرتيرس_كونفيرتير_ماناجير_ريجيستير": "babelfish.converters.ConverterManager.register",
    "بابيلفيش_كونفيرتيرس_كونفيرتير_ماناجير_ونريجيستير": "babelfish.converters.ConverterManager.unregister",
    "بابيلفيش_كونفيرتيرس_لانجواج_اعكس_كونفيرتير": "babelfish.converters.LanguageReverseConverter",
    "بابيلفيش_كونفيرتيرس_لانجواج_اعكس_كونفيرتير_اعكس": "babelfish.converters.LanguageReverseConverter.reverse",
    "بابيلفيش_كونفيرتيرس_لانجواج_كونفيرتير": "babelfish.converters.LanguageConverter",
    "بابيلفيش_كونفيرتيرس_لانجواج_كونفيرتير_كونفيرت": "babelfish.converters.LanguageConverter.convert",
    "بابيلفيش_كونفيرتيرس_لانجواج_يكويفالينك_كونفيرتير": "babelfish.converters.LanguageEquivalenceConverter",
    "بابيلفيش_كونفيرتيرس_لانجواج_يكويفالينك_كونفيرتير_اعكس": "babelfish.converters.LanguageEquivalenceConverter.reverse",
    "بابيلفيش_كونفيرتيرس_لانجواج_يكويفالينك_كونفيرتير_كونفيرت": "babelfish.converters.LanguageEquivalenceConverter.convert",
    "بابيلفيش_كونفيرتيرس_نوع_لانجواج_نوع_كونفيرتير": "babelfish.converters.type.LanguageTypeConverter",
    "بابيلفيش_كونفيرتيرس_نوع_لانجواج_نوع_كونفيرتير_كونفيرت": "babelfish.converters.type.LanguageTypeConverter.convert",
    "بابيلفيش_كونفيرتيرس_وبينسوبتيتليس_افتح_سوبتيتليس_كونفيرتير": "babelfish.converters.opensubtitles.OpenSubtitlesConverter",
    "بابيلفيش_كونفيرتيرس_وبينسوبتيتليس_افتح_سوبتيتليس_كونفيرتير_اعكس": "babelfish.converters.opensubtitles.OpenSubtitlesConverter.reverse",
    "بابيلفيش_كونفيرتيرس_وبينسوبتيتليس_افتح_سوبتيتليس_كونفيرتير_كونفيرت": "babelfish.converters.opensubtitles.OpenSubtitlesConverter.convert",
    "بابيلفيش_لانجواج_لانجواج": "babelfish.language.Language",
    "بابيلفيش_لانجواج_لانجواج_فرومكود": "babelfish.language.Language.fromcode",
    "بابيلفيش_لانجواج_لانجواج_فروميتف": "babelfish.language.Language.fromietf",
    "بابيلفيش_لانجواج_لانجواج_كونفيرتير_ماناجير": "babelfish.language.LanguageConverterManager",
    "بابيلفيش_لانجواج_لانجواج_ميتا": "babelfish.language.LanguageMeta",
    "بابيلفيش_لانجواج_يسو_لانجواج": "babelfish.language.IsoLanguage",
    "بابيلفيش_يكسيبتيونس_خطأ": "babelfish.exceptions.Error",
    "بابيلفيش_يكسيبتيونس_كاونتري_اعكس_خطأ": "babelfish.exceptions.CountryReverseError",
    "بابيلفيش_يكسيبتيونس_كاونتري_خطأ": "babelfish.exceptions.CountryError",
    "بابيلفيش_يكسيبتيونس_كاونتري_كونفيرت_خطأ": "babelfish.exceptions.CountryConvertError",
    "بابيلفيش_يكسيبتيونس_لانجواج_اعكس_خطأ": "babelfish.exceptions.LanguageReverseError",
    "بابيلفيش_يكسيبتيونس_لانجواج_خطأ": "babelfish.exceptions.LanguageError",
    "بابيلفيش_يكسيبتيونس_لانجواج_كونفيرت_خطأ": "babelfish.exceptions.LanguageConvertError",
}

BABELFISH_CONSTS = {
    "بابيلفيش_كونفيرتيرس_اسم_اسم_كونفيرتير_CASE_سينسيتيف": "babelfish.converters.name.NameConverter.CASE_SENSITIVE",
    "بابيلفيش_كونفيرتيرس_الفا_2_الفا_2_كونفيرتير_CASE_سينسيتيف": "babelfish.converters.alpha2.Alpha2Converter.CASE_SENSITIVE",
    "بابيلفيش_كونفيرتيرس_الفا_3_ب_الفا_3_B_كونفيرتير_CASE_سينسيتيف": "babelfish.converters.alpha3b.Alpha3BConverter.CASE_SENSITIVE",
    "بابيلفيش_كونفيرتيرس_الفا_3_ت_الفا_3_T_كونفيرتير_CASE_سينسيتيف": "babelfish.converters.alpha3t.Alpha3TConverter.CASE_SENSITIVE",
    "بابيلفيش_كونفيرتيرس_لانجواج_يكويفالينك_كونفيرتير_CASE_سينسيتيف": "babelfish.converters.LanguageEquivalenceConverter.CASE_SENSITIVE",
}

IMPORT_MODULES = ['babelfish', 'babelfish.compat', 'babelfish.converters', 'babelfish.converters.alpha2', 'babelfish.converters.alpha3b', 'babelfish.converters.alpha3t', 'babelfish.converters.countryname', 'babelfish.converters.name', 'babelfish.converters.opensubtitles', 'babelfish.converters.scope', 'babelfish.converters.type', 'babelfish.country', 'babelfish.exceptions', 'babelfish.language', 'babelfish.script']
IMPORT_CHECK = r"(?<![\w.])(?:babelfish)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BABELFISH_HELP = [
    "# babelfish - مكتبة babelfish للغة APL",
]

_BABELFISH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _babelfish_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BABELFISH_CONSTS:
        return BABELFISH_CONSTS[word]
    if word in BABELFISH_FUNCS:
        return BABELFISH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BABELFISH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BABELFISH_TOKEN.sub(_babelfish_replace, text)

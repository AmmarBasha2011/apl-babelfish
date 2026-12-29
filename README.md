Last updated: 2026-12-07

# مكتبة babelfish للغة APL

مكتبة babelfish للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `babelfish`.

## التثبيت

```
عمار مكتبة تحميل babelfish
```

أو من داخل مشروعك:

```apl
استورد babelfish
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `babelfish`، فلازم تكون متسطبة:

```
pip install babelfish
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 56، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بابيلفيش_سكريبت_سكريبت` | `babelfish.script.Script` | دالة |
| `بابيلفيش_سكريبت_يسو_سكريبت` | `babelfish.script.IsoScript` | دالة |
| `بابيلفيش_كاونتري_كاونتري` | `babelfish.country.Country` | دالة |
| `بابيلفيش_كاونتري_كاونتري_فرومكود` | `babelfish.country.Country.fromcode` | دالة |
| `بابيلفيش_كاونتري_كاونتري_كونفيرتير_ماناجير` | `babelfish.country.CountryConverterManager` | دالة |
| `بابيلفيش_كاونتري_كاونتري_ميتا` | `babelfish.country.CountryMeta` | دالة |
| `بابيلفيش_كاونتري_يسو_كاونتري` | `babelfish.country.IsoCountry` | دالة |
| `بابيلفيش_كومبات_تكرار_ينتري_بوينتس` | `babelfish.compat.iter_entry_points` | دالة |
| `بابيلفيش_كومبات_ريساورك_تدفق` | `babelfish.compat.resource_stream` | دالة |
| `بابيلفيش_كومبات_ينتري_بوينت` | `babelfish.compat.EntryPoint` | دالة |
| `بابيلفيش_كومبات_ينتري_بوينت_بارس` | `babelfish.compat.EntryPoint.parse` | دالة |
| `بابيلفيش_كومبات_ينتري_بوينت_ريسولف` | `babelfish.compat.EntryPoint.resolve` | دالة |
| `بابيلفيش_كونفيرتيرس_اسم_اسم_كونفيرتير` | `babelfish.converters.name.NameConverter` | دالة |
| `بابيلفيش_كونفيرتيرس_الفا_2_الفا_2_كونفيرتير` | `babelfish.converters.alpha2.Alpha2Converter` | دالة |
| `بابيلفيش_كونفيرتيرس_الفا_3_ب_الفا_3_B_كونفيرتير` | `babelfish.converters.alpha3b.Alpha3BConverter` | دالة |
| `بابيلفيش_كونفيرتيرس_الفا_3_ت_الفا_3_T_كونفيرتير` | `babelfish.converters.alpha3t.Alpha3TConverter` | دالة |
| `بابيلفيش_كونفيرتيرس_سكوب_سكوب_كونفيرتير` | `babelfish.converters.scope.ScopeConverter` | دالة |
| `بابيلفيش_كونفيرتيرس_سكوب_سكوب_كونفيرتير_كونفيرت` | `babelfish.converters.scope.ScopeConverter.convert` | دالة |
| `بابيلفيش_كونفيرتيرس_كاس_ينسينسيتيف_قاموس` | `babelfish.converters.CaseInsensitiveDict` | دالة |
| `بابيلفيش_كونفيرتيرس_كاس_ينسينسيتيف_قاموس_انسخ` | `babelfish.converters.CaseInsensitiveDict.copy` | دالة |
| `بابيلفيش_كونفيرتيرس_كاس_ينسينسيتيف_قاموس_لوير_عناصر` | `babelfish.converters.CaseInsensitiveDict.lower_items` | دالة |
| `بابيلفيش_كونفيرتيرس_كاونتري_اعكس_كونفيرتير` | `babelfish.converters.CountryReverseConverter` | دالة |
| `بابيلفيش_كونفيرتيرس_كاونتري_اعكس_كونفيرتير_اعكس` | `babelfish.converters.CountryReverseConverter.reverse` | دالة |
| `بابيلفيش_كونفيرتيرس_كاونتري_كونفيرتير` | `babelfish.converters.CountryConverter` | دالة |
| `بابيلفيش_كونفيرتيرس_كاونتري_كونفيرتير_كونفيرت` | `babelfish.converters.CountryConverter.convert` | دالة |
| `بابيلفيش_كونفيرتيرس_كاونترينام_كاونتري_اسم_كونفيرتير` | `babelfish.converters.countryname.CountryNameConverter` | دالة |
| `بابيلفيش_كونفيرتيرس_كاونترينام_كاونتري_اسم_كونفيرتير_اعكس` | `babelfish.converters.countryname.CountryNameConverter.reverse` | دالة |
| `بابيلفيش_كونفيرتيرس_كاونترينام_كاونتري_اسم_كونفيرتير_كونفيرت` | `babelfish.converters.countryname.CountryNameConverter.convert` | دالة |
| `بابيلفيش_كونفيرتيرس_كونفيرتير_ماناجير` | `babelfish.converters.ConverterManager` | دالة |
| `بابيلفيش_كونفيرتيرس_كونفيرتير_ماناجير_ريجيستير` | `babelfish.converters.ConverterManager.register` | دالة |
| `بابيلفيش_كونفيرتيرس_كونفيرتير_ماناجير_ونريجيستير` | `babelfish.converters.ConverterManager.unregister` | دالة |
| `بابيلفيش_كونفيرتيرس_لانجواج_اعكس_كونفيرتير` | `babelfish.converters.LanguageReverseConverter` | دالة |
| `بابيلفيش_كونفيرتيرس_لانجواج_اعكس_كونفيرتير_اعكس` | `babelfish.converters.LanguageReverseConverter.reverse` | دالة |
| `بابيلفيش_كونفيرتيرس_لانجواج_كونفيرتير` | `babelfish.converters.LanguageConverter` | دالة |
| `بابيلفيش_كونفيرتيرس_لانجواج_كونفيرتير_كونفيرت` | `babelfish.converters.LanguageConverter.convert` | دالة |
| `بابيلفيش_كونفيرتيرس_لانجواج_يكويفالينك_كونفيرتير` | `babelfish.converters.LanguageEquivalenceConverter` | دالة |
| `بابيلفيش_كونفيرتيرس_لانجواج_يكويفالينك_كونفيرتير_اعكس` | `babelfish.converters.LanguageEquivalenceConverter.reverse` | دالة |
| `بابيلفيش_كونفيرتيرس_لانجواج_يكويفالينك_كونفيرتير_كونفيرت` | `babelfish.converters.LanguageEquivalenceConverter.convert` | دالة |
| `بابيلفيش_كونفيرتيرس_نوع_لانجواج_نوع_كونفيرتير` | `babelfish.converters.type.LanguageTypeConverter` | دالة |
| `بابيلفيش_كونفيرتيرس_نوع_لانجواج_نوع_كونفيرتير_كونفيرت` | `babelfish.converters.type.LanguageTypeConverter.convert` | دالة |
| `بابيلفيش_كونفيرتيرس_وبينسوبتيتليس_افتح_سوبتيتليس_كونفيرتير` | `babelfish.converters.opensubtitles.OpenSubtitlesConverter` | دالة |
| `بابيلفيش_كونفيرتيرس_وبينسوبتيتليس_افتح_سوبتيتليس_كونفيرتير_اعكس` | `babelfish.converters.opensubtitles.OpenSubtitlesConverter.reverse` | دالة |
| `بابيلفيش_كونفيرتيرس_وبينسوبتيتليس_افتح_سوبتيتليس_كونفيرتير_كونفيرت` | `babelfish.converters.opensubtitles.OpenSubtitlesConverter.convert` | دالة |
| `بابيلفيش_لانجواج_لانجواج` | `babelfish.language.Language` | دالة |
| `بابيلفيش_لانجواج_لانجواج_فرومكود` | `babelfish.language.Language.fromcode` | دالة |
| `بابيلفيش_لانجواج_لانجواج_فروميتف` | `babelfish.language.Language.fromietf` | دالة |
| `بابيلفيش_لانجواج_لانجواج_كونفيرتير_ماناجير` | `babelfish.language.LanguageConverterManager` | دالة |
| `بابيلفيش_لانجواج_لانجواج_ميتا` | `babelfish.language.LanguageMeta` | دالة |
| `بابيلفيش_لانجواج_يسو_لانجواج` | `babelfish.language.IsoLanguage` | دالة |
| `بابيلفيش_يكسيبتيونس_خطأ` | `babelfish.exceptions.Error` | دالة |
| `بابيلفيش_يكسيبتيونس_كاونتري_اعكس_خطأ` | `babelfish.exceptions.CountryReverseError` | دالة |
| `بابيلفيش_يكسيبتيونس_كاونتري_خطأ` | `babelfish.exceptions.CountryError` | دالة |
| `بابيلفيش_يكسيبتيونس_كاونتري_كونفيرت_خطأ` | `babelfish.exceptions.CountryConvertError` | دالة |
| `بابيلفيش_يكسيبتيونس_لانجواج_اعكس_خطأ` | `babelfish.exceptions.LanguageReverseError` | دالة |
| `بابيلفيش_يكسيبتيونس_لانجواج_خطأ` | `babelfish.exceptions.LanguageError` | دالة |
| `بابيلفيش_يكسيبتيونس_لانجواج_كونفيرت_خطأ` | `babelfish.exceptions.LanguageConvertError` | دالة |
| `بابيلفيش_كونفيرتيرس_اسم_اسم_كونفيرتير_CASE_سينسيتيف` | `babelfish.converters.name.NameConverter.CASE_SENSITIVE` | ثابت |
| `بابيلفيش_كونفيرتيرس_الفا_2_الفا_2_كونفيرتير_CASE_سينسيتيف` | `babelfish.converters.alpha2.Alpha2Converter.CASE_SENSITIVE` | ثابت |
| `بابيلفيش_كونفيرتيرس_الفا_3_ب_الفا_3_B_كونفيرتير_CASE_سينسيتيف` | `babelfish.converters.alpha3b.Alpha3BConverter.CASE_SENSITIVE` | ثابت |
| `بابيلفيش_كونفيرتيرس_الفا_3_ت_الفا_3_T_كونفيرتير_CASE_سينسيتيف` | `babelfish.converters.alpha3t.Alpha3TConverter.CASE_SENSITIVE` | ثابت |
| `بابيلفيش_كونفيرتيرس_لانجواج_يكويفالينك_كونفيرتير_CASE_سينسيتيف` | `babelfish.converters.LanguageEquivalenceConverter.CASE_SENSITIVE` | ثابت |

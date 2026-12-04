# مكتبة expecttest للغة APL

مكتبة expecttest للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `expecttest`.

## التثبيت

```
عمار مكتبة تحميل expecttest
```

أو من داخل مشروعك:

```apl
استورد expecttest
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `expecttest`، فلازم تكون متسطبة:

```
pip install expecttest
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 23، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكسبيكتيست_اسيرت_يق` | `expecttest.assert_eq` | دالة |
| `يكسبيكتيست_اسيرت_يكسبيكتيد_ينلين` | `expecttest.assert_expected_inline` | دالة |
| `يكسبيكتيست_الترتيب_سطر` | `expecttest.nth_line` | دالة |
| `يكسبيكتيست_الترتيب_يول` | `expecttest.nth_eol` | دالة |
| `يكسبيكتيست_بوسيتيون_معلومات` | `expecttest.PositionInfo` | دالة |
| `يكسبيكتيست_تيست_كاس` | `expecttest.TestCase` | دالة |
| `يكسبيكتيست_تيست_كاس_اسيرت_مولتي_سطر_يكوال_ميب_كب_ستاك` | `expecttest.TestCase.assertMultiLineEqualMaybeCppStack` | دالة |
| `يكسبيكتيست_تيست_كاس_اسيرت_يكسبيكتيد_ريسيس_ينلين` | `expecttest.TestCase.assertExpectedRaisesInline` | دالة |
| `يكسبيكتيست_تيست_كاس_اسيرت_يكسبيكتيد_ينلين` | `expecttest.TestCase.assertExpectedInline` | دالة |
| `يكسبيكتيست_تيست_كاس_سوبستيتوت_يكسبيكتيد` | `expecttest.TestCase.substituteExpected` | دالة |
| `يكسبيكتيست_ريبلاك_كثير` | `expecttest.replace_many` | دالة |
| `يكسبيكتيست_ريبلاك_نص_ليتيرال` | `expecttest.replace_string_literal` | دالة |
| `يكسبيكتيست_نورماليز_نل` | `expecttest.normalize_nl` | دالة |
| `يكسبيكتيست_وك_فور_راو_تريبل_كوتيد_نص` | `expecttest.ok_for_raw_triple_quoted_string` | دالة |
| `يكسبيكتيست_يديت_هيستوري` | `expecttest.EditHistory` | دالة |
| `يكسبيكتيست_يديت_هيستوري_ادجوست_لينينو` | `expecttest.EditHistory.adjust_lineno` | دالة |
| `يكسبيكتيست_يديت_هيستوري_ريكورد_يديت` | `expecttest.EditHistory.record_edit` | دالة |
| `يكسبيكتيست_يديت_هيستوري_ريلود_ملف` | `expecttest.EditHistory.reload_file` | دالة |
| `يكسبيكتيست_يديت_هيستوري_سين_ملف` | `expecttest.EditHistory.seen_file` | دالة |
| `يكسبيكتيست_يديت_هيستوري_سين_يديت` | `expecttest.EditHistory.seen_edit` | دالة |
| `يكسبيكتيست_يسكاب_تريلينج_كوت` | `expecttest.escape_trailing_quote` | دالة |
| `يكسبيكتيست_يكسبيكت` | `expecttest.Expect` | دالة |
| `يكسبيكتيست_يكسبيكت_اسيرت_يكسبيكتيد` | `expecttest.Expect.assert_expected` | دالة |
| `يكسبيكتيست_لينينو_AT_START` | `expecttest.LINENO_AT_START` | ثابت |

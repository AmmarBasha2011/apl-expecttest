"""مولّد تلقائياً — مكتبة expecttest لـ APL.

مكتبة expecttest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية expecttest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EXPECTTEST_FUNCS = {
    "يكسبيكتيست_اسيرت_يق": "expecttest.assert_eq",
    "يكسبيكتيست_اسيرت_يكسبيكتيد_ينلين": "expecttest.assert_expected_inline",
    "يكسبيكتيست_الترتيب_سطر": "expecttest.nth_line",
    "يكسبيكتيست_الترتيب_يول": "expecttest.nth_eol",
    "يكسبيكتيست_بوسيتيون_معلومات": "expecttest.PositionInfo",
    "يكسبيكتيست_تيست_كاس": "expecttest.TestCase",
    "يكسبيكتيست_تيست_كاس_اسيرت_مولتي_سطر_يكوال_ميب_كب_ستاك": "expecttest.TestCase.assertMultiLineEqualMaybeCppStack",
    "يكسبيكتيست_تيست_كاس_اسيرت_يكسبيكتيد_ريسيس_ينلين": "expecttest.TestCase.assertExpectedRaisesInline",
    "يكسبيكتيست_تيست_كاس_اسيرت_يكسبيكتيد_ينلين": "expecttest.TestCase.assertExpectedInline",
    "يكسبيكتيست_تيست_كاس_سوبستيتوت_يكسبيكتيد": "expecttest.TestCase.substituteExpected",
    "يكسبيكتيست_ريبلاك_كثير": "expecttest.replace_many",
    "يكسبيكتيست_ريبلاك_نص_ليتيرال": "expecttest.replace_string_literal",
    "يكسبيكتيست_نورماليز_نل": "expecttest.normalize_nl",
    "يكسبيكتيست_وك_فور_راو_تريبل_كوتيد_نص": "expecttest.ok_for_raw_triple_quoted_string",
    "يكسبيكتيست_يديت_هيستوري": "expecttest.EditHistory",
    "يكسبيكتيست_يديت_هيستوري_ادجوست_لينينو": "expecttest.EditHistory.adjust_lineno",
    "يكسبيكتيست_يديت_هيستوري_ريكورد_يديت": "expecttest.EditHistory.record_edit",
    "يكسبيكتيست_يديت_هيستوري_ريلود_ملف": "expecttest.EditHistory.reload_file",
    "يكسبيكتيست_يديت_هيستوري_سين_ملف": "expecttest.EditHistory.seen_file",
    "يكسبيكتيست_يديت_هيستوري_سين_يديت": "expecttest.EditHistory.seen_edit",
    "يكسبيكتيست_يسكاب_تريلينج_كوت": "expecttest.escape_trailing_quote",
    "يكسبيكتيست_يكسبيكت": "expecttest.Expect",
    "يكسبيكتيست_يكسبيكت_اسيرت_يكسبيكتيد": "expecttest.Expect.assert_expected",
}

EXPECTTEST_CONSTS = {
    "يكسبيكتيست_لينينو_AT_START": "expecttest.LINENO_AT_START",
}

IMPORT_MODULES = ['expecttest']
IMPORT_CHECK = r"(?<![\w.])(?:expecttest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EXPECTTEST_HELP = [
    "# expecttest - مكتبة expecttest للغة APL",
]

_EXPECTTEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _expecttest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EXPECTTEST_CONSTS:
        return EXPECTTEST_CONSTS[word]
    if word in EXPECTTEST_FUNCS:
        return EXPECTTEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EXPECTTEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EXPECTTEST_TOKEN.sub(_expecttest_replace, text)

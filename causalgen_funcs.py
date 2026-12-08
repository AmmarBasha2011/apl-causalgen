"""مولّد تلقائياً — مكتبة causalgen لـ APL.

مكتبة causalgen للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية causalgen، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CAUSALGEN_FUNCS = {
    "كاوسالجين_جينيراتور_جينيراتور": "causalgen.generator.Generator",
    "كاوسالجين_جينيراتور_جينيراتور_أسّي": "causalgen.generator.Generator.exponential",
    "كاوسالجين_جينيراتور_جينيراتور_بويسون": "causalgen.generator.Generator.poisson",
    "كاوسالجين_جينيراتور_جينيراتور_بينوميال": "causalgen.generator.Generator.binomial",
    "كاوسالجين_جينيراتور_جينيراتور_تشويك": "causalgen.generator.Generator.choice",
    "كاوسالجين_جينيراتور_جينيراتور_جينيرات": "causalgen.generator.Generator.generate",
    "كاوسالجين_جينيراتور_جينيراتور_جيوميتريك": "causalgen.generator.Generator.geometric",
    "كاوسالجين_جينيراتور_جينيراتور_ديسيندانت": "causalgen.generator.Generator.descendant",
    "كاوسالجين_جينيراتور_جينيراتور_ريسيت_سيد": "causalgen.generator.Generator.reset_seed",
    "كاوسالجين_جينيراتور_جينيراتور_فيسواليز": "causalgen.generator.Generator.visualize",
    "كاوسالجين_جينيراتور_جينيراتور_كوستوم": "causalgen.generator.Generator.custom",
    "كاوسالجين_جينيراتور_جينيراتور_كونستانت": "causalgen.generator.Generator.constant",
    "كاوسالجين_جينيراتور_جينيراتور_لوجنورمال": "causalgen.generator.Generator.lognormal",
    "كاوسالجين_جينيراتور_جينيراتور_نورمال": "causalgen.generator.Generator.normal",
    "كاوسالجين_جينيراتور_جينيراتور_نويس": "causalgen.generator.Generator.noise",
    "كاوسالجين_جينيراتور_جينيراتور_ونيفورم": "causalgen.generator.Generator.uniform",
    "كاوسالجين_جينيراتور_جينيراتور_ينتيجيرس": "causalgen.generator.Generator.integers",
    "كاوسالجين_فاريابليس_فاريابل": "causalgen.variables.Variable",
    "كاوسالجين_فاريابليس_فاريابل_اركتان": "causalgen.variables.Variable.arctan",
    "كاوسالجين_فاريابليس_فاريابل_اركتانه": "causalgen.variables.Variable.arctanh",
    "كاوسالجين_فاريابليس_فاريابل_اركسين": "causalgen.variables.Variable.arcsin",
    "كاوسالجين_فاريابليس_فاريابل_اركسينه": "causalgen.variables.Variable.arcsinh",
    "كاوسالجين_فاريابليس_فاريابل_اركوس": "causalgen.variables.Variable.arccos",
    "كاوسالجين_فاريابليس_فاريابل_اركوش": "causalgen.variables.Variable.arccosh",
    "كاوسالجين_فاريابليس_فاريابل_تان": "causalgen.variables.Variable.tan",
    "كاوسالجين_فاريابليس_فاريابل_تانه": "causalgen.variables.Variable.tanh",
    "كاوسالجين_فاريابليس_فاريابل_رينت": "causalgen.variables.Variable.rint",
    "كاوسالجين_فاريابليس_فاريابل_سجل": "causalgen.variables.Variable.log",
    "كاوسالجين_فاريابليس_فاريابل_سجل_10": "causalgen.variables.Variable.log10",
    "كاوسالجين_فاريابليس_فاريابل_سجل_1_ب": "causalgen.variables.Variable.log1p",
    "كاوسالجين_فاريابليس_فاريابل_سجل_2": "causalgen.variables.Variable.log2",
    "كاوسالجين_فاريابليس_فاريابل_سين": "causalgen.variables.Variable.sin",
    "كاوسالجين_فاريابليس_فاريابل_سينه": "causalgen.variables.Variable.sinh",
    "كاوسالجين_فاريابليس_فاريابل_كبرت": "causalgen.variables.Variable.cbrt",
    "كاوسالجين_فاريابليس_فاريابل_كوس": "causalgen.variables.Variable.cos",
    "كاوسالجين_فاريابليس_فاريابل_كوش": "causalgen.variables.Variable.cosh",
    "كاوسالجين_فاريابليس_فاريابل_يكسب": "causalgen.variables.Variable.exp",
    "كاوسالجين_فاريابليس_فاريابل_يكسب_2": "causalgen.variables.Variable.exp2",
    "كاوسالجين_فاريابليس_فاريابل_يكسبم_1": "causalgen.variables.Variable.expm1",
    "كاوسالجين_فاريابليس_نود": "causalgen.variables.Node",
    "كاوسالجين_فاريابليس_نود_امسح": "causalgen.variables.Node.clear",
    "كاوسالجين_فاريابليس_نود_عينة": "causalgen.variables.Node.sample",
    "كاوسالجين_فاريابليس_ينتيرميديات": "causalgen.variables.Intermediate",
}

CAUSALGEN_CONSTS = {
}

IMPORT_MODULES = ['causalgen', 'causalgen.generator', 'causalgen.variables']
IMPORT_CHECK = r"(?<![\w.])(?:causalgen)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CAUSALGEN_HELP = [
    "# causalgen - مكتبة causalgen للغة APL",
]

_CAUSALGEN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _causalgen_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CAUSALGEN_CONSTS:
        return CAUSALGEN_CONSTS[word]
    if word in CAUSALGEN_FUNCS:
        return CAUSALGEN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CAUSALGEN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CAUSALGEN_TOKEN.sub(_causalgen_replace, text)

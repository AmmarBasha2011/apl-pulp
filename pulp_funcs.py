"""مولّد تلقائياً — مكتبة pulp لـ APL.

التحسين الخطي.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pulp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PULP_FUNCS = {
    "بولب_ابيس_جلب_سولفير": "pulp.apis.getSolver",
    "بولب_ابيس_جلب_سولفير_فروم_جسون": "pulp.apis.getSolverFromJson",
    "بولب_ابيس_جلب_سولفير_فروم_قاموس": "pulp.apis.getSolverFromDict",
    "بولب_ابيس_قائمة_سولفيرس": "pulp.apis.listSolvers",
    "بولب_ابيس_كور_إلى_نص": "pulp.apis.core.to_string",
    "بولب_ابيس_كور_بولب_سولفير_خطأ": "pulp.apis.core.PulpSolverError",
    "بولب_ابيس_كور_جلب_ارتش": "pulp.apis.core.get_arch",
    "بولب_ابيس_كور_جلب_وبيراتينج_سيستيم": "pulp.apis.core.get_operating_system",
    "بولب_ابيس_كور_كتيبيس_اري_فيل": "pulp.apis.core.ctypesArrayFill",
    "بولب_ابيس_كور_كلوك": "pulp.apis.core.clock",
    "بولب_ابيس_كور_لب_سولفير": "pulp.apis.core.LpSolver",
    "بولب_ابيس_كور_لب_سولفير_CMD": "pulp.apis.core.LpSolver_CMD",
    "بولب_ابيس_كور_لب_سولفير_CMD_إنشاء_تمب_فيليس": "pulp.apis.core.LpSolver_CMD.create_tmp_files",
    "بولب_ابيس_كور_لب_سولفير_CMD_احذف_تمب_فيليس": "pulp.apis.core.LpSolver_CMD.delete_tmp_files",
    "بولب_ابيس_كور_لب_سولفير_CMD_افتراضي_مسار": "pulp.apis.core.LpSolver_CMD.defaultPath",
    "بولب_ابيس_كور_لب_سولفير_CMD_انسخ": "pulp.apis.core.LpSolver_CMD.copy",
    "بولب_ابيس_كور_لب_سولفير_CMD_جلب_بيب": "pulp.apis.core.LpSolver_CMD.get_pipe",
    "بولب_ابيس_كور_لب_سولفير_CMD_ضبط_تمب_دير": "pulp.apis.core.LpSolver_CMD.setTmpDir",
    "بولب_ابيس_كور_لب_سولفير_CMD_يكسيكوتابل": "pulp.apis.core.LpSolver_CMD.executable",
    "بولب_ابيس_كور_لب_سولفير_CMD_يكسيكوتابل_يكستينسيون": "pulp.apis.core.LpSolver_CMD.executableExtension",
    "بولب_ابيس_كور_لب_سولفير_إلى_جسون": "pulp.apis.core.LpSolver.toJson",
    "بولب_ابيس_كور_لب_سولفير_إلى_جسون_2": "pulp.apis.core.LpSolver.to_json",
    "بولب_ابيس_كور_لب_سولفير_إلى_قاموس": "pulp.apis.core.LpSolver.toDict",
    "بولب_ابيس_كور_لب_سولفير_إلى_قاموس_2": "pulp.apis.core.LpSolver.to_dict",
    "بولب_ابيس_كور_لب_سولفير_افيلابل": "pulp.apis.core.LpSolver.available",
    "بولب_ابيس_كور_لب_سولفير_اكتوال_ريسولف": "pulp.apis.core.LpSolver.actualResolve",
    "بولب_ابيس_كور_لب_سولفير_اكتوال_سولف": "pulp.apis.core.LpSolver.actualSolve",
    "بولب_ابيس_كور_لب_سولفير_انسخ": "pulp.apis.core.LpSolver.copy",
    "بولب_ابيس_كور_لب_سولفير_جلب_كبليكس_ستيل_اريس": "pulp.apis.core.LpSolver.getCplexStyleArrays",
    "بولب_ابيس_كور_لب_سولفير_سولف": "pulp.apis.core.LpSolver.solve",
    "بولب_سبارس_ماتريكس": "pulp.sparse.Matrix",
    "بولب_سبارس_ماتريكس_أضف": "pulp.sparse.Matrix.add",
    "بولب_سبارس_ماتريكس_ادكول": "pulp.sparse.Matrix.addcol",
    "بولب_سبارس_ماتريكس_جلب": "pulp.sparse.Matrix.get",
    "بولب_سبارس_ماتريكس_كول_باسيد_اريس": "pulp.sparse.Matrix.col_based_arrays",
    "بولب_كونستانتس_بولب_خطأ": "pulp.constants.PulpError",
    "بولب_مبس_لب_MPS": "pulp.mps_lp.MPS",
    "بولب_مبس_لب_MPS_باراميتيرس": "pulp.mps_lp.MPSParameters",
    "بولب_مبس_لب_MPS_باراميتيرس_فروم_قاموس": "pulp.mps_lp.MPSParameters.fromDict",
    "بولب_مبس_لب_MPS_فاريابل": "pulp.mps_lp.MPSVariable",
    "بولب_مبس_لب_MPS_فاريابل_فروم_قاموس": "pulp.mps_lp.MPSVariable.fromDict",
    "بولب_مبس_لب_MPS_فروم_قاموس": "pulp.mps_lp.MPS.fromDict",
    "بولب_مبس_لب_MPS_كونسترينت": "pulp.mps_lp.MPSConstraint",
    "بولب_مبس_لب_MPS_كونسترينت_فروم_قاموس": "pulp.mps_lp.MPSConstraint.fromDict",
    "بولب_مبس_لب_MPS_كويفيسينت": "pulp.mps_lp.MPSCoefficient",
    "بولب_مبس_لب_MPS_كويفيسينت_فروم_قاموس": "pulp.mps_lp.MPSCoefficient.fromDict",
    "بولب_مبس_لب_MPS_وبجيكتيف": "pulp.mps_lp.MPSObjective",
    "بولب_مبس_لب_MPS_وبجيكتيف_فروم_قاموس": "pulp.mps_lp.MPSObjective.fromDict",
    "بولب_مبس_لب_اقرأ_MPS": "pulp.mps_lp.readMPS",
    "بولب_مبس_لب_اكتب_LP": "pulp.mps_lp.writeLP",
    "بولب_مبس_لب_اكتب_MPS": "pulp.mps_lp.writeMPS",
    "بولب_وتيليتيس_اقرأ_تابل": "pulp.utilities.read_table",
    "بولب_وتيليتيس_البيرموتاتيونس": "pulp.utilities.allpermutations",
    "بولب_وتيليتيس_الكومبيناتيونس": "pulp.utilities.allcombinations",
    "بولب_وتيليتيس_ريساورك_كلوك": "pulp.utilities.resource_clock",
    "بولب_وتيليتيس_قسّم_قاموس": "pulp.utilities.splitDict",
    "بولب_وتيليتيس_قيمة": "pulp.utilities.value",
    "بولب_وتيليتيس_قيمة_ور_افتراضي": "pulp.utilities.valueOrDefault",
    "بولب_وتيليتيس_ماك_قاموس": "pulp.utilities.makeDict",
    "بولب_وتيليتيس_هل_رقم": "pulp.utilities.isNumber",
}

PULP_CONSTS = {
    "بولب_EPS": "pulp.EPS",
    "بولب_كونستانتس_EPS": "pulp.constants.EPS",
    "بولب_مبس_لب_TYPE_تشيكينج": "pulp.mps_lp.TYPE_CHECKING",
}

IMPORT_MODULES = ['pulp', 'pulp.apis', 'pulp.apis.choco', 'pulp.apis.clarabel', 'pulp.apis.coin', 'pulp.apis.copt', 'pulp.apis.core', 'pulp.apis.cplex', 'pulp.apis.cuopt', 'pulp.apis.glpk', 'pulp.apis.gurobi', 'pulp.apis.highs', 'pulp.apis.mipcl', 'pulp.apis.mosek', 'pulp.apis.ortools', 'pulp.apis.sas', 'pulp.apis.scip', 'pulp.apis.xpress', 'pulp.constants', 'pulp.core.linear', 'pulp.core.lp_affine_expression', 'pulp.core.lp_constraint', 'pulp.core.lp_problem', 'pulp.core.lp_stats', 'pulp.core.lp_variable', 'pulp.mps_lp', 'pulp.sparse', 'pulp.utilities']
IMPORT_CHECK = r"(?<![\w.])(?:pulp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PULP_HELP = [
    "# pulp - التحسين الخطي",
]

_PULP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pulp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PULP_CONSTS:
        return PULP_CONSTS[word]
    if word in PULP_FUNCS:
        return PULP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PULP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PULP_TOKEN.sub(_pulp_replace, text)

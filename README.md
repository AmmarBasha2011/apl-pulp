# مكتبة pulp للغة APL

التحسين الخطي. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pulp`.

## التثبيت

```
عمار مكتبة تحميل pulp
```

أو من داخل مشروعك:

```apl
استورد pulp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pulp`، فلازم تكون متسطبة:

```
pip install pulp
```

## الكلمات اللي بتضيفها

**63 عنصراً عربياً** (الدوال: 60، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بولب_ابيس_جلب_سولفير` | `pulp.apis.getSolver` | دالة |
| `بولب_ابيس_جلب_سولفير_فروم_جسون` | `pulp.apis.getSolverFromJson` | دالة |
| `بولب_ابيس_جلب_سولفير_فروم_قاموس` | `pulp.apis.getSolverFromDict` | دالة |
| `بولب_ابيس_قائمة_سولفيرس` | `pulp.apis.listSolvers` | دالة |
| `بولب_ابيس_كور_إلى_نص` | `pulp.apis.core.to_string` | دالة |
| `بولب_ابيس_كور_بولب_سولفير_خطأ` | `pulp.apis.core.PulpSolverError` | دالة |
| `بولب_ابيس_كور_جلب_ارتش` | `pulp.apis.core.get_arch` | دالة |
| `بولب_ابيس_كور_جلب_وبيراتينج_سيستيم` | `pulp.apis.core.get_operating_system` | دالة |
| `بولب_ابيس_كور_كتيبيس_اري_فيل` | `pulp.apis.core.ctypesArrayFill` | دالة |
| `بولب_ابيس_كور_كلوك` | `pulp.apis.core.clock` | دالة |
| `بولب_ابيس_كور_لب_سولفير` | `pulp.apis.core.LpSolver` | دالة |
| `بولب_ابيس_كور_لب_سولفير_CMD` | `pulp.apis.core.LpSolver_CMD` | دالة |
| `بولب_ابيس_كور_لب_سولفير_CMD_إنشاء_تمب_فيليس` | `pulp.apis.core.LpSolver_CMD.create_tmp_files` | دالة |
| `بولب_ابيس_كور_لب_سولفير_CMD_احذف_تمب_فيليس` | `pulp.apis.core.LpSolver_CMD.delete_tmp_files` | دالة |
| `بولب_ابيس_كور_لب_سولفير_CMD_افتراضي_مسار` | `pulp.apis.core.LpSolver_CMD.defaultPath` | دالة |
| `بولب_ابيس_كور_لب_سولفير_CMD_انسخ` | `pulp.apis.core.LpSolver_CMD.copy` | دالة |
| `بولب_ابيس_كور_لب_سولفير_CMD_جلب_بيب` | `pulp.apis.core.LpSolver_CMD.get_pipe` | دالة |
| `بولب_ابيس_كور_لب_سولفير_CMD_ضبط_تمب_دير` | `pulp.apis.core.LpSolver_CMD.setTmpDir` | دالة |
| `بولب_ابيس_كور_لب_سولفير_CMD_يكسيكوتابل` | `pulp.apis.core.LpSolver_CMD.executable` | دالة |
| `بولب_ابيس_كور_لب_سولفير_CMD_يكسيكوتابل_يكستينسيون` | `pulp.apis.core.LpSolver_CMD.executableExtension` | دالة |
| `بولب_ابيس_كور_لب_سولفير_إلى_جسون` | `pulp.apis.core.LpSolver.toJson` | دالة |
| `بولب_ابيس_كور_لب_سولفير_إلى_جسون_2` | `pulp.apis.core.LpSolver.to_json` | دالة |
| `بولب_ابيس_كور_لب_سولفير_إلى_قاموس` | `pulp.apis.core.LpSolver.toDict` | دالة |
| `بولب_ابيس_كور_لب_سولفير_إلى_قاموس_2` | `pulp.apis.core.LpSolver.to_dict` | دالة |
| `بولب_ابيس_كور_لب_سولفير_افيلابل` | `pulp.apis.core.LpSolver.available` | دالة |
| `بولب_ابيس_كور_لب_سولفير_اكتوال_ريسولف` | `pulp.apis.core.LpSolver.actualResolve` | دالة |
| `بولب_ابيس_كور_لب_سولفير_اكتوال_سولف` | `pulp.apis.core.LpSolver.actualSolve` | دالة |
| `بولب_ابيس_كور_لب_سولفير_انسخ` | `pulp.apis.core.LpSolver.copy` | دالة |
| `بولب_ابيس_كور_لب_سولفير_جلب_كبليكس_ستيل_اريس` | `pulp.apis.core.LpSolver.getCplexStyleArrays` | دالة |
| `بولب_ابيس_كور_لب_سولفير_سولف` | `pulp.apis.core.LpSolver.solve` | دالة |
| `بولب_سبارس_ماتريكس` | `pulp.sparse.Matrix` | دالة |
| `بولب_سبارس_ماتريكس_أضف` | `pulp.sparse.Matrix.add` | دالة |
| `بولب_سبارس_ماتريكس_ادكول` | `pulp.sparse.Matrix.addcol` | دالة |
| `بولب_سبارس_ماتريكس_جلب` | `pulp.sparse.Matrix.get` | دالة |
| `بولب_سبارس_ماتريكس_كول_باسيد_اريس` | `pulp.sparse.Matrix.col_based_arrays` | دالة |
| `بولب_كونستانتس_بولب_خطأ` | `pulp.constants.PulpError` | دالة |
| `بولب_مبس_لب_MPS` | `pulp.mps_lp.MPS` | دالة |
| `بولب_مبس_لب_MPS_باراميتيرس` | `pulp.mps_lp.MPSParameters` | دالة |
| `بولب_مبس_لب_MPS_باراميتيرس_فروم_قاموس` | `pulp.mps_lp.MPSParameters.fromDict` | دالة |
| `بولب_مبس_لب_MPS_فاريابل` | `pulp.mps_lp.MPSVariable` | دالة |
| `بولب_مبس_لب_MPS_فاريابل_فروم_قاموس` | `pulp.mps_lp.MPSVariable.fromDict` | دالة |
| `بولب_مبس_لب_MPS_فروم_قاموس` | `pulp.mps_lp.MPS.fromDict` | دالة |
| `بولب_مبس_لب_MPS_كونسترينت` | `pulp.mps_lp.MPSConstraint` | دالة |
| `بولب_مبس_لب_MPS_كونسترينت_فروم_قاموس` | `pulp.mps_lp.MPSConstraint.fromDict` | دالة |
| `بولب_مبس_لب_MPS_كويفيسينت` | `pulp.mps_lp.MPSCoefficient` | دالة |
| `بولب_مبس_لب_MPS_كويفيسينت_فروم_قاموس` | `pulp.mps_lp.MPSCoefficient.fromDict` | دالة |
| `بولب_مبس_لب_MPS_وبجيكتيف` | `pulp.mps_lp.MPSObjective` | دالة |
| `بولب_مبس_لب_MPS_وبجيكتيف_فروم_قاموس` | `pulp.mps_lp.MPSObjective.fromDict` | دالة |
| `بولب_مبس_لب_اقرأ_MPS` | `pulp.mps_lp.readMPS` | دالة |
| `بولب_مبس_لب_اكتب_LP` | `pulp.mps_lp.writeLP` | دالة |
| `بولب_مبس_لب_اكتب_MPS` | `pulp.mps_lp.writeMPS` | دالة |
| `بولب_وتيليتيس_اقرأ_تابل` | `pulp.utilities.read_table` | دالة |
| `بولب_وتيليتيس_البيرموتاتيونس` | `pulp.utilities.allpermutations` | دالة |
| `بولب_وتيليتيس_الكومبيناتيونس` | `pulp.utilities.allcombinations` | دالة |
| `بولب_وتيليتيس_ريساورك_كلوك` | `pulp.utilities.resource_clock` | دالة |
| `بولب_وتيليتيس_قسّم_قاموس` | `pulp.utilities.splitDict` | دالة |
| `بولب_وتيليتيس_قيمة` | `pulp.utilities.value` | دالة |
| `بولب_وتيليتيس_قيمة_ور_افتراضي` | `pulp.utilities.valueOrDefault` | دالة |
| `بولب_وتيليتيس_ماك_قاموس` | `pulp.utilities.makeDict` | دالة |
| `بولب_وتيليتيس_هل_رقم` | `pulp.utilities.isNumber` | دالة |
| `بولب_EPS` | `pulp.EPS` | ثابت |
| `بولب_كونستانتس_EPS` | `pulp.constants.EPS` | ثابت |
| `بولب_مبس_لب_TYPE_تشيكينج` | `pulp.mps_lp.TYPE_CHECKING` | ثابت |

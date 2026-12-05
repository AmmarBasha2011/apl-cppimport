"""مولّد تلقائياً — مكتبة cppimport لـ APL.

مكتبة cppimport للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cppimport، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CPPIMPORT_FUNCS = {
    "كبيمبورت_بويلد": "cppimport.build",
    "كبيمبورت_بويلد_فيليباث": "cppimport.build_filepath",
    "كبيمبورت_بويلد_كل": "cppimport.build_all",
    "كبيمبورت_بويلد_مودول_بويلد_مودول": "cppimport.build_module.build_module",
    "كبيمبورت_بويلد_مودول_بويلد_يمبورت_كب_يكست": "cppimport.build_module.BuildImportCppExt",
    "كبيمبورت_بويلد_مودول_بويلد_يمبورت_كب_يكست_انسخ_يكستينسيونس_إلى_ساورك": "cppimport.build_module.BuildImportCppExt.copy_extensions_to_source",
    "كبيمبورت_بويلد_مودول_يمبورت_كب_يكست": "cppimport.build_module.ImportCppExt",
    "كبيمبورت_تشيكسوم_تشيكسوم_ساف": "cppimport.checksum.checksum_save",
    "كبيمبورت_تشيكسوم_هل_تشيكسوم_فاليد": "cppimport.checksum.is_checksum_valid",
    "كبيمبورت_تورن_وف_صارم_بروتوتيبيس": "cppimport.turn_off_strict_prototypes",
    "كبيمبورت_تيمبلاتينج_بويلد_ارجس": "cppimport.templating.BuildArgs",
    "كبيمبورت_تيمبلاتينج_جلب_رينديريد_ساورك_فيليباث": "cppimport.templating.get_rendered_source_filepath",
    "كبيمبورت_تيمبلاتينج_سيتوب_بيبيند_11": "cppimport.templating.setup_pybind11",
    "كبيمبورت_تيمبلاتينج_شغّل_تيمبلاتينج": "cppimport.templating.run_templating",
    "كبيمبورت_جد_جد_مودول_كباث": "cppimport.find.find_module_cpppath",
    "كبيمبورت_ضبط_رتلد_أعلام": "cppimport.set_rtld_flags",
    "كبيمبورت_فورك_ريبويلد": "cppimport.force_rebuild",
    "كبيمبورت_فيليباثس_ماك_ابسولوت": "cppimport.filepaths.make_absolute",
    "كبيمبورت_يمب": "cppimport.imp",
    "كبيمبورت_يمب_فروم_فيليباث": "cppimport.imp_from_filepath",
    "كبيمبورت_يمبورت_هوك_هوك": "cppimport.import_hook.Hook",
    "كبيمبورت_يمبورت_هوك_هوك_جد_سبيك": "cppimport.import_hook.Hook.find_spec",
    "كبيمبورت_يمبورتير_أضف_إلى_سيس_مسار": "cppimport.importer.add_to_sys_path",
    "كبيمبورت_يمبورتير_بويلد_سافيلي": "cppimport.importer.build_safely",
    "كبيمبورت_يمبورتير_تري_حمّل": "cppimport.importer.try_load",
    "كبيمبورت_يمبورتير_تيمبلات_اند_بويلد": "cppimport.importer.template_and_build",
    "كبيمبورت_يمبورتير_جلب_مودول_اسم": "cppimport.importer.get_module_name",
    "كبيمبورت_يمبورتير_جلب_يكستينسيون_سوفيكس": "cppimport.importer.get_extension_suffix",
    "كبيمبورت_يمبورتير_حمّل_مودول": "cppimport.importer.load_module",
    "كبيمبورت_يمبورتير_سيتوب_مودول_بيانات": "cppimport.importer.setup_module_data",
    "كبيمبورت_يمبورتير_هل_بويلد_نيديد": "cppimport.importer.is_build_needed",
}

CPPIMPORT_CONSTS = {
}

IMPORT_MODULES = ['cppimport', 'cppimport.build_module', 'cppimport.checksum', 'cppimport.filepaths', 'cppimport.find', 'cppimport.import_hook', 'cppimport.importer', 'cppimport.templating']
IMPORT_CHECK = r"(?<![\w.])(?:cppimport)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CPPIMPORT_HELP = [
    "# cppimport - مكتبة cppimport للغة APL",
]

_CPPIMPORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cppimport_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CPPIMPORT_CONSTS:
        return CPPIMPORT_CONSTS[word]
    if word in CPPIMPORT_FUNCS:
        return CPPIMPORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CPPIMPORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CPPIMPORT_TOKEN.sub(_cppimport_replace, text)

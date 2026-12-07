"""مولّد تلقائياً — مكتبة ramp_packer لـ APL.

مكتبة RAMP للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية RAMP، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RAMP_PACKER_FUNCS = {
    "RAMP_إعداد_ضبط": "RAMP.config.set",
    "RAMP_إعداد_فرّغ": "RAMP.config.dump",
    "RAMP_باكير_ارتشيف": "RAMP.packer.archive",
    "RAMP_باكير_باكاج": "RAMP.packer.package",
    "RAMP_باكير_ضبط_ديفاولتس": "RAMP.packer.set_defaults",
    "RAMP_باكير_فيرسيون_إلى_سيمانتيك_فيرسيون": "RAMP.packer.version_to_semantic_version",
    "RAMP_باكير_ينيت_فروم_مانيفيست": "RAMP.packer.init_from_manifest",
    "RAMP_ديسبوسابليريديس_جلب_عشوائي_بورت": "RAMP.disposableredis.get_random_port",
    "RAMP_ديسبوسابليريديس_ديسبوسابل_ريديس": "RAMP.disposableredis.DisposableRedis",
    "RAMP_ديسبوسابليريديس_ديسبوسابل_ريديس_كلينت": "RAMP.disposableredis.DisposableRedis.client",
    "RAMP_رامب_جسون_نص_إلى_جسون": "RAMP.ramp.json_str_to_json",
    "RAMP_رامب_جسونس_نص_صف_إلى_جسونس_صف": "RAMP.ramp.jsons_str_tuple_to_jsons_tuple",
    "RAMP_رامب_فاصلة_سيبيراتيد_إلى_قائمة": "RAMP.ramp.comma_seperated_to_list",
    "RAMP_كوماندس_ديسكوفيري_ديسكوفير_مودوليس_كوماندس": "RAMP.commands_discovery.discover_modules_commands",
    "RAMP_كوماندس_ديسكوفيري_ريديس": "RAMP.commands_discovery.redis",
    "RAMP_كوماندس_ديسكوفيري_مودول": "RAMP.commands_discovery.Module",
    "RAMP_كوماندس_ديسكوفيري_مودول_أضف_كوماند": "RAMP.commands_discovery.Module.add_command",
    "RAMP_كوماندس_ديسكوفيري_مودول_كوماند": "RAMP.commands_discovery.ModuleCommand",
    "RAMP_كوماندس_ديسكوفيري_مودول_كوماند_إلى_قاموس": "RAMP.commands_discovery.ModuleCommand.to_dict",
    "RAMP_كومون_نورماليز_ديبيندينسيس": "RAMP.common.normalize_dependencies",
    "RAMP_كومون_يبرينت": "RAMP.common.eprint",
    "RAMP_مودول_ميتاداتا_إنشاء_افتراضي_ميتاداتا": "RAMP.module_metadata.create_default_metadata",
    "RAMP_مودول_ميتاداتا_جلب_كور_وس": "RAMP.module_metadata.get_curr_os",
    "RAMP_مودول_ميتاداتا_شا_256_تشيكسوم": "RAMP.module_metadata.sha256_checksum",
    "RAMP_ونباكير_ونباك": "RAMP.unpacker.unpack",
    "RAMP_ونباكير_ونباكير_باكاج_خطأ": "RAMP.unpacker.UnpackerPackageError",
}

RAMP_PACKER_CONSTS = {
    "RAMP_باكير_PIPE": "RAMP.packer.PIPE",
    "RAMP_ديسبوسابليريديس_REDIS_PATH_ينفار": "RAMP.disposableredis.REDIS_PATH_ENVVAR",
    "RAMP_رامب_فيرسيون": "RAMP.ramp.VERSION",
    "RAMP_فيرسيون_فيرسيون": "RAMP.version.VERSION",
    "RAMP_كوماندس_ديسكوفيري_OK": "RAMP.commands_discovery.OK",
    "RAMP_مودول_ميتاداتا_EMAIL": "RAMP.module_metadata.EMAIL",
    "RAMP_مودول_ميتاداتا_MIN_REDIS_PACK_فيرسيون": "RAMP.module_metadata.MIN_REDIS_PACK_VERSION",
    "RAMP_مودول_ميتاداتا_MIN_REDIS_فيرسيون": "RAMP.module_metadata.MIN_REDIS_VERSION",
    "RAMP_مودول_ميتاداتا_OS": "RAMP.module_metadata.OS",
    "RAMP_مودول_ميتاداتا_RAMP_فورمات_فيرسيون": "RAMP.module_metadata.RAMP_FORMAT_VERSION",
    "RAMP_مودول_ميتاداتا_إعداد_كوماند": "RAMP.module_metadata.CONFIG_COMMAND",
    "RAMP_مودول_ميتاداتا_ارتشيتيكتور": "RAMP.module_metadata.ARCHITECTURE",
    "RAMP_مودول_ميتاداتا_اوثور": "RAMP.module_metadata.AUTHOR",
    "RAMP_مودول_ميتاداتا_بيجستور_فيرسيون_2_سوبورت": "RAMP.module_metadata.BIGSTORE_VERSION_2_SUPPORT",
    "RAMP_مودول_ميتاداتا_ديسبلي_NAME": "RAMP.module_metadata.DISPLAY_NAME",
    "RAMP_مودول_ميتاداتا_ديسكريبتيون": "RAMP.module_metadata.DESCRIPTION",
    "RAMP_مودول_ميتاداتا_ديفكونتينير_PATH": "RAMP.module_metadata.DEVCONTAINER_PATH",
    "RAMP_مودول_ميتاداتا_كابابيليتي_NAME": "RAMP.module_metadata.CAPABILITY_NAME",
    "RAMP_مودول_ميتاداتا_كوماند_LINE_ARGS": "RAMP.module_metadata.COMMAND_LINE_ARGS",
    "RAMP_مودول_ميتاداتا_كومباتيبل_REDIS_فيرسيون": "RAMP.module_metadata.COMPATIBLE_REDIS_VERSION",
    "RAMP_مودول_ميتاداتا_ليسينس": "RAMP.module_metadata.LICENSE",
    "RAMP_مودول_ميتاداتا_مودول_NAME": "RAMP.module_metadata.MODULE_NAME",
    "RAMP_مودول_ميتاداتا_مودول_سيمانتيك_فيرسيون": "RAMP.module_metadata.MODULE_SEMANTIC_VERSION",
    "RAMP_مودول_ميتاداتا_مودول_فيرسيون": "RAMP.module_metadata.MODULE_VERSION",
    "RAMP_مودول_ميتاداتا_هوميباج": "RAMP.module_metadata.HOMEPAGE",
    "RAMP_ونباكير_ينفاليد_ميتاداتا": "RAMP.unpacker.INVALID_METADATA",
}

IMPORT_MODULES = ['RAMP', 'RAMP.commands_discovery', 'RAMP.common', 'RAMP.config', 'RAMP.disposableredis', 'RAMP.module_metadata', 'RAMP.packer', 'RAMP.ramp', 'RAMP.unpacker', 'RAMP.version']
IMPORT_CHECK = r"(?<![\w.])(?:RAMP)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RAMP_PACKER_HELP = [
    "# ramp_packer - مكتبة RAMP للغة APL",
]

_RAMP_PACKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ramp_packer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RAMP_PACKER_CONSTS:
        return RAMP_PACKER_CONSTS[word]
    if word in RAMP_PACKER_FUNCS:
        return RAMP_PACKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RAMP_PACKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RAMP_PACKER_TOKEN.sub(_ramp_packer_replace, text)

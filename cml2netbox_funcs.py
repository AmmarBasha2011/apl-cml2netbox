"""مولّد تلقائياً — مكتبة cml2netbox لـ APL.

مكتبة cml2netbox_pkg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cml2netbox_pkg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CML2NETBOX_FUNCS = {
    "كمل_2_نيتبوكس_بكج_كلي_تسجيل_جلب_لوجير": "cml2netbox_pkg.cli_logging.get_logger",
    "كمل_2_نيتبوكس_بكج_كلي_تسجيل_سيتوب_تسجيل": "cml2netbox_pkg.cli_logging.setup_logging",
    "كمل_2_نيتبوكس_بكج_كلي_وتيليتيس_إعداد": "cml2netbox_pkg.cli_utilities.Config",
    "كمل_2_نيتبوكس_بكج_كلي_وتيليتيس_إعداد_حدّث_فروم_كليك_بارامس": "cml2netbox_pkg.cli_utilities.Config.update_from_click_params",
    "كمل_2_نيتبوكس_بكج_كلي_وتيليتيس_إعداد_حدّث_لاب_إعداد": "cml2netbox_pkg.cli_utilities.Config.update_lab_config",
    "كمل_2_نيتبوكس_بكج_كلي_وتيليتيس_إعداد_فاليدات": "cml2netbox_pkg.cli_utilities.Config.validate",
    "كمل_2_نيتبوكس_بكج_كلي_وتيليتيس_جلب_إعداد_قيمة": "cml2netbox_pkg.cli_utilities.get_config_value",
    "كمل_2_نيتبوكس_بكج_كلي_وتيليتيس_حمّل_ينف_ملف": "cml2netbox_pkg.cli_utilities.load_env_file",
    "كمل_2_نيتبوكس_بكج_كلي_وتيليتيس_فاليدات_إعداد_ور_ابورت": "cml2netbox_pkg.cli_utilities.validate_config_or_abort",
    "كمل_2_نيتبوكس_بكج_كمل_هيلبيرس_برينت_نود_ديفينيتيونس_سوماري": "cml2netbox_pkg.cml_helpers.print_node_definitions_summary",
    "كمل_2_نيتبوكس_بكج_كمل_هيلبيرس_برينت_نود_معلومات": "cml2netbox_pkg.cml_helpers.print_node_info",
    "كمل_2_نيتبوكس_بكج_كمل_هيلبيرس_جلب_كل_نود_ديفينيتيونس": "cml2netbox_pkg.cml_helpers.get_all_node_definitions",
    "كمل_2_نيتبوكس_بكج_كمل_هيلبيرس_جلب_لاب": "cml2netbox_pkg.cml_helpers.get_lab",
    "كمل_2_نيتبوكس_بكج_كمل_هيلبيرس_جلب_نود_ديفينيتيون_حسب_يد": "cml2netbox_pkg.cml_helpers.get_node_definition_by_id",
    "كمل_2_نيتبوكس_بكج_كمل_هيلبيرس_قائمة_نود_ديفينيتيون_يدس": "cml2netbox_pkg.cml_helpers.list_node_definition_ids",
    "كمل_2_نيتبوكس_بكج_نيتبوكس_هيلبيرس_إنشاء_ديفيك_ينتيرفاك_فروم_كمل_نود": "cml2netbox_pkg.netbox_helpers.create_device_interface_from_cml_node",
    "كمل_2_نيتبوكس_بكج_نيتبوكس_هيلبيرس_إنشاء_نب_ديفيك_نوع": "cml2netbox_pkg.netbox_helpers.create_nb_device_type",
    "كمل_2_نيتبوكس_بكج_نيتبوكس_هيلبيرس_جلب_ور_إنشاء_ديفيك_فروم_كمل_نود": "cml2netbox_pkg.netbox_helpers.get_or_create_device_from_cml_node",
    "كمل_2_نيتبوكس_بكج_نيتبوكس_هيلبيرس_جلب_ور_إنشاء_سيت": "cml2netbox_pkg.netbox_helpers.get_or_create_site",
    "كمل_2_نيتبوكس_بكج_نيتبوكس_هيلبيرس_جلب_ور_إنشاء_مانوفاكتورير": "cml2netbox_pkg.netbox_helpers.get_or_create_manufacturer",
    "كمل_2_نيتبوكس_بكج_نيتبوكس_هيلبيرس_حدّث_بريماري_يبف_4_ادريس_فروم_كمل_نود": "cml2netbox_pkg.netbox_helpers.update_primary_ipv4_address_from_cml_node",
    "كمل_2_نيتبوكس_بكج_نيتبوكس_هيلبيرس_حدّث_ديفيك_ينتيرفاسيس_فروم_كمل_نود": "cml2netbox_pkg.netbox_helpers.update_device_interfaces_from_cml_node",
    "كمل_2_نيتبوكس_بكج_نيتبوكس_هيلبيرس_كونيكت_كابليس_فروم_كمل_نود": "cml2netbox_pkg.netbox_helpers.connect_cables_from_cml_node",
    "كمل_2_نيتبوكس_بكج_هيلبيرس_بروسيس_نيتورك_ينتيرفاك_اسم": "cml2netbox_pkg.helpers.process_network_interface_name",
    "كمل_2_نيتبوكس_بكج_هيلبيرس_تيست_ينتيرفاك_بارسير": "cml2netbox_pkg.helpers.test_interface_parser",
    "كمل_2_نيتبوكس_بكج_هيلبيرس_سانيتيز_نص": "cml2netbox_pkg.helpers.sanitize_string",
    "كمل_2_نيتبوكس_بكج_هيلبيرس_سوبنيت_ماسك_إلى_سيدر": "cml2netbox_pkg.helpers.subnet_mask_to_cidr",
    "كمل_2_نيتبوكس_بكج_هيلبيرس_يكستراكت_ينتيرفاك_ديتيلس_فروم_نود_إعداد": "cml2netbox_pkg.helpers.extract_interface_details_from_node_config",
}

CML2NETBOX_CONSTS = {
    "كمل_2_نيتبوكس_بكج_كلي_وتيليتيس_دوتينف_افيلابل": "cml2netbox_pkg.cli_utilities.DOTENV_AVAILABLE",
}

IMPORT_MODULES = ['cml2netbox_pkg', 'cml2netbox_pkg.cli_logging', 'cml2netbox_pkg.cli_utilities', 'cml2netbox_pkg.cml_helpers', 'cml2netbox_pkg.helpers', 'cml2netbox_pkg.netbox_helpers']
IMPORT_CHECK = r"(?<![\w.])(?:cml2netbox_pkg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CML2NETBOX_HELP = [
    "# cml2netbox - مكتبة cml2netbox_pkg للغة APL",
]

_CML2NETBOX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cml2netbox_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CML2NETBOX_CONSTS:
        return CML2NETBOX_CONSTS[word]
    if word in CML2NETBOX_FUNCS:
        return CML2NETBOX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CML2NETBOX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CML2NETBOX_TOKEN.sub(_cml2netbox_replace, text)

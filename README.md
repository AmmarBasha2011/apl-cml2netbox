# مكتبة cml2netbox للغة APL

مكتبة cml2netbox_pkg للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cml2netbox_pkg`.

## التثبيت

```
عمار مكتبة تحميل cml2netbox
```

أو من داخل مشروعك:

```apl
استورد cml2netbox_pkg
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cml2netbox_pkg`، فلازم تكون متسطبة:

```
pip install cml2netbox
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 28، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كمل_2_نيتبوكس_بكج_كلي_تسجيل_جلب_لوجير` | `cml2netbox_pkg.cli_logging.get_logger` | دالة |
| `كمل_2_نيتبوكس_بكج_كلي_تسجيل_سيتوب_تسجيل` | `cml2netbox_pkg.cli_logging.setup_logging` | دالة |
| `كمل_2_نيتبوكس_بكج_كلي_وتيليتيس_إعداد` | `cml2netbox_pkg.cli_utilities.Config` | دالة |
| `كمل_2_نيتبوكس_بكج_كلي_وتيليتيس_إعداد_حدّث_فروم_كليك_بارامس` | `cml2netbox_pkg.cli_utilities.Config.update_from_click_params` | دالة |
| `كمل_2_نيتبوكس_بكج_كلي_وتيليتيس_إعداد_حدّث_لاب_إعداد` | `cml2netbox_pkg.cli_utilities.Config.update_lab_config` | دالة |
| `كمل_2_نيتبوكس_بكج_كلي_وتيليتيس_إعداد_فاليدات` | `cml2netbox_pkg.cli_utilities.Config.validate` | دالة |
| `كمل_2_نيتبوكس_بكج_كلي_وتيليتيس_جلب_إعداد_قيمة` | `cml2netbox_pkg.cli_utilities.get_config_value` | دالة |
| `كمل_2_نيتبوكس_بكج_كلي_وتيليتيس_حمّل_ينف_ملف` | `cml2netbox_pkg.cli_utilities.load_env_file` | دالة |
| `كمل_2_نيتبوكس_بكج_كلي_وتيليتيس_فاليدات_إعداد_ور_ابورت` | `cml2netbox_pkg.cli_utilities.validate_config_or_abort` | دالة |
| `كمل_2_نيتبوكس_بكج_كمل_هيلبيرس_برينت_نود_ديفينيتيونس_سوماري` | `cml2netbox_pkg.cml_helpers.print_node_definitions_summary` | دالة |
| `كمل_2_نيتبوكس_بكج_كمل_هيلبيرس_برينت_نود_معلومات` | `cml2netbox_pkg.cml_helpers.print_node_info` | دالة |
| `كمل_2_نيتبوكس_بكج_كمل_هيلبيرس_جلب_كل_نود_ديفينيتيونس` | `cml2netbox_pkg.cml_helpers.get_all_node_definitions` | دالة |
| `كمل_2_نيتبوكس_بكج_كمل_هيلبيرس_جلب_لاب` | `cml2netbox_pkg.cml_helpers.get_lab` | دالة |
| `كمل_2_نيتبوكس_بكج_كمل_هيلبيرس_جلب_نود_ديفينيتيون_حسب_يد` | `cml2netbox_pkg.cml_helpers.get_node_definition_by_id` | دالة |
| `كمل_2_نيتبوكس_بكج_كمل_هيلبيرس_قائمة_نود_ديفينيتيون_يدس` | `cml2netbox_pkg.cml_helpers.list_node_definition_ids` | دالة |
| `كمل_2_نيتبوكس_بكج_نيتبوكس_هيلبيرس_إنشاء_ديفيك_ينتيرفاك_فروم_كمل_نود` | `cml2netbox_pkg.netbox_helpers.create_device_interface_from_cml_node` | دالة |
| `كمل_2_نيتبوكس_بكج_نيتبوكس_هيلبيرس_إنشاء_نب_ديفيك_نوع` | `cml2netbox_pkg.netbox_helpers.create_nb_device_type` | دالة |
| `كمل_2_نيتبوكس_بكج_نيتبوكس_هيلبيرس_جلب_ور_إنشاء_ديفيك_فروم_كمل_نود` | `cml2netbox_pkg.netbox_helpers.get_or_create_device_from_cml_node` | دالة |
| `كمل_2_نيتبوكس_بكج_نيتبوكس_هيلبيرس_جلب_ور_إنشاء_سيت` | `cml2netbox_pkg.netbox_helpers.get_or_create_site` | دالة |
| `كمل_2_نيتبوكس_بكج_نيتبوكس_هيلبيرس_جلب_ور_إنشاء_مانوفاكتورير` | `cml2netbox_pkg.netbox_helpers.get_or_create_manufacturer` | دالة |
| `كمل_2_نيتبوكس_بكج_نيتبوكس_هيلبيرس_حدّث_بريماري_يبف_4_ادريس_فروم_كمل_نود` | `cml2netbox_pkg.netbox_helpers.update_primary_ipv4_address_from_cml_node` | دالة |
| `كمل_2_نيتبوكس_بكج_نيتبوكس_هيلبيرس_حدّث_ديفيك_ينتيرفاسيس_فروم_كمل_نود` | `cml2netbox_pkg.netbox_helpers.update_device_interfaces_from_cml_node` | دالة |
| `كمل_2_نيتبوكس_بكج_نيتبوكس_هيلبيرس_كونيكت_كابليس_فروم_كمل_نود` | `cml2netbox_pkg.netbox_helpers.connect_cables_from_cml_node` | دالة |
| `كمل_2_نيتبوكس_بكج_هيلبيرس_بروسيس_نيتورك_ينتيرفاك_اسم` | `cml2netbox_pkg.helpers.process_network_interface_name` | دالة |
| `كمل_2_نيتبوكس_بكج_هيلبيرس_تيست_ينتيرفاك_بارسير` | `cml2netbox_pkg.helpers.test_interface_parser` | دالة |
| `كمل_2_نيتبوكس_بكج_هيلبيرس_سانيتيز_نص` | `cml2netbox_pkg.helpers.sanitize_string` | دالة |
| `كمل_2_نيتبوكس_بكج_هيلبيرس_سوبنيت_ماسك_إلى_سيدر` | `cml2netbox_pkg.helpers.subnet_mask_to_cidr` | دالة |
| `كمل_2_نيتبوكس_بكج_هيلبيرس_يكستراكت_ينتيرفاك_ديتيلس_فروم_نود_إعداد` | `cml2netbox_pkg.helpers.extract_interface_details_from_node_config` | دالة |
| `كمل_2_نيتبوكس_بكج_كلي_وتيليتيس_دوتينف_افيلابل` | `cml2netbox_pkg.cli_utilities.DOTENV_AVAILABLE` | ثابت |

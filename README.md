Last updated: 2026-12-07

# مكتبة ramp_packer للغة APL

مكتبة RAMP للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `RAMP`.

## التثبيت

```
عمار مكتبة تحميل ramp_packer
```

أو من داخل مشروعك:

```apl
استورد RAMP
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `RAMP`، فلازم تكون متسطبة:

```
pip install ramp-packer
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 26، الثوابت: 26).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `RAMP_إعداد_ضبط` | `RAMP.config.set` | دالة |
| `RAMP_إعداد_فرّغ` | `RAMP.config.dump` | دالة |
| `RAMP_باكير_ارتشيف` | `RAMP.packer.archive` | دالة |
| `RAMP_باكير_باكاج` | `RAMP.packer.package` | دالة |
| `RAMP_باكير_ضبط_ديفاولتس` | `RAMP.packer.set_defaults` | دالة |
| `RAMP_باكير_فيرسيون_إلى_سيمانتيك_فيرسيون` | `RAMP.packer.version_to_semantic_version` | دالة |
| `RAMP_باكير_ينيت_فروم_مانيفيست` | `RAMP.packer.init_from_manifest` | دالة |
| `RAMP_ديسبوسابليريديس_جلب_عشوائي_بورت` | `RAMP.disposableredis.get_random_port` | دالة |
| `RAMP_ديسبوسابليريديس_ديسبوسابل_ريديس` | `RAMP.disposableredis.DisposableRedis` | دالة |
| `RAMP_ديسبوسابليريديس_ديسبوسابل_ريديس_كلينت` | `RAMP.disposableredis.DisposableRedis.client` | دالة |
| `RAMP_رامب_جسون_نص_إلى_جسون` | `RAMP.ramp.json_str_to_json` | دالة |
| `RAMP_رامب_جسونس_نص_صف_إلى_جسونس_صف` | `RAMP.ramp.jsons_str_tuple_to_jsons_tuple` | دالة |
| `RAMP_رامب_فاصلة_سيبيراتيد_إلى_قائمة` | `RAMP.ramp.comma_seperated_to_list` | دالة |
| `RAMP_كوماندس_ديسكوفيري_ديسكوفير_مودوليس_كوماندس` | `RAMP.commands_discovery.discover_modules_commands` | دالة |
| `RAMP_كوماندس_ديسكوفيري_ريديس` | `RAMP.commands_discovery.redis` | دالة |
| `RAMP_كوماندس_ديسكوفيري_مودول` | `RAMP.commands_discovery.Module` | دالة |
| `RAMP_كوماندس_ديسكوفيري_مودول_أضف_كوماند` | `RAMP.commands_discovery.Module.add_command` | دالة |
| `RAMP_كوماندس_ديسكوفيري_مودول_كوماند` | `RAMP.commands_discovery.ModuleCommand` | دالة |
| `RAMP_كوماندس_ديسكوفيري_مودول_كوماند_إلى_قاموس` | `RAMP.commands_discovery.ModuleCommand.to_dict` | دالة |
| `RAMP_كومون_نورماليز_ديبيندينسيس` | `RAMP.common.normalize_dependencies` | دالة |
| `RAMP_كومون_يبرينت` | `RAMP.common.eprint` | دالة |
| `RAMP_مودول_ميتاداتا_إنشاء_افتراضي_ميتاداتا` | `RAMP.module_metadata.create_default_metadata` | دالة |
| `RAMP_مودول_ميتاداتا_جلب_كور_وس` | `RAMP.module_metadata.get_curr_os` | دالة |
| `RAMP_مودول_ميتاداتا_شا_256_تشيكسوم` | `RAMP.module_metadata.sha256_checksum` | دالة |
| `RAMP_ونباكير_ونباك` | `RAMP.unpacker.unpack` | دالة |
| `RAMP_ونباكير_ونباكير_باكاج_خطأ` | `RAMP.unpacker.UnpackerPackageError` | دالة |
| `RAMP_باكير_PIPE` | `RAMP.packer.PIPE` | ثابت |
| `RAMP_ديسبوسابليريديس_REDIS_PATH_ينفار` | `RAMP.disposableredis.REDIS_PATH_ENVVAR` | ثابت |
| `RAMP_رامب_فيرسيون` | `RAMP.ramp.VERSION` | ثابت |
| `RAMP_فيرسيون_فيرسيون` | `RAMP.version.VERSION` | ثابت |
| `RAMP_كوماندس_ديسكوفيري_OK` | `RAMP.commands_discovery.OK` | ثابت |
| `RAMP_مودول_ميتاداتا_EMAIL` | `RAMP.module_metadata.EMAIL` | ثابت |
| `RAMP_مودول_ميتاداتا_MIN_REDIS_PACK_فيرسيون` | `RAMP.module_metadata.MIN_REDIS_PACK_VERSION` | ثابت |
| `RAMP_مودول_ميتاداتا_MIN_REDIS_فيرسيون` | `RAMP.module_metadata.MIN_REDIS_VERSION` | ثابت |
| `RAMP_مودول_ميتاداتا_OS` | `RAMP.module_metadata.OS` | ثابت |
| `RAMP_مودول_ميتاداتا_RAMP_فورمات_فيرسيون` | `RAMP.module_metadata.RAMP_FORMAT_VERSION` | ثابت |
| `RAMP_مودول_ميتاداتا_إعداد_كوماند` | `RAMP.module_metadata.CONFIG_COMMAND` | ثابت |
| `RAMP_مودول_ميتاداتا_ارتشيتيكتور` | `RAMP.module_metadata.ARCHITECTURE` | ثابت |
| `RAMP_مودول_ميتاداتا_اوثور` | `RAMP.module_metadata.AUTHOR` | ثابت |
| `RAMP_مودول_ميتاداتا_بيجستور_فيرسيون_2_سوبورت` | `RAMP.module_metadata.BIGSTORE_VERSION_2_SUPPORT` | ثابت |
| `RAMP_مودول_ميتاداتا_ديسبلي_NAME` | `RAMP.module_metadata.DISPLAY_NAME` | ثابت |
| `RAMP_مودول_ميتاداتا_ديسكريبتيون` | `RAMP.module_metadata.DESCRIPTION` | ثابت |
| `RAMP_مودول_ميتاداتا_ديفكونتينير_PATH` | `RAMP.module_metadata.DEVCONTAINER_PATH` | ثابت |
| `RAMP_مودول_ميتاداتا_كابابيليتي_NAME` | `RAMP.module_metadata.CAPABILITY_NAME` | ثابت |
| `RAMP_مودول_ميتاداتا_كوماند_LINE_ARGS` | `RAMP.module_metadata.COMMAND_LINE_ARGS` | ثابت |
| `RAMP_مودول_ميتاداتا_كومباتيبل_REDIS_فيرسيون` | `RAMP.module_metadata.COMPATIBLE_REDIS_VERSION` | ثابت |
| `RAMP_مودول_ميتاداتا_ليسينس` | `RAMP.module_metadata.LICENSE` | ثابت |
| `RAMP_مودول_ميتاداتا_مودول_NAME` | `RAMP.module_metadata.MODULE_NAME` | ثابت |
| `RAMP_مودول_ميتاداتا_مودول_سيمانتيك_فيرسيون` | `RAMP.module_metadata.MODULE_SEMANTIC_VERSION` | ثابت |
| `RAMP_مودول_ميتاداتا_مودول_فيرسيون` | `RAMP.module_metadata.MODULE_VERSION` | ثابت |
| `RAMP_مودول_ميتاداتا_هوميباج` | `RAMP.module_metadata.HOMEPAGE` | ثابت |
| `RAMP_ونباكير_ينفاليد_ميتاداتا` | `RAMP.unpacker.INVALID_METADATA` | ثابت |

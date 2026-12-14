"""مولّد تلقائياً — مكتبة aws_sso_util لـ APL.

مكتبة aws_sso_util للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aws_sso_util، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AWS_SSO_UTIL_FUNCS = {
    "اوس_سو_وتيل_اسيجنمينتس_جلب_برينسيبال_صفّي": "aws_sso_util.assignments.get_principal_filter",
    "اوس_سو_وتيل_اسيجنمينتس_جلب_بيرميسيون_ضبط_صفّي": "aws_sso_util.assignments.get_permission_set_filter",
    "اوس_سو_وتيل_اسيجنمينتس_جلب_تارجيت_صفّي": "aws_sso_util.assignments.get_target_filter",
    "اوس_سو_وتيل_بوبولات_بروفيليس_إعداد_بارامس": "aws_sso_util.populate_profiles.ConfigParams",
    "اوس_سو_وتيل_بوبولات_بروفيليس_جلب_اسم_كاس_فورماتير": "aws_sso_util.populate_profiles.get_name_case_formatter",
    "اوس_سو_وتيل_بوبولات_بروفيليس_جلب_بروسيس_فورماتير": "aws_sso_util.populate_profiles.get_process_formatter",
    "اوس_سو_وتيل_بوبولات_بروفيليس_جلب_تريم_فورماتير": "aws_sso_util.populate_profiles.get_trim_formatter",
    "اوس_سو_وتيل_بوبولات_بروفيليس_جلب_ساف_اكاونت_اسم": "aws_sso_util.populate_profiles.get_safe_account_name",
    "اوس_سو_وتيل_بوبولات_بروفيليس_جلب_شورت_ريجيون": "aws_sso_util.populate_profiles.get_short_region",
    "اوس_سو_وتيل_بوبولات_بروفيليس_جلب_فورماتير": "aws_sso_util.populate_profiles.get_formatter",
    "اوس_سو_وتيل_بوبولات_بروفيليس_جينيرات_بروفيل_اسم_فورمات": "aws_sso_util.populate_profiles.generate_profile_name_format",
    "اوس_سو_وتيل_تشيك_اربط_أجزاء": "aws_sso_util.check.join_parts",
    "اوس_سو_وتيل_تشيك_جلب_سبيسيفير_أجزاء": "aws_sso_util.check.get_specifier_parts",
    "اوس_سو_وتيل_تشيك_يكستراكت_خطأ": "aws_sso_util.check.extract_error",
    "اوس_سو_وتيل_ديبلوي_ماكرو_كلون_ريبو": "aws_sso_util.deploy_macro.clone_repo",
    "اوس_سو_وتيل_كريدينتيال_بروسيس_جلب_إعداد": "aws_sso_util.credential_process.get_config",
    "اوس_سو_وتيل_كفن_اكتب_تيمبلاتيس": "aws_sso_util.cfn.write_templates",
    "اوس_سو_وتيل_كفن_اكتب_كسف": "aws_sso_util.cfn.write_csv",
    "اوس_سو_وتيل_كفن_بارام_لودير": "aws_sso_util.cfn.param_loader",
    "اوس_سو_وتيل_كفن_بروسيس_إعداد": "aws_sso_util.cfn.process_config",
    "اوس_سو_وتيل_كفن_بروسيس_تيمبلاتيس": "aws_sso_util.cfn.process_templates",
    "اوس_سو_وتيل_كفن_بروسيس_ماكرو": "aws_sso_util.cfn.process_macro",
    "اوس_سو_وتيل_كفن_تيمبلات_بروسيس_ينبوت": "aws_sso_util.cfn.TemplateProcessInput",
    "اوس_سو_وتيل_كفن_ليب_إعداد_إعداد": "aws_sso_util.cfn_lib.config.Config",
    "اوس_سو_وتيل_كفن_ليب_إعداد_إعداد_حمّل": "aws_sso_util.cfn_lib.config.Config.load",
    "اوس_سو_وتيل_كفن_ليب_إعداد_إعداد_حمّل_ريساورك_بروبيرتيس": "aws_sso_util.cfn_lib.config.Config.load_resource_properties",
    "اوس_سو_وتيل_كفن_ليب_إعداد_إعداد_خطأ": "aws_sso_util.cfn_lib.config.ConfigError",
    "اوس_سو_وتيل_كفن_ليب_إعداد_جينيراتيون_إعداد": "aws_sso_util.cfn_lib.config.GenerationConfig",
    "اوس_سو_وتيل_كفن_ليب_إعداد_جينيراتيون_إعداد_انسخ": "aws_sso_util.cfn_lib.config.GenerationConfig.copy",
    "اوس_سو_وتيل_كفن_ليب_إعداد_جينيراتيون_إعداد_جلب_أقصى_رقم_من_تشيلد_ستاكس": "aws_sso_util.cfn_lib.config.GenerationConfig.get_max_number_of_child_stacks",
    "اوس_سو_وتيل_كفن_ليب_إعداد_جينيراتيون_إعداد_حمّل": "aws_sso_util.cfn_lib.config.GenerationConfig.load",
    "اوس_سو_وتيل_كفن_ليب_إعداد_جينيراتيون_إعداد_ضبط": "aws_sso_util.cfn_lib.config.GenerationConfig.set",
    "اوس_سو_وتيل_كفن_ليب_إعداد_فاليدات_إعداد": "aws_sso_util.cfn_lib.config.validate_config",
    "اوس_سو_وتيل_كفن_ليب_إعداد_فاليدات_ريساورك": "aws_sso_util.cfn_lib.config.validate_resource",
    "اوس_سو_وتيل_كفن_ليب_تيمبلاتيس_أضف_اسيجنمينتس_إلى_تيمبلات": "aws_sso_util.cfn_lib.templates.add_assignments_to_template",
    "اوس_سو_وتيل_كفن_ليب_تيمبلاتيس_أضف_باراميتيرس_إلى_تيمبلات": "aws_sso_util.cfn_lib.templates.add_parameters_to_template",
    "اوس_سو_وتيل_كفن_ليب_تيمبلاتيس_بارينت_تيمبلات": "aws_sso_util.cfn_lib.templates.ParentTemplate",
    "اوس_سو_وتيل_كفن_ليب_تيمبلاتيس_بارينت_تيمبلات_جلب_تيمبلاتيس": "aws_sso_util.cfn_lib.templates.ParentTemplate.get_templates",
    "اوس_سو_وتيل_كفن_ليب_تيمبلاتيس_بروسيس_بيرميسيون_ضبط_ريساورك": "aws_sso_util.cfn_lib.templates.process_permission_set_resource",
    "اوس_سو_وتيل_كفن_ليب_تيمبلاتيس_تشيلد_تيمبلات": "aws_sso_util.cfn_lib.templates.ChildTemplate",
    "اوس_سو_وتيل_كفن_ليب_تيمبلاتيس_تشيلد_تيمبلات_جلب_تيمبلات": "aws_sso_util.cfn_lib.templates.ChildTemplate.get_template",
    "اوس_سو_وتيل_كفن_ليب_تيمبلاتيس_تشيلد_تيمبلات_جلب_ريفيرينسيس": "aws_sso_util.cfn_lib.templates.ChildTemplate.get_references",
    "اوس_سو_وتيل_كفن_ليب_تيمبلاتيس_تيمبلات_كوليكتيون": "aws_sso_util.cfn_lib.templates.TemplateCollection",
    "اوس_سو_وتيل_كفن_ليب_تيمبلاتيس_ريسولف_تيمبلاتيس": "aws_sso_util.cfn_lib.templates.resolve_templates",
    "اوس_سو_وتيل_كفن_ليب_تيمبلاتيس_هل_اسم_ين_تيمبلات": "aws_sso_util.cfn_lib.templates.is_name_in_template",
    "اوس_سو_وتيل_كفن_ليب_تيمبلاتيس_وريتابل_تيمبلات": "aws_sso_util.cfn_lib.templates.WritableTemplate",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_اسيجنمينت": "aws_sso_util.cfn_lib.resources.Assignment",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_اسيجنمينت_جلب_اسيجنمينت": "aws_sso_util.cfn_lib.resources.Assignment.get_assignment",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_اسيجنمينت_جلب_ريساورك": "aws_sso_util.cfn_lib.resources.Assignment.get_resource",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_اسيجنمينت_جلب_ريساورك_اسم": "aws_sso_util.cfn_lib.resources.Assignment.get_resource_name",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_اسيجنمينت_جلب_هاش": "aws_sso_util.cfn_lib.resources.Assignment.get_hash",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_اسيجنمينت_ريساورسيس": "aws_sso_util.cfn_lib.resources.AssignmentResources",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_اسيجنمينت_ريساورسيس_الوكات": "aws_sso_util.cfn_lib.resources.AssignmentResources.allocate",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_اسيجنمينت_ريساورسيس_نوم_ريساورسيس": "aws_sso_util.cfn_lib.resources.AssignmentResources.num_resources",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_برينسيبال": "aws_sso_util.cfn_lib.resources.Principal",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_بيرميسيون_ضبط": "aws_sso_util.cfn_lib.resources.PermissionSet",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_بيرميسيون_ضبط_جلب_ارن": "aws_sso_util.cfn_lib.resources.PermissionSet.get_arn",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_بيرميسيون_ضبط_جلب_ريساورك": "aws_sso_util.cfn_lib.resources.PermissionSet.get_resource",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_بيرميسيون_ضبط_جلب_ريساورك_اسم": "aws_sso_util.cfn_lib.resources.PermissionSet.get_resource_name",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_بيرميسيون_ضبط_ريساورسيس": "aws_sso_util.cfn_lib.resources.PermissionSetResources",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_بيرميسيون_ضبط_ريساورسيس_نوم_ريساورسيس": "aws_sso_util.cfn_lib.resources.PermissionSetResources.num_resources",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_تارجيت": "aws_sso_util.cfn_lib.resources.Target",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_جلب_ريساورسيس_فروم_إعداد": "aws_sso_util.cfn_lib.resources.get_resources_from_config",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_ريساورك_قائمة": "aws_sso_util.cfn_lib.resources.ResourceList",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_ريساورك_قائمة_مدّد": "aws_sso_util.cfn_lib.resources.ResourceList.extend",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_ريساورك_قائمة_مقطع": "aws_sso_util.cfn_lib.resources.ResourceList.chunk",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_ريساورك_كوليكتيون": "aws_sso_util.cfn_lib.resources.ResourceCollection",
    "اوس_سو_وتيل_كفن_ليب_كفن_يامل_تاجس_JSON_ينكودير": "aws_sso_util.cfn_lib.cfn_yaml_tags.JSONEncoder",
    "اوس_سو_وتيل_كفن_ليب_كفن_يامل_تاجس_JSON_ينكودير_افتراضي": "aws_sso_util.cfn_lib.cfn_yaml_tags.JSONEncoder.default",
    "اوس_سو_وتيل_كفن_ليب_كفن_يامل_تاجس_إلى_جسون": "aws_sso_util.cfn_lib.cfn_yaml_tags.to_json",
    "اوس_سو_وتيل_كفن_ليب_كفن_يامل_تاجس_كلاود_فورماتيون_وبجيكت": "aws_sso_util.cfn_lib.cfn_yaml_tags.CloudFormationObject",
    "اوس_سو_وتيل_كفن_ليب_كفن_يامل_تاجس_كلاود_فورماتيون_وبجيكت_إلى_جسون": "aws_sso_util.cfn_lib.cfn_yaml_tags.CloudFormationObject.to_json",
    "اوس_سو_وتيل_كفن_ليب_كفن_يامل_تاجس_كلاود_فورماتيون_وبجيكت_ريبريسينت": "aws_sso_util.cfn_lib.cfn_yaml_tags.CloudFormationObject.represent",
    "اوس_سو_وتيل_كفن_ليب_كفن_يامل_تاجس_كلاود_فورماتيون_وبجيكت_كونستروكت": "aws_sso_util.cfn_lib.cfn_yaml_tags.CloudFormationObject.construct",
    "اوس_سو_وتيل_كفن_ليب_كفن_يامل_تاجس_مارك_ساف": "aws_sso_util.cfn_lib.cfn_yaml_tags.mark_safe",
    "اوس_سو_وتيل_كفن_ليب_كفن_يامل_تاجس_هل_تاج": "aws_sso_util.cfn_lib.cfn_yaml_tags.is_tag",
    "اوس_سو_وتيل_كفن_ليب_كفن_يامل_تاجس_ينيت": "aws_sso_util.cfn_lib.cfn_yaml_tags.init",
    "اوس_سو_وتيل_كفن_ليب_ماكرو_بروسيس_تيمبلات": "aws_sso_util.cfn_lib.macro.process_template",
    "اوس_سو_وتيل_كفن_ليب_ماكرو_هاندلير": "aws_sso_util.cfn_lib.macro.handler",
    "اوس_سو_وتيل_كفن_ليب_ماكرو_هاندلير_ينيت": "aws_sso_util.cfn_lib.macro.handler_init",
    "اوس_سو_وتيل_كفن_ليب_ماكرو_هل_ماكرو_تيمبلات": "aws_sso_util.cfn_lib.macro.is_macro_template",
    "اوس_سو_وتيل_كفن_ليب_وتيلس_إلى_ورديريد_قاموس": "aws_sso_util.cfn_lib.utils.to_ordered_dict",
    "اوس_سو_وتيل_كفن_ليب_وتيلس_جلب_برينسيبال_اسم_فيتشير": "aws_sso_util.cfn_lib.utils.get_principal_name_fetcher",
    "اوس_سو_وتيل_كفن_ليب_وتيلس_جلب_بيرميسيون_ضبط_اسم_فيتشير": "aws_sso_util.cfn_lib.utils.get_permission_set_name_fetcher",
    "اوس_سو_وتيل_كفن_ليب_وتيلس_جلب_تارجيت_اسم_فيتشير": "aws_sso_util.cfn_lib.utils.get_target_name_fetcher",
    "اوس_سو_وتيل_كفن_ليب_وتيلس_جلب_ريفيرينسيس": "aws_sso_util.cfn_lib.utils.get_references",
    "اوس_سو_وتيل_كفن_ليب_وتيلس_جلب_هاش_مفتاح": "aws_sso_util.cfn_lib.utils.get_hash_key",
    "اوس_سو_وتيل_كفن_ليب_وتيلس_جلب_ينستانك_يد_فروم_ارن": "aws_sso_util.cfn_lib.utils.get_instance_id_from_arn",
    "اوس_سو_وتيل_كفن_ليب_وتيلس_حمّل_يامل": "aws_sso_util.cfn_lib.utils.load_yaml",
    "اوس_سو_وتيل_كفن_ليب_وتيلس_ريبريسينت_ورديريديكت": "aws_sso_util.cfn_lib.utils.represent_ordereddict",
    "اوس_سو_وتيل_كفن_ليب_وتيلس_فرّغ_يامل": "aws_sso_util.cfn_lib.utils.dump_yaml",
    "اوس_سو_وتيل_كفن_ليب_وتيلس_مقطع_قائمة_جينيراتور": "aws_sso_util.cfn_lib.utils.chunk_list_generator",
    "اوس_سو_وتيل_كفن_ليب_وتيلس_هاش_وبج": "aws_sso_util.cfn_lib.utils.hash_obj",
    "اوس_سو_وتيل_كفن_ليب_وتيلس_هل_ريفيرينك": "aws_sso_util.cfn_lib.utils.is_reference",
    "اوس_سو_وتيل_كفن_ينبوت": "aws_sso_util.cfn.Input",
    "اوس_سو_وتيل_كلي_قائمة_كوماندس": "aws_sso_util.cli.list_commands",
    "اوس_سو_وتيل_كونسول_إلى_توكين_مفتاح": "aws_sso_util.console.to_token_key",
    "اوس_سو_وتيل_كونسول_جلب_ديستيناتيون": "aws_sso_util.console.get_destination",
    "اوس_سو_وتيل_كونسول_جلب_ديستيناتيون_أساس_ورل": "aws_sso_util.console.get_destination_base_url",
    "اوس_سو_وتيل_كونسول_جلب_فيديراتيون_يندبوينت": "aws_sso_util.console.get_federation_endpoint",
    "اوس_سو_وتيل_كونسول_جلب_لوجاوت_ورل": "aws_sso_util.console.get_logout_url",
    "اوس_سو_وتيل_كونسول_فروم_توكين_مفتاح": "aws_sso_util.console.from_token_key",
    "اوس_سو_وتيل_كونفيجور_بروفيل_بارس_كلي_فيرسيون": "aws_sso_util.configure_profile.parse_cli_version",
    "اوس_سو_وتيل_لوجاوت_SSO_توكين_سويبير": "aws_sso_util.logout.SSOTokenSweeper",
    "اوس_سو_وتيل_لوجاوت_SSO_كريدينتيال_سويبير": "aws_sso_util.logout.SSOCredentialSweeper",
    "اوس_سو_وتيل_لوجاوت_أساس_كريدينتيال_سويبير": "aws_sso_util.logout.BaseCredentialSweeper",
    "اوس_سو_وتيل_لوجاوت_أساس_كريدينتيال_سويبير_احذف_كريدينتيالس": "aws_sso_util.logout.BaseCredentialSweeper.delete_credentials",
    "اوس_سو_وتيل_لوكوب_لوكوب_بيرميسيون_سيتس": "aws_sso_util.lookup.lookup_permission_sets",
    "اوس_سو_وتيل_لوكوب_لوكوب_جراوبس": "aws_sso_util.lookup.lookup_groups",
    "اوس_سو_وتيل_لوكوب_لوكوب_كل_بيرميسيون_سيتس": "aws_sso_util.lookup.lookup_all_permission_sets",
    "اوس_سو_وتيل_لوكوب_لوكوب_وسيرس": "aws_sso_util.lookup.lookup_users",
    "اوس_سو_وتيل_وتيلس_برينتير": "aws_sso_util.utils.Printer",
    "اوس_سو_وتيل_وتيلس_برينتير_أضف_رو": "aws_sso_util.utils.Printer.add_row",
    "اوس_سو_وتيل_وتيلس_برينتير_برينت_بعد": "aws_sso_util.utils.Printer.print_after",
    "اوس_سو_وتيل_وتيلس_برينتير_برينت_هيدير_قبل": "aws_sso_util.utils.Printer.print_header_before",
    "اوس_سو_وتيل_وتيلس_جلب_ينستانك": "aws_sso_util.utils.get_instance",
    "اوس_سو_وتيل_وتيلس_جلب_ينستانك_خطأ": "aws_sso_util.utils.GetInstanceError",
    "اوس_سو_وتيل_وتيلس_ستداوت_صفّي": "aws_sso_util.utils.StdoutFilter",
    "اوس_سو_وتيل_وتيلس_ستداوت_صفّي_صفّي": "aws_sso_util.utils.StdoutFilter.filter",
    "اوس_سو_وتيل_وتيلس_كونفيجور_تسجيل": "aws_sso_util.utils.configure_logging",
}

AWS_SSO_UTIL_CONSTS = {
    "اوس_سو_وتيل_بوبولات_بروفيليس_SET_كريدينتيال_بروسيس_افتراضي": "aws_sso_util.populate_profiles.SET_CREDENTIAL_PROCESS_DEFAULT",
    "اوس_سو_وتيل_بوبولات_بروفيليس_افتراضي_سيباراتور": "aws_sso_util.populate_profiles.DEFAULT_SEPARATOR",
    "اوس_سو_وتيل_بوبولات_بروفيليس_ديسابل_كريدينتيال_بروسيس_VAR": "aws_sso_util.populate_profiles.DISABLE_CREDENTIAL_PROCESS_VAR",
    "اوس_سو_وتيل_بوبولات_بروفيليس_كريدينتيال_بروسيس_NAME_VAR": "aws_sso_util.populate_profiles.CREDENTIAL_PROCESS_NAME_VAR",
    "اوس_سو_وتيل_تشيك_SSO_TOKEN_DIR": "aws_sso_util.check.SSO_TOKEN_DIR",
    "اوس_سو_وتيل_ديبلوي_ماكرو_REPO": "aws_sso_util.deploy_macro.REPO",
    "اوس_سو_وتيل_كريدينتيال_بروسيس_LOG_FILE": "aws_sso_util.credential_process.LOG_FILE",
    "اوس_سو_وتيل_كفن_ليب_إعداد_جينيراتيون_إعداد_افتراضي_MAX_ريساورسيس_PER_تيمبلات": "aws_sso_util.cfn_lib.config.GenerationConfig.DEFAULT_MAX_RESOURCES_PER_TEMPLATE",
    "اوس_سو_وتيل_كفن_ليب_إعداد_جينيراتيون_إعداد_افتراضي_MAX_كونكورينت_اسيجنمينتس": "aws_sso_util.cfn_lib.config.GenerationConfig.DEFAULT_MAX_CONCURRENT_ASSIGNMENTS",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_اسيجنمينت_ريساورك_NAME_بريفيكس": "aws_sso_util.cfn_lib.resources.Assignment.RESOURCE_NAME_PREFIX",
    "اوس_سو_وتيل_كفن_ليب_ريساورسيس_بيرميسيون_ضبط_ريساورك_NAME_بريفيكس": "aws_sso_util.cfn_lib.resources.PermissionSet.RESOURCE_NAME_PREFIX",
    "اوس_سو_وتيل_كفن_ليب_كفن_يامل_تاجس_كلاود_فورماتيون_وبجيكت_تسلسل": "aws_sso_util.cfn_lib.cfn_yaml_tags.CloudFormationObject.SEQUENCE",
    "اوس_سو_وتيل_كفن_ليب_كفن_يامل_تاجس_كلاود_فورماتيون_وبجيكت_تسلسل_OR_سكالار": "aws_sso_util.cfn_lib.cfn_yaml_tags.CloudFormationObject.SEQUENCE_OR_SCALAR",
    "اوس_سو_وتيل_كفن_ليب_كفن_يامل_تاجس_كلاود_فورماتيون_وبجيكت_سكالار": "aws_sso_util.cfn_lib.cfn_yaml_tags.CloudFormationObject.SCALAR",
    "اوس_سو_وتيل_كفن_ليب_كفن_يامل_تاجس_كلاود_فورماتيون_وبجيكت_مابينج": "aws_sso_util.cfn_lib.cfn_yaml_tags.CloudFormationObject.MAPPING",
    "اوس_سو_وتيل_كفن_ليب_كفن_يامل_تاجس_كلاود_فورماتيون_وبجيكت_مابينج_OR_سكالار": "aws_sso_util.cfn_lib.cfn_yaml_tags.CloudFormationObject.MAPPING_OR_SCALAR",
    "اوس_سو_وتيل_كفن_ليب_ماكرو_اسيجنمينت_GROUP_ريساورك_TYPE": "aws_sso_util.cfn_lib.macro.ASSIGNMENT_GROUP_RESOURCE_TYPE",
    "اوس_سو_وتيل_كفن_ليب_ماكرو_بيرميسيون_SET_ريساورك_TYPE": "aws_sso_util.cfn_lib.macro.PERMISSION_SET_RESOURCE_TYPE",
    "اوس_سو_وتيل_كفن_ليب_ماكرو_ترانسفورم_NAME_20201108": "aws_sso_util.cfn_lib.macro.TRANSFORM_NAME_20201108",
    "اوس_سو_وتيل_كفن_ليب_ماكرو_هاندلير_ينيتياليزيد": "aws_sso_util.cfn_lib.macro.HANDLER_INITIALIZED",
    "اوس_سو_وتيل_كونفيجور_بروفيل_SET_كريدينتيال_بروسيس_افتراضي": "aws_sso_util.configure_profile.SET_CREDENTIAL_PROCESS_DEFAULT",
    "اوس_سو_وتيل_كونفيجور_بروفيل_ديسابل_كريدينتيال_بروسيس_VAR": "aws_sso_util.configure_profile.DISABLE_CREDENTIAL_PROCESS_VAR",
    "اوس_سو_وتيل_كونفيجور_بروفيل_كريدينتيال_بروسيس_NAME_VAR": "aws_sso_util.configure_profile.CREDENTIAL_PROCESS_NAME_VAR",
    "اوس_سو_وتيل_لوجاوت_AWS_CREDS_CACHE_DIR": "aws_sso_util.logout.AWS_CREDS_CACHE_DIR",
    "اوس_سو_وتيل_لوجاوت_SSO_TOKEN_DIR": "aws_sso_util.logout.SSO_TOKEN_DIR",
    "اوس_سو_وتيل_لوجين_LOCAL_TIME_فورمات": "aws_sso_util.login.LOCAL_TIME_FORMAT",
    "اوس_سو_وتيل_لوجين_LOGIN_ALL_VAR": "aws_sso_util.login.LOGIN_ALL_VAR",
    "اوس_سو_وتيل_لوجين_UTC_TIME_فورمات": "aws_sso_util.login.UTC_TIME_FORMAT",
    "اوس_سو_وتيل_لوكوب_IDS_CACHE_DIR": "aws_sso_util.lookup.IDS_CACHE_DIR",
}

IMPORT_MODULES = ['aws_sso_util', 'aws_sso_util.assignments', 'aws_sso_util.cfn', 'aws_sso_util.cfn_lib.cfn_yaml_tags', 'aws_sso_util.cfn_lib.config', 'aws_sso_util.cfn_lib.macro', 'aws_sso_util.cfn_lib.resources', 'aws_sso_util.cfn_lib.templates', 'aws_sso_util.cfn_lib.utils', 'aws_sso_util.check', 'aws_sso_util.cli', 'aws_sso_util.configure_profile', 'aws_sso_util.console', 'aws_sso_util.credential_process', 'aws_sso_util.deploy_macro', 'aws_sso_util.login', 'aws_sso_util.logout', 'aws_sso_util.lookup', 'aws_sso_util.populate_profiles', 'aws_sso_util.utils']
IMPORT_CHECK = r"(?<![\w.])(?:aws_sso_util)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AWS_SSO_UTIL_HELP = [
    "# aws_sso_util - مكتبة aws_sso_util للغة APL",
]

_AWS_SSO_UTIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aws_sso_util_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AWS_SSO_UTIL_CONSTS:
        return AWS_SSO_UTIL_CONSTS[word]
    if word in AWS_SSO_UTIL_FUNCS:
        return AWS_SSO_UTIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AWS_SSO_UTIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AWS_SSO_UTIL_TOKEN.sub(_aws_sso_util_replace, text)

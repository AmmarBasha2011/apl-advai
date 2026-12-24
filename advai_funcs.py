"""مولّد تلقائياً — مكتبة advai لـ APL.

مكتبة advai للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية advai، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADVAI_FUNCS = {
    "ادڤاي_بروسير_بريدج_بروسير_بريدج_خطأ": "advai.browser_bridge.BrowserBridgeError",
    "ادڤاي_بروسير_بريدج_بروسير_بريدج_كلينت": "advai.browser_bridge.BrowserBridgeClient",
    "ادڤاي_بروسير_بريدج_بروسير_بريدج_كلينت_انتظار_فور_يكستينسيون": "advai.browser_bridge.BrowserBridgeClient.wait_for_extension",
    "ادڤاي_بروسير_بريدج_بروسير_بريدج_كلينت_بينج_دايمون": "advai.browser_bridge.BrowserBridgeClient.ping_daemon",
    "ادڤاي_بروسير_بريدج_بروسير_بريدج_كلينت_سيند_كوماند": "advai.browser_bridge.BrowserBridgeClient.send_command",
    "ادڤاي_بروسير_بريدج_بروسير_بريدج_كلينت_قائمة_يكستينسيونس": "advai.browser_bridge.BrowserBridgeClient.list_extensions",
    "ادڤاي_بروسير_بريدج_بروسير_بريدج_كلينت_كان_بدء_دايمون": "advai.browser_bridge.BrowserBridgeClient.can_start_daemon",
    "ادڤاي_بروسير_بريدج_بروسير_بريدج_كلينت_ينسور_دايمون": "advai.browser_bridge.BrowserBridgeClient.ensure_daemon",
    "ادڤاي_بروسير_بريدج_جديد_بروسير_كوماند_يد": "advai.browser_bridge.new_browser_command_id",
    "ادڤاي_بروسير_بريدج_حمّل_بروسير_كونتيكست_يد": "advai.browser_bridge.load_browser_context_id",
    "ادڤاي_بروسير_دايمون_ادفي_بروسير_دايمون_هاندلير": "advai.browser_daemon.AdvaiBrowserDaemonHandler",
    "ادڤاي_بروسير_دايمون_ادفي_بروسير_دايمون_هاندلير_دو_GET": "advai.browser_daemon.AdvaiBrowserDaemonHandler.do_GET",
    "ادڤاي_بروسير_دايمون_ادفي_بروسير_دايمون_هاندلير_دو_POST": "advai.browser_daemon.AdvaiBrowserDaemonHandler.do_POST",
    "ادڤاي_بروسير_دايمون_ادفي_بروسير_دايمون_هاندلير_سجل_ميساج": "advai.browser_daemon.AdvaiBrowserDaemonHandler.log_message",
    "ادڤاي_بروسير_دايمون_دايمون_خطأ": "advai.browser_daemon.DaemonError",
    "ادڤاي_بروسير_دايمون_مين": "advai.browser_daemon.main",
    "ادڤاي_بروسير_دايمون_يكستينسيون_دايمون_كلينت": "advai.browser_daemon.ExtensionDaemonClient",
    "ادڤاي_بروسير_دايمون_يكستينسيون_دايمون_كلينت_بينج": "advai.browser_daemon.ExtensionDaemonClient.ping",
    "ادڤاي_بروسير_دايمون_يكستينسيون_دايمون_كلينت_سيند_كوماند": "advai.browser_daemon.ExtensionDaemonClient.send_command",
    "ادڤاي_بروسير_دايمون_يكستينسيون_دايمون_كلينت_قائمة_يكستينسيونس": "advai.browser_daemon.ExtensionDaemonClient.list_extensions",
    "ادڤاي_بروسير_دايمون_يكستينسيون_دايمون_كلينت_ينسور_دايمون": "advai.browser_daemon.ExtensionDaemonClient.ensure_daemon",
    "ادڤاي_بروسير_دايمون_يكستينسيون_معلومات": "advai.browser_daemon.ExtensionInfo",
    "ادڤاي_بروسير_دايمون_يمبيديد_يكستينسيون_دايمون": "advai.browser_daemon.EmbeddedExtensionDaemon",
    "ادڤاي_بروسير_دايمون_يمبيديد_يكستينسيون_دايمون_إيقاف_باكجراوند": "advai.browser_daemon.EmbeddedExtensionDaemon.stop_background",
    "ادڤاي_بروسير_دايمون_يمبيديد_يكستينسيون_دايمون_بدء": "advai.browser_daemon.EmbeddedExtensionDaemon.start",
    "ادڤاي_بروسير_دايمون_يمبيديد_يكستينسيون_دايمون_بدء_باكجراوند": "advai.browser_daemon.EmbeddedExtensionDaemon.start_background",
    "ادڤاي_بروسير_دايمون_يمبيديد_يكستينسيون_دايمون_سيند_كوماند": "advai.browser_daemon.EmbeddedExtensionDaemon.send_command",
    "ادڤاي_بروسير_دايمون_يمبيديد_يكستينسيون_دايمون_شوتدون": "advai.browser_daemon.EmbeddedExtensionDaemon.shutdown",
    "ادڤاي_بروسير_دايمون_يمبيديد_يكستينسيون_دايمون_قائمة_يكستينسيونس": "advai.browser_daemon.EmbeddedExtensionDaemon.list_extensions",
    "ادڤاي_بروسير_دايمون_ينتيرنال_بروسير_بريدج": "advai.browser_daemon.InternalBrowserBridge",
    "ادڤاي_بروسير_دايمون_ينتيرنال_بروسير_بريدج_قائمة_يكستينسيونس": "advai.browser_daemon.InternalBrowserBridge.list_extensions",
    "ادڤاي_بروسير_دايمون_ينتيرنال_بروسير_بريدج_هاندل_كوماند": "advai.browser_daemon.InternalBrowserBridge.handle_command",
    "ادڤاي_توي_بارس_توي_كوماند": "advai.tui.parse_tui_command",
    "ادڤاي_توي_شغّل_توي": "advai.tui.run_tui",
    "ادڤاي_سكيل_بلاتفورمس_أضف_كوستوم_بلاتفورم": "advai.skill_platforms.add_custom_platform",
    "ادڤاي_سكيل_بلاتفورمس_احذف_كوستوم_بلاتفورم": "advai.skill_platforms.remove_custom_platform",
    "ادڤاي_سكيل_بلاتفورمس_امسح_بلاتفورم_وفيريد": "advai.skill_platforms.clear_platform_override",
    "ادڤاي_سكيل_بلاتفورمس_جلب_سكيل_بلاتفورم": "advai.skill_platforms.get_skill_platform",
    "ادڤاي_سكيل_بلاتفورمس_ريسولف_بلاتفورم_تارجيت": "advai.skill_platforms.resolve_platform_target",
    "ادڤاي_سكيل_بلاتفورمس_ضبط_بلاتفورم_وفيريد": "advai.skill_platforms.set_platform_override",
    "ادڤاي_سكيل_بلاتفورمس_قائمة_سكيل_بلاتفورمس": "advai.skill_platforms.list_skill_platforms",
    "ادڤاي_سكيل_ساورسيس_أساس_ريسولفيد_سكيل": "advai.skill_sources.base.ResolvedSkill",
    "ادڤاي_سكيل_ساورسيس_أساس_سكيل_ساورك_بروفيدير": "advai.skill_sources.base.SkillSourceProvider",
    "ادڤاي_سكيل_ساورسيس_أساس_سكيل_ساورك_بروفيدير_حدّث": "advai.skill_sources.base.SkillSourceProvider.update",
    "ادڤاي_سكيل_ساورسيس_أساس_سكيل_ساورك_بروفيدير_ريسولف": "advai.skill_sources.base.SkillSourceProvider.resolve",
    "ادڤاي_سكيل_ساورسيس_أساس_سكيل_ساورك_بروفيدير_سيرتش": "advai.skill_sources.base.SkillSourceProvider.search",
    "ادڤاي_سكيل_ساورسيس_أساس_سكيل_ساورك_بروفيدير_كان_هاندل": "advai.skill_sources.base.SkillSourceProvider.can_handle",
    "ادڤاي_سكيل_ساورسيس_أساس_سكيل_ساورك_بروفيدير_ينستال": "advai.skill_sources.base.SkillSourceProvider.install",
    "ادڤاي_سكيل_ساورسيس_أساس_سكيل_سيرتش_نتيجة": "advai.skill_sources.base.SkillSearchResult",
    "ادڤاي_سكيل_ساورسيس_جيثوب_جيت_هوب_سكيل_بروفيدير": "advai.skill_sources.github.GitHubSkillProvider",
    "ادڤاي_سكيل_ساورسيس_جيثوب_جيت_هوب_سكيل_بروفيدير_حدّث": "advai.skill_sources.github.GitHubSkillProvider.update",
    "ادڤاي_سكيل_ساورسيس_جيثوب_جيت_هوب_سكيل_بروفيدير_ريسولف": "advai.skill_sources.github.GitHubSkillProvider.resolve",
    "ادڤاي_سكيل_ساورسيس_جيثوب_جيت_هوب_سكيل_بروفيدير_سيرتش": "advai.skill_sources.github.GitHubSkillProvider.search",
    "ادڤاي_سكيل_ساورسيس_جيثوب_جيت_هوب_سكيل_بروفيدير_قائمة_ريبو_سكيلس": "advai.skill_sources.github.GitHubSkillProvider.list_repo_skills",
    "ادڤاي_سكيل_ساورسيس_جيثوب_جيت_هوب_سكيل_بروفيدير_كان_هاندل": "advai.skill_sources.github.GitHubSkillProvider.can_handle",
    "ادڤاي_سكيل_ساورسيس_جيثوب_جيت_هوب_سكيل_بروفيدير_ينستال": "advai.skill_sources.github.GitHubSkillProvider.install",
    "ادڤاي_سكيل_ساورسيس_جيثوب_جيت_هوب_سكيل_بروفيدير_ينستال_كثير": "advai.skill_sources.github.GitHubSkillProvider.install_many",
    "ادڤاي_سكيل_ساورسيس_ريجيستري_جلب_بروفيدير": "advai.skill_sources.registry.get_provider",
    "ادڤاي_سكيل_ساورسيس_ريجيستري_ديتيكت_بروفيدير_فروم_سبيك": "advai.skill_sources.registry.detect_provider_from_spec",
    "ادڤاي_سكيل_ساورسيس_ريجيستري_سيرتش_بروفيديرس": "advai.skill_sources.registry.search_providers",
    "ادڤاي_سكيل_ساورسيس_ريجيستري_قائمة_بروفيديرس": "advai.skill_sources.registry.list_providers",
    "ادڤاي_سكيل_ساورسيس_سكيلس_ش_سكيلس_ش_سكيل_بروفيدير": "advai.skill_sources.skills_sh.SkillsShSkillProvider",
    "ادڤاي_سكيل_ساورسيس_سكيلس_ش_سكيلس_ش_سكيل_بروفيدير_حدّث": "advai.skill_sources.skills_sh.SkillsShSkillProvider.update",
    "ادڤاي_سكيل_ساورسيس_سكيلس_ش_سكيلس_ش_سكيل_بروفيدير_ريسولف": "advai.skill_sources.skills_sh.SkillsShSkillProvider.resolve",
    "ادڤاي_سكيل_ساورسيس_سكيلس_ش_سكيلس_ش_سكيل_بروفيدير_سيرتش": "advai.skill_sources.skills_sh.SkillsShSkillProvider.search",
    "ادڤاي_سكيل_ساورسيس_سكيلس_ش_سكيلس_ش_سكيل_بروفيدير_كان_هاندل": "advai.skill_sources.skills_sh.SkillsShSkillProvider.can_handle",
    "ادڤاي_سكيل_ساورسيس_سكيلس_ش_سكيلس_ش_سكيل_بروفيدير_ينستال": "advai.skill_sources.skills_sh.SkillsShSkillProvider.install",
    "ادڤاي_سكيلس_احذف_كل_سكيل_تارجيتس": "advai.skills.remove_all_skill_targets",
    "ادڤاي_سكيلس_تزامن_سكيل_إلى_بلاتفورم": "advai.skills.sync_skill_to_platform",
    "ادڤاي_سكيلس_حدّث_سكيل": "advai.skills.update_skill",
    "ادڤاي_سكيلس_ريسينك_سكيل_تارجيتس": "advai.skills.resync_skill_targets",
    "ادڤاي_سكيلس_ريوريت_سكيل_ساورك": "advai.skills.rewrite_skill_source",
    "ادڤاي_سكيلس_سيرتش_سكيلس": "advai.skills.search_skills",
    "ادڤاي_سكيلس_قائمة_جيثوب_ريبو_سكيلس": "advai.skills.list_github_repo_skills",
    "ادڤاي_سكيلس_قائمة_سكيل_تزامن_تارجيتس": "advai.skills.list_skill_sync_targets",
    "ادڤاي_سكيلس_قائمة_سكيلس": "advai.skills.list_skills",
    "ادڤاي_سكيلس_معلومات_سكيل": "advai.skills.info_skill",
    "ادڤاي_سكيلس_ونسينك_سكيل_فروم_بلاتفورم": "advai.skills.unsync_skill_from_platform",
    "ادڤاي_سكيلس_ونينستال_سكيل": "advai.skills.uninstall_skill",
    "ادڤاي_سكيلس_ينستال_جيثوب_سكيلس": "advai.skills.install_github_skills",
    "ادڤاي_سكيلس_ينستال_سكيل": "advai.skills.install_skill",
    "ادڤاي_كب_أضف_دوكومينت": "advai.kb.add_document",
    "ادڤاي_كب_إنشاء_كنوليدج_أساس": "advai.kb.create_knowledge_base",
    "ادڤاي_كب_تزامن_كنوليدج_أساس": "advai.kb.sync_knowledge_base",
    "ادڤاي_كب_سيرتش_كنوليدج_أساس": "advai.kb.search_knowledge_base",
    "ادڤاي_كلي_ماناجير_افيلابل_ماناجيرس": "advai.cli_manager.available_managers",
    "ادڤاي_كلي_ماناجير_بويلد_حدّث_كوماند": "advai.cli_manager.build_update_command",
    "ادڤاي_كلي_ماناجير_بويلد_ريكومينديد_حدّث_كوماند": "advai.cli_manager.build_recommended_update_command",
    "ادڤاي_كلي_ماناجير_بويلد_كلي_يكسيك_كوماند": "advai.cli_manager.build_cli_exec_command",
    "ادڤاي_كلي_ماناجير_بويلد_ونينستال_كوماند": "advai.cli_manager.build_uninstall_command",
    "ادڤاي_كلي_ماناجير_بويلد_يكستيرنال_كلي_حدّث_كوماند": "advai.cli_manager.build_external_cli_update_command",
    "ادڤاي_كلي_ماناجير_بويلد_يكستيرنال_كلي_ونينستال_كوماند": "advai.cli_manager.build_external_cli_uninstall_command",
    "ادڤاي_كلي_ماناجير_بويلد_يكستيرنال_كلي_ينستال_كوماند": "advai.cli_manager.build_external_cli_install_command",
    "ادڤاي_كلي_ماناجير_بويلد_ينستال_كوماند": "advai.cli_manager.build_install_command",
    "ادڤاي_كلي_ماناجير_جلب_افيلابل_كلي_معلومات": "advai.cli_manager.get_available_cli_info",
    "ادڤاي_كلي_ماناجير_جلب_يكستيرنال_كلي_معلومات": "advai.cli_manager.get_external_cli_info",
    "ادڤاي_كلي_ماناجير_ديتيكت_ينستال_ميثود": "advai.cli_manager.detect_install_method",
    "ادڤاي_كلي_ماناجير_ريسولف_ماناجير": "advai.cli_manager.resolve_manager",
    "ادڤاي_كلي_ماناجير_شغّل_باسثراوغ_كوماند": "advai.cli_manager.run_passthrough_command",
    "ادڤاي_كلي_ماناجير_شغّل_ماناجير_كوماند": "advai.cli_manager.run_manager_command",
    "ادڤاي_كلي_ماناجير_قائمة_افيلابل_كليس": "advai.cli_manager.list_available_clis",
    "ادڤاي_كلي_ماناجير_قائمة_جيثوب_ريبو_كليس": "advai.cli_manager.list_github_repo_clis",
    "ادڤاي_كلي_ماناجير_قائمة_كلي_تارجيتس": "advai.cli_manager.list_cli_targets",
    "ادڤاي_كلي_ماناجير_قائمة_يكستيرنال_كليس": "advai.cli_manager.list_external_clis",
    "ادڤاي_كلي_ماناجير_كلي_معلومات": "advai.cli_manager.cli_info",
    "ادڤاي_كلي_ماناجير_كلي_يكسيستس": "advai.cli_manager.cli_exists",
    "ادڤاي_كلي_ماناجير_لوكس_ليك_جيثوب_ورل": "advai.cli_manager.looks_like_github_url",
    "ادڤاي_كلي_ماناجير_وبينكلي_افيلابل": "advai.cli_manager.opencli_available",
    "ادڤاي_كلي_ماناجير_ينستال_جيثوب_كليس": "advai.cli_manager.install_github_clis",
    "ادڤاي_كلي_ماناجير_ينسور_ماناجير_افيلابل": "advai.cli_manager.ensure_manager_available",
    "ادڤاي_كلي_يكستيرنال_CLI_جمّع": "advai.cli.ExternalCLIGroup",
    "ادڤاي_كلي_يكستيرنال_CLI_جمّع_جلب_كوماند": "advai.cli.ExternalCLIGroup.get_command",
    "ادڤاي_ي_كلينت_AI_إعداد": "advai.ai_client.AIConfig",
    "ادڤاي_ي_كلينت_AI_كلينت_خطأ": "advai.ai_client.AIClientError",
    "ادڤاي_ي_كلينت_حمّل_ي_إعداد": "advai.ai_client.load_ai_config",
    "ادڤاي_ي_كلينت_ريكويست_تشات_كومبليتيون": "advai.ai_client.request_chat_completion",
    "ادڤاي_ي_كلينت_قائمة_سيليكتابل_اجينتس": "advai.ai_client.list_selectable_agents",
    "ادڤاي_ي_كلينت_قائمة_سيليكتابل_موديلس": "advai.ai_client.list_selectable_models",
}

ADVAI_CONSTS = {
    "ادڤاي_بروسير_بريدج_افتراضي_بروسير_STATE_DIR": "advai.browser_bridge.DEFAULT_BROWSER_STATE_DIR",
    "ادڤاي_بروسير_بريدج_افتراضي_بروسير_كونتيكست_ID": "advai.browser_bridge.DEFAULT_BROWSER_CONTEXT_ID",
    "ادڤاي_بروسير_بريدج_افتراضي_دايمون_HOST": "advai.browser_bridge.DEFAULT_DAEMON_HOST",
    "ادڤاي_بروسير_بريدج_افتراضي_دايمون_LOG_PATH": "advai.browser_bridge.DEFAULT_DAEMON_LOG_PATH",
    "ادڤاي_بروسير_بريدج_افتراضي_دايمون_PID_PATH": "advai.browser_bridge.DEFAULT_DAEMON_PID_PATH",
    "ادڤاي_بروسير_بريدج_افتراضي_دايمون_PORT": "advai.browser_bridge.DEFAULT_DAEMON_PORT",
    "ادڤاي_بروسير_بريدج_افتراضي_يكستينسيون_WAIT_مهلة": "advai.browser_bridge.DEFAULT_EXTENSION_WAIT_TIMEOUT",
    "ادڤاي_بروسير_بريدج_وبينكلي_هيدير_ERROR": "advai.browser_bridge.OPENCLI_HEADER_ERROR",
    "ادڤاي_بروسير_دايمون_افتراضي_بروسير_كونتيكست_ID": "advai.browser_daemon.DEFAULT_BROWSER_CONTEXT_ID",
    "ادڤاي_بروسير_دايمون_افتراضي_دايمون_HOST": "advai.browser_daemon.DEFAULT_DAEMON_HOST",
    "ادڤاي_بروسير_دايمون_افتراضي_دايمون_LOG_PATH": "advai.browser_daemon.DEFAULT_DAEMON_LOG_PATH",
    "ادڤاي_بروسير_دايمون_افتراضي_دايمون_PID_PATH": "advai.browser_daemon.DEFAULT_DAEMON_PID_PATH",
    "ادڤاي_بروسير_دايمون_افتراضي_دايمون_PORT": "advai.browser_daemon.DEFAULT_DAEMON_PORT",
    "ادڤاي_بروسير_دايمون_يكستينسيون_دايمون_BASE_URL": "advai.browser_daemon.EXTENSION_DAEMON_BASE_URL",
    "ادڤاي_بروسير_دايمون_يكستينسيون_دايمون_HOST": "advai.browser_daemon.EXTENSION_DAEMON_HOST",
    "ادڤاي_بروسير_دايمون_يكستينسيون_دايمون_PORT": "advai.browser_daemon.EXTENSION_DAEMON_PORT",
    "ادڤاي_توي_HELP_TEXT": "advai.tui.HELP_TEXT",
    "ادڤاي_توي_HELP_ستاتوس_TOKEN": "advai.tui.HELP_STATUS_TOKEN",
    "ادڤاي_توي_ويلكوم_TEXT": "advai.tui.WELCOME_TEXT",
    "ادڤاي_توي_ويلكوم_سوبتيتل": "advai.tui.WELCOME_SUBTITLE",
    "ادڤاي_سكيل_بلاتفورمس_إعداد_DIR": "advai.skill_platforms.CONFIG_DIR",
    "ادڤاي_سكيل_بلاتفورمس_بلاتفورم_إعداد_PATH": "advai.skill_platforms.PLATFORM_CONFIG_PATH",
    "ادڤاي_سكيلس_إعداد_DIR": "advai.skills.CONFIG_DIR",
    "ادڤاي_سكيلس_سكيلس_DIR": "advai.skills.SKILLS_DIR",
    "ادڤاي_كب_KBS_DIR": "advai.kb.KBS_DIR",
    "ادڤاي_كلي_CLIS_DIR": "advai.cli.CLIS_DIR",
    "ادڤاي_كلي_KBS_DIR": "advai.cli.KBS_DIR",
    "ادڤاي_كلي_إعداد_DIR": "advai.cli.CONFIG_DIR",
    "ادڤاي_كلي_افتراضي_بروسير_كونتيكست_ID": "advai.cli.DEFAULT_BROWSER_CONTEXT_ID",
    "ادڤاي_كلي_افتراضي_دايمون_HOST": "advai.cli.DEFAULT_DAEMON_HOST",
    "ادڤاي_كلي_افتراضي_دايمون_PORT": "advai.cli.DEFAULT_DAEMON_PORT",
    "ادڤاي_كلي_سكيلس_DIR": "advai.cli.SKILLS_DIR",
    "ادڤاي_كلي_ماناجير_BREW_فورمولا": "advai.cli_manager.BREW_FORMULA",
    "ادڤاي_كلي_ماناجير_CLIS_DIR": "advai.cli_manager.CLIS_DIR",
    "ادڤاي_كلي_ماناجير_باكاج_NAME": "advai.cli_manager.PACKAGE_NAME",
    "ادڤاي_ي_كلينت_افتراضي_AGENT": "advai.ai_client.DEFAULT_AGENT",
    "ادڤاي_ي_كلينت_افتراضي_BASE_URL": "advai.ai_client.DEFAULT_BASE_URL",
    "ادڤاي_ي_كلينت_افتراضي_MODEL": "advai.ai_client.DEFAULT_MODEL",
    "ادڤاي_ي_كلينت_افتراضي_سيستيم_برومبت": "advai.ai_client.DEFAULT_SYSTEM_PROMPT",
    "ادڤاي_ي_كلينت_افتراضي_مهلة": "advai.ai_client.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['advai', 'advai.ai_client', 'advai.browser_bridge', 'advai.browser_daemon', 'advai.cli', 'advai.cli_manager', 'advai.kb', 'advai.skill_platforms', 'advai.skill_sources.base', 'advai.skill_sources.github', 'advai.skill_sources.registry', 'advai.skill_sources.skills_sh', 'advai.skills', 'advai.tui']
IMPORT_CHECK = r"(?<![\w.])(?:advai)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADVAI_HELP = [
    "# advai - مكتبة advai للغة APL",
]

_ADVAI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _advai_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADVAI_CONSTS:
        return ADVAI_CONSTS[word]
    if word in ADVAI_FUNCS:
        return ADVAI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADVAI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADVAI_TOKEN.sub(_advai_replace, text)

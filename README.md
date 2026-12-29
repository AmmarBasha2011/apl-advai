Last updated: 2026-12-24

# مكتبة advai للغة APL

مكتبة advai للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `advai`.

## التثبيت

```
عمار مكتبة تحميل advai
```

أو من داخل مشروعك:

```apl
استورد advai
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `advai`، فلازم تكون متسطبة:

```
pip install advai-cli
```

## الكلمات اللي بتضيفها

**158 عنصراً عربياً** (الدوال: 118، الثوابت: 40).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ادڤاي_بروسير_بريدج_بروسير_بريدج_خطأ` | `advai.browser_bridge.BrowserBridgeError` | دالة |
| `ادڤاي_بروسير_بريدج_بروسير_بريدج_كلينت` | `advai.browser_bridge.BrowserBridgeClient` | دالة |
| `ادڤاي_بروسير_بريدج_بروسير_بريدج_كلينت_انتظار_فور_يكستينسيون` | `advai.browser_bridge.BrowserBridgeClient.wait_for_extension` | دالة |
| `ادڤاي_بروسير_بريدج_بروسير_بريدج_كلينت_بينج_دايمون` | `advai.browser_bridge.BrowserBridgeClient.ping_daemon` | دالة |
| `ادڤاي_بروسير_بريدج_بروسير_بريدج_كلينت_سيند_كوماند` | `advai.browser_bridge.BrowserBridgeClient.send_command` | دالة |
| `ادڤاي_بروسير_بريدج_بروسير_بريدج_كلينت_قائمة_يكستينسيونس` | `advai.browser_bridge.BrowserBridgeClient.list_extensions` | دالة |
| `ادڤاي_بروسير_بريدج_بروسير_بريدج_كلينت_كان_بدء_دايمون` | `advai.browser_bridge.BrowserBridgeClient.can_start_daemon` | دالة |
| `ادڤاي_بروسير_بريدج_بروسير_بريدج_كلينت_ينسور_دايمون` | `advai.browser_bridge.BrowserBridgeClient.ensure_daemon` | دالة |
| `ادڤاي_بروسير_بريدج_جديد_بروسير_كوماند_يد` | `advai.browser_bridge.new_browser_command_id` | دالة |
| `ادڤاي_بروسير_بريدج_حمّل_بروسير_كونتيكست_يد` | `advai.browser_bridge.load_browser_context_id` | دالة |
| `ادڤاي_بروسير_دايمون_ادفي_بروسير_دايمون_هاندلير` | `advai.browser_daemon.AdvaiBrowserDaemonHandler` | دالة |
| `ادڤاي_بروسير_دايمون_ادفي_بروسير_دايمون_هاندلير_دو_GET` | `advai.browser_daemon.AdvaiBrowserDaemonHandler.do_GET` | دالة |
| `ادڤاي_بروسير_دايمون_ادفي_بروسير_دايمون_هاندلير_دو_POST` | `advai.browser_daemon.AdvaiBrowserDaemonHandler.do_POST` | دالة |
| `ادڤاي_بروسير_دايمون_ادفي_بروسير_دايمون_هاندلير_سجل_ميساج` | `advai.browser_daemon.AdvaiBrowserDaemonHandler.log_message` | دالة |
| `ادڤاي_بروسير_دايمون_دايمون_خطأ` | `advai.browser_daemon.DaemonError` | دالة |
| `ادڤاي_بروسير_دايمون_مين` | `advai.browser_daemon.main` | دالة |
| `ادڤاي_بروسير_دايمون_يكستينسيون_دايمون_كلينت` | `advai.browser_daemon.ExtensionDaemonClient` | دالة |
| `ادڤاي_بروسير_دايمون_يكستينسيون_دايمون_كلينت_بينج` | `advai.browser_daemon.ExtensionDaemonClient.ping` | دالة |
| `ادڤاي_بروسير_دايمون_يكستينسيون_دايمون_كلينت_سيند_كوماند` | `advai.browser_daemon.ExtensionDaemonClient.send_command` | دالة |
| `ادڤاي_بروسير_دايمون_يكستينسيون_دايمون_كلينت_قائمة_يكستينسيونس` | `advai.browser_daemon.ExtensionDaemonClient.list_extensions` | دالة |
| `ادڤاي_بروسير_دايمون_يكستينسيون_دايمون_كلينت_ينسور_دايمون` | `advai.browser_daemon.ExtensionDaemonClient.ensure_daemon` | دالة |
| `ادڤاي_بروسير_دايمون_يكستينسيون_معلومات` | `advai.browser_daemon.ExtensionInfo` | دالة |
| `ادڤاي_بروسير_دايمون_يمبيديد_يكستينسيون_دايمون` | `advai.browser_daemon.EmbeddedExtensionDaemon` | دالة |
| `ادڤاي_بروسير_دايمون_يمبيديد_يكستينسيون_دايمون_إيقاف_باكجراوند` | `advai.browser_daemon.EmbeddedExtensionDaemon.stop_background` | دالة |
| `ادڤاي_بروسير_دايمون_يمبيديد_يكستينسيون_دايمون_بدء` | `advai.browser_daemon.EmbeddedExtensionDaemon.start` | دالة |
| `ادڤاي_بروسير_دايمون_يمبيديد_يكستينسيون_دايمون_بدء_باكجراوند` | `advai.browser_daemon.EmbeddedExtensionDaemon.start_background` | دالة |
| `ادڤاي_بروسير_دايمون_يمبيديد_يكستينسيون_دايمون_سيند_كوماند` | `advai.browser_daemon.EmbeddedExtensionDaemon.send_command` | دالة |
| `ادڤاي_بروسير_دايمون_يمبيديد_يكستينسيون_دايمون_شوتدون` | `advai.browser_daemon.EmbeddedExtensionDaemon.shutdown` | دالة |
| `ادڤاي_بروسير_دايمون_يمبيديد_يكستينسيون_دايمون_قائمة_يكستينسيونس` | `advai.browser_daemon.EmbeddedExtensionDaemon.list_extensions` | دالة |
| `ادڤاي_بروسير_دايمون_ينتيرنال_بروسير_بريدج` | `advai.browser_daemon.InternalBrowserBridge` | دالة |
| `ادڤاي_بروسير_دايمون_ينتيرنال_بروسير_بريدج_قائمة_يكستينسيونس` | `advai.browser_daemon.InternalBrowserBridge.list_extensions` | دالة |
| `ادڤاي_بروسير_دايمون_ينتيرنال_بروسير_بريدج_هاندل_كوماند` | `advai.browser_daemon.InternalBrowserBridge.handle_command` | دالة |
| `ادڤاي_توي_بارس_توي_كوماند` | `advai.tui.parse_tui_command` | دالة |
| `ادڤاي_توي_شغّل_توي` | `advai.tui.run_tui` | دالة |
| `ادڤاي_سكيل_بلاتفورمس_أضف_كوستوم_بلاتفورم` | `advai.skill_platforms.add_custom_platform` | دالة |
| `ادڤاي_سكيل_بلاتفورمس_احذف_كوستوم_بلاتفورم` | `advai.skill_platforms.remove_custom_platform` | دالة |
| `ادڤاي_سكيل_بلاتفورمس_امسح_بلاتفورم_وفيريد` | `advai.skill_platforms.clear_platform_override` | دالة |
| `ادڤاي_سكيل_بلاتفورمس_جلب_سكيل_بلاتفورم` | `advai.skill_platforms.get_skill_platform` | دالة |
| `ادڤاي_سكيل_بلاتفورمس_ريسولف_بلاتفورم_تارجيت` | `advai.skill_platforms.resolve_platform_target` | دالة |
| `ادڤاي_سكيل_بلاتفورمس_ضبط_بلاتفورم_وفيريد` | `advai.skill_platforms.set_platform_override` | دالة |
| `ادڤاي_سكيل_بلاتفورمس_قائمة_سكيل_بلاتفورمس` | `advai.skill_platforms.list_skill_platforms` | دالة |
| `ادڤاي_سكيل_ساورسيس_أساس_ريسولفيد_سكيل` | `advai.skill_sources.base.ResolvedSkill` | دالة |
| `ادڤاي_سكيل_ساورسيس_أساس_سكيل_ساورك_بروفيدير` | `advai.skill_sources.base.SkillSourceProvider` | دالة |
| `ادڤاي_سكيل_ساورسيس_أساس_سكيل_ساورك_بروفيدير_حدّث` | `advai.skill_sources.base.SkillSourceProvider.update` | دالة |
| `ادڤاي_سكيل_ساورسيس_أساس_سكيل_ساورك_بروفيدير_ريسولف` | `advai.skill_sources.base.SkillSourceProvider.resolve` | دالة |
| `ادڤاي_سكيل_ساورسيس_أساس_سكيل_ساورك_بروفيدير_سيرتش` | `advai.skill_sources.base.SkillSourceProvider.search` | دالة |
| `ادڤاي_سكيل_ساورسيس_أساس_سكيل_ساورك_بروفيدير_كان_هاندل` | `advai.skill_sources.base.SkillSourceProvider.can_handle` | دالة |
| `ادڤاي_سكيل_ساورسيس_أساس_سكيل_ساورك_بروفيدير_ينستال` | `advai.skill_sources.base.SkillSourceProvider.install` | دالة |
| `ادڤاي_سكيل_ساورسيس_أساس_سكيل_سيرتش_نتيجة` | `advai.skill_sources.base.SkillSearchResult` | دالة |
| `ادڤاي_سكيل_ساورسيس_جيثوب_جيت_هوب_سكيل_بروفيدير` | `advai.skill_sources.github.GitHubSkillProvider` | دالة |
| `ادڤاي_سكيل_ساورسيس_جيثوب_جيت_هوب_سكيل_بروفيدير_حدّث` | `advai.skill_sources.github.GitHubSkillProvider.update` | دالة |
| `ادڤاي_سكيل_ساورسيس_جيثوب_جيت_هوب_سكيل_بروفيدير_ريسولف` | `advai.skill_sources.github.GitHubSkillProvider.resolve` | دالة |
| `ادڤاي_سكيل_ساورسيس_جيثوب_جيت_هوب_سكيل_بروفيدير_سيرتش` | `advai.skill_sources.github.GitHubSkillProvider.search` | دالة |
| `ادڤاي_سكيل_ساورسيس_جيثوب_جيت_هوب_سكيل_بروفيدير_قائمة_ريبو_سكيلس` | `advai.skill_sources.github.GitHubSkillProvider.list_repo_skills` | دالة |
| `ادڤاي_سكيل_ساورسيس_جيثوب_جيت_هوب_سكيل_بروفيدير_كان_هاندل` | `advai.skill_sources.github.GitHubSkillProvider.can_handle` | دالة |
| `ادڤاي_سكيل_ساورسيس_جيثوب_جيت_هوب_سكيل_بروفيدير_ينستال` | `advai.skill_sources.github.GitHubSkillProvider.install` | دالة |
| `ادڤاي_سكيل_ساورسيس_جيثوب_جيت_هوب_سكيل_بروفيدير_ينستال_كثير` | `advai.skill_sources.github.GitHubSkillProvider.install_many` | دالة |
| `ادڤاي_سكيل_ساورسيس_ريجيستري_جلب_بروفيدير` | `advai.skill_sources.registry.get_provider` | دالة |
| `ادڤاي_سكيل_ساورسيس_ريجيستري_ديتيكت_بروفيدير_فروم_سبيك` | `advai.skill_sources.registry.detect_provider_from_spec` | دالة |
| `ادڤاي_سكيل_ساورسيس_ريجيستري_سيرتش_بروفيديرس` | `advai.skill_sources.registry.search_providers` | دالة |
| `ادڤاي_سكيل_ساورسيس_ريجيستري_قائمة_بروفيديرس` | `advai.skill_sources.registry.list_providers` | دالة |
| `ادڤاي_سكيل_ساورسيس_سكيلس_ش_سكيلس_ش_سكيل_بروفيدير` | `advai.skill_sources.skills_sh.SkillsShSkillProvider` | دالة |
| `ادڤاي_سكيل_ساورسيس_سكيلس_ش_سكيلس_ش_سكيل_بروفيدير_حدّث` | `advai.skill_sources.skills_sh.SkillsShSkillProvider.update` | دالة |
| `ادڤاي_سكيل_ساورسيس_سكيلس_ش_سكيلس_ش_سكيل_بروفيدير_ريسولف` | `advai.skill_sources.skills_sh.SkillsShSkillProvider.resolve` | دالة |
| `ادڤاي_سكيل_ساورسيس_سكيلس_ش_سكيلس_ش_سكيل_بروفيدير_سيرتش` | `advai.skill_sources.skills_sh.SkillsShSkillProvider.search` | دالة |
| `ادڤاي_سكيل_ساورسيس_سكيلس_ش_سكيلس_ش_سكيل_بروفيدير_كان_هاندل` | `advai.skill_sources.skills_sh.SkillsShSkillProvider.can_handle` | دالة |
| `ادڤاي_سكيل_ساورسيس_سكيلس_ش_سكيلس_ش_سكيل_بروفيدير_ينستال` | `advai.skill_sources.skills_sh.SkillsShSkillProvider.install` | دالة |
| `ادڤاي_سكيلس_احذف_كل_سكيل_تارجيتس` | `advai.skills.remove_all_skill_targets` | دالة |
| `ادڤاي_سكيلس_تزامن_سكيل_إلى_بلاتفورم` | `advai.skills.sync_skill_to_platform` | دالة |
| `ادڤاي_سكيلس_حدّث_سكيل` | `advai.skills.update_skill` | دالة |
| `ادڤاي_سكيلس_ريسينك_سكيل_تارجيتس` | `advai.skills.resync_skill_targets` | دالة |
| `ادڤاي_سكيلس_ريوريت_سكيل_ساورك` | `advai.skills.rewrite_skill_source` | دالة |
| `ادڤاي_سكيلس_سيرتش_سكيلس` | `advai.skills.search_skills` | دالة |
| `ادڤاي_سكيلس_قائمة_جيثوب_ريبو_سكيلس` | `advai.skills.list_github_repo_skills` | دالة |
| `ادڤاي_سكيلس_قائمة_سكيل_تزامن_تارجيتس` | `advai.skills.list_skill_sync_targets` | دالة |
| `ادڤاي_سكيلس_قائمة_سكيلس` | `advai.skills.list_skills` | دالة |
| `ادڤاي_سكيلس_معلومات_سكيل` | `advai.skills.info_skill` | دالة |
| `ادڤاي_سكيلس_ونسينك_سكيل_فروم_بلاتفورم` | `advai.skills.unsync_skill_from_platform` | دالة |
| `ادڤاي_سكيلس_ونينستال_سكيل` | `advai.skills.uninstall_skill` | دالة |
| `ادڤاي_سكيلس_ينستال_جيثوب_سكيلس` | `advai.skills.install_github_skills` | دالة |
| `ادڤاي_سكيلس_ينستال_سكيل` | `advai.skills.install_skill` | دالة |
| `ادڤاي_كب_أضف_دوكومينت` | `advai.kb.add_document` | دالة |
| `ادڤاي_كب_إنشاء_كنوليدج_أساس` | `advai.kb.create_knowledge_base` | دالة |
| `ادڤاي_كب_تزامن_كنوليدج_أساس` | `advai.kb.sync_knowledge_base` | دالة |
| `ادڤاي_كب_سيرتش_كنوليدج_أساس` | `advai.kb.search_knowledge_base` | دالة |
| `ادڤاي_كلي_ماناجير_افيلابل_ماناجيرس` | `advai.cli_manager.available_managers` | دالة |
| `ادڤاي_كلي_ماناجير_بويلد_حدّث_كوماند` | `advai.cli_manager.build_update_command` | دالة |
| `ادڤاي_كلي_ماناجير_بويلد_ريكومينديد_حدّث_كوماند` | `advai.cli_manager.build_recommended_update_command` | دالة |
| `ادڤاي_كلي_ماناجير_بويلد_كلي_يكسيك_كوماند` | `advai.cli_manager.build_cli_exec_command` | دالة |
| `ادڤاي_كلي_ماناجير_بويلد_ونينستال_كوماند` | `advai.cli_manager.build_uninstall_command` | دالة |
| `ادڤاي_كلي_ماناجير_بويلد_يكستيرنال_كلي_حدّث_كوماند` | `advai.cli_manager.build_external_cli_update_command` | دالة |
| `ادڤاي_كلي_ماناجير_بويلد_يكستيرنال_كلي_ونينستال_كوماند` | `advai.cli_manager.build_external_cli_uninstall_command` | دالة |
| `ادڤاي_كلي_ماناجير_بويلد_يكستيرنال_كلي_ينستال_كوماند` | `advai.cli_manager.build_external_cli_install_command` | دالة |
| `ادڤاي_كلي_ماناجير_بويلد_ينستال_كوماند` | `advai.cli_manager.build_install_command` | دالة |
| `ادڤاي_كلي_ماناجير_جلب_افيلابل_كلي_معلومات` | `advai.cli_manager.get_available_cli_info` | دالة |
| `ادڤاي_كلي_ماناجير_جلب_يكستيرنال_كلي_معلومات` | `advai.cli_manager.get_external_cli_info` | دالة |
| `ادڤاي_كلي_ماناجير_ديتيكت_ينستال_ميثود` | `advai.cli_manager.detect_install_method` | دالة |
| `ادڤاي_كلي_ماناجير_ريسولف_ماناجير` | `advai.cli_manager.resolve_manager` | دالة |
| `ادڤاي_كلي_ماناجير_شغّل_باسثراوغ_كوماند` | `advai.cli_manager.run_passthrough_command` | دالة |
| `ادڤاي_كلي_ماناجير_شغّل_ماناجير_كوماند` | `advai.cli_manager.run_manager_command` | دالة |
| `ادڤاي_كلي_ماناجير_قائمة_افيلابل_كليس` | `advai.cli_manager.list_available_clis` | دالة |
| `ادڤاي_كلي_ماناجير_قائمة_جيثوب_ريبو_كليس` | `advai.cli_manager.list_github_repo_clis` | دالة |
| `ادڤاي_كلي_ماناجير_قائمة_كلي_تارجيتس` | `advai.cli_manager.list_cli_targets` | دالة |
| `ادڤاي_كلي_ماناجير_قائمة_يكستيرنال_كليس` | `advai.cli_manager.list_external_clis` | دالة |
| `ادڤاي_كلي_ماناجير_كلي_معلومات` | `advai.cli_manager.cli_info` | دالة |
| `ادڤاي_كلي_ماناجير_كلي_يكسيستس` | `advai.cli_manager.cli_exists` | دالة |
| `ادڤاي_كلي_ماناجير_لوكس_ليك_جيثوب_ورل` | `advai.cli_manager.looks_like_github_url` | دالة |
| `ادڤاي_كلي_ماناجير_وبينكلي_افيلابل` | `advai.cli_manager.opencli_available` | دالة |
| `ادڤاي_كلي_ماناجير_ينستال_جيثوب_كليس` | `advai.cli_manager.install_github_clis` | دالة |
| `ادڤاي_كلي_ماناجير_ينسور_ماناجير_افيلابل` | `advai.cli_manager.ensure_manager_available` | دالة |
| `ادڤاي_كلي_يكستيرنال_CLI_جمّع` | `advai.cli.ExternalCLIGroup` | دالة |
| `ادڤاي_كلي_يكستيرنال_CLI_جمّع_جلب_كوماند` | `advai.cli.ExternalCLIGroup.get_command` | دالة |
| `ادڤاي_ي_كلينت_AI_إعداد` | `advai.ai_client.AIConfig` | دالة |
| `ادڤاي_ي_كلينت_AI_كلينت_خطأ` | `advai.ai_client.AIClientError` | دالة |
| `ادڤاي_ي_كلينت_حمّل_ي_إعداد` | `advai.ai_client.load_ai_config` | دالة |
| `ادڤاي_ي_كلينت_ريكويست_تشات_كومبليتيون` | `advai.ai_client.request_chat_completion` | دالة |
| `ادڤاي_ي_كلينت_قائمة_سيليكتابل_اجينتس` | `advai.ai_client.list_selectable_agents` | دالة |
| `ادڤاي_ي_كلينت_قائمة_سيليكتابل_موديلس` | `advai.ai_client.list_selectable_models` | دالة |
| `ادڤاي_بروسير_بريدج_افتراضي_بروسير_STATE_DIR` | `advai.browser_bridge.DEFAULT_BROWSER_STATE_DIR` | ثابت |
| `ادڤاي_بروسير_بريدج_افتراضي_بروسير_كونتيكست_ID` | `advai.browser_bridge.DEFAULT_BROWSER_CONTEXT_ID` | ثابت |
| `ادڤاي_بروسير_بريدج_افتراضي_دايمون_HOST` | `advai.browser_bridge.DEFAULT_DAEMON_HOST` | ثابت |
| `ادڤاي_بروسير_بريدج_افتراضي_دايمون_LOG_PATH` | `advai.browser_bridge.DEFAULT_DAEMON_LOG_PATH` | ثابت |
| `ادڤاي_بروسير_بريدج_افتراضي_دايمون_PID_PATH` | `advai.browser_bridge.DEFAULT_DAEMON_PID_PATH` | ثابت |
| `ادڤاي_بروسير_بريدج_افتراضي_دايمون_PORT` | `advai.browser_bridge.DEFAULT_DAEMON_PORT` | ثابت |
| `ادڤاي_بروسير_بريدج_افتراضي_يكستينسيون_WAIT_مهلة` | `advai.browser_bridge.DEFAULT_EXTENSION_WAIT_TIMEOUT` | ثابت |
| `ادڤاي_بروسير_بريدج_وبينكلي_هيدير_ERROR` | `advai.browser_bridge.OPENCLI_HEADER_ERROR` | ثابت |
| `ادڤاي_بروسير_دايمون_افتراضي_بروسير_كونتيكست_ID` | `advai.browser_daemon.DEFAULT_BROWSER_CONTEXT_ID` | ثابت |
| `ادڤاي_بروسير_دايمون_افتراضي_دايمون_HOST` | `advai.browser_daemon.DEFAULT_DAEMON_HOST` | ثابت |
| `ادڤاي_بروسير_دايمون_افتراضي_دايمون_LOG_PATH` | `advai.browser_daemon.DEFAULT_DAEMON_LOG_PATH` | ثابت |
| `ادڤاي_بروسير_دايمون_افتراضي_دايمون_PID_PATH` | `advai.browser_daemon.DEFAULT_DAEMON_PID_PATH` | ثابت |
| `ادڤاي_بروسير_دايمون_افتراضي_دايمون_PORT` | `advai.browser_daemon.DEFAULT_DAEMON_PORT` | ثابت |
| `ادڤاي_بروسير_دايمون_يكستينسيون_دايمون_BASE_URL` | `advai.browser_daemon.EXTENSION_DAEMON_BASE_URL` | ثابت |
| `ادڤاي_بروسير_دايمون_يكستينسيون_دايمون_HOST` | `advai.browser_daemon.EXTENSION_DAEMON_HOST` | ثابت |
| `ادڤاي_بروسير_دايمون_يكستينسيون_دايمون_PORT` | `advai.browser_daemon.EXTENSION_DAEMON_PORT` | ثابت |
| `ادڤاي_توي_HELP_TEXT` | `advai.tui.HELP_TEXT` | ثابت |
| `ادڤاي_توي_HELP_ستاتوس_TOKEN` | `advai.tui.HELP_STATUS_TOKEN` | ثابت |
| `ادڤاي_توي_ويلكوم_TEXT` | `advai.tui.WELCOME_TEXT` | ثابت |
| `ادڤاي_توي_ويلكوم_سوبتيتل` | `advai.tui.WELCOME_SUBTITLE` | ثابت |
| `ادڤاي_سكيل_بلاتفورمس_إعداد_DIR` | `advai.skill_platforms.CONFIG_DIR` | ثابت |
| `ادڤاي_سكيل_بلاتفورمس_بلاتفورم_إعداد_PATH` | `advai.skill_platforms.PLATFORM_CONFIG_PATH` | ثابت |
| `ادڤاي_سكيلس_إعداد_DIR` | `advai.skills.CONFIG_DIR` | ثابت |
| `ادڤاي_سكيلس_سكيلس_DIR` | `advai.skills.SKILLS_DIR` | ثابت |
| `ادڤاي_كب_KBS_DIR` | `advai.kb.KBS_DIR` | ثابت |
| `ادڤاي_كلي_CLIS_DIR` | `advai.cli.CLIS_DIR` | ثابت |
| `ادڤاي_كلي_KBS_DIR` | `advai.cli.KBS_DIR` | ثابت |
| `ادڤاي_كلي_إعداد_DIR` | `advai.cli.CONFIG_DIR` | ثابت |
| `ادڤاي_كلي_افتراضي_بروسير_كونتيكست_ID` | `advai.cli.DEFAULT_BROWSER_CONTEXT_ID` | ثابت |
| `ادڤاي_كلي_افتراضي_دايمون_HOST` | `advai.cli.DEFAULT_DAEMON_HOST` | ثابت |
| `ادڤاي_كلي_افتراضي_دايمون_PORT` | `advai.cli.DEFAULT_DAEMON_PORT` | ثابت |
| `ادڤاي_كلي_سكيلس_DIR` | `advai.cli.SKILLS_DIR` | ثابت |
| `ادڤاي_كلي_ماناجير_BREW_فورمولا` | `advai.cli_manager.BREW_FORMULA` | ثابت |
| `ادڤاي_كلي_ماناجير_CLIS_DIR` | `advai.cli_manager.CLIS_DIR` | ثابت |
| `ادڤاي_كلي_ماناجير_باكاج_NAME` | `advai.cli_manager.PACKAGE_NAME` | ثابت |
| `ادڤاي_ي_كلينت_افتراضي_AGENT` | `advai.ai_client.DEFAULT_AGENT` | ثابت |
| `ادڤاي_ي_كلينت_افتراضي_BASE_URL` | `advai.ai_client.DEFAULT_BASE_URL` | ثابت |
| `ادڤاي_ي_كلينت_افتراضي_MODEL` | `advai.ai_client.DEFAULT_MODEL` | ثابت |
| `ادڤاي_ي_كلينت_افتراضي_سيستيم_برومبت` | `advai.ai_client.DEFAULT_SYSTEM_PROMPT` | ثابت |
| `ادڤاي_ي_كلينت_افتراضي_مهلة` | `advai.ai_client.DEFAULT_TIMEOUT` | ثابت |

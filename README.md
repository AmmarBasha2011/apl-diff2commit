Last updated: 2026-12-07

# مكتبة diff2commit للغة APL

مكتبة diff2commit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `diff2commit`.

## التثبيت

```
عمار مكتبة تحميل diff2commit
```

أو من داخل مشروعك:

```apl
استورد diff2commit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `diff2commit`، فلازم تكون متسطبة:

```
pip install diff2commit
```

## الكلمات اللي بتضيفها

**74 عنصراً عربياً** (الدوال: 70، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديف_2_كوميت_إعداد_حمّل_إعداد` | `diff2commit.config.load_config` | دالة |
| `ديف_2_كوميت_إعداد_ديف_2_كوميت_إعداد` | `diff2commit.config.Diff2CommitConfig` | دالة |
| `ديف_2_كوميت_إعداد_ديف_2_كوميت_إعداد_جلب_إعداد_مسار` | `diff2commit.config.Diff2CommitConfig.get_config_path` | دالة |
| `ديف_2_كوميت_إعداد_ديف_2_كوميت_إعداد_جلب_وساج_دب_مسار` | `diff2commit.config.Diff2CommitConfig.get_usage_db_path` | دالة |
| `ديف_2_كوميت_إعداد_ديف_2_كوميت_إعداد_فاليدات_ابي_مفتاح` | `diff2commit.config.Diff2CommitConfig.validate_api_key` | دالة |
| `ديف_2_كوميت_برومبتس_بويلد_كوستوم_برومبت` | `diff2commit.prompts.build_custom_prompt` | دالة |
| `ديف_2_كوميت_برومبتس_بويلد_كوميت_برومبت` | `diff2commit.prompts.build_commit_prompt` | دالة |
| `ديف_2_كوميت_جيت_وبيراتيونس_جيت_وبيراتيونس` | `diff2commit.git_operations.GitOperations` | دالة |
| `ديف_2_كوميت_جيت_وبيراتيونس_جيت_وبيراتيونس_جلب_ريبو_معلومات` | `diff2commit.git_operations.GitOperations.get_repo_info` | دالة |
| `ديف_2_كوميت_جيت_وبيراتيونس_جيت_وبيراتيونس_جلب_ستاجيد_ديف` | `diff2commit.git_operations.GitOperations.get_staged_diff` | دالة |
| `ديف_2_كوميت_جيت_وبيراتيونس_جيت_وبيراتيونس_كوميت_تشانجيس` | `diff2commit.git_operations.GitOperations.commit_changes` | دالة |
| `ديف_2_كوميت_جيت_وبيراتيونس_جيت_وبيراتيونس_يملك_ستاجيد_تشانجيس` | `diff2commit.git_operations.GitOperations.has_staged_changes` | دالة |
| `ديف_2_كوميت_جيت_وبيراتيونس_ديف_سوماري` | `diff2commit.git_operations.DiffSummary` | دالة |
| `ديف_2_كوميت_فاليداتورس_كوميت_ميساج_فاليداتور` | `diff2commit.validators.CommitMessageValidator` | دالة |
| `ديف_2_كوميت_فاليداتورس_كوميت_ميساج_فاليداتور_سوجيست_نوع` | `diff2commit.validators.CommitMessageValidator.suggest_type` | دالة |
| `ديف_2_كوميت_فاليداتورس_كوميت_ميساج_فاليداتور_فاليدات_بودي_سطر_طول` | `diff2commit.validators.CommitMessageValidator.validate_body_line_length` | دالة |
| `ديف_2_كوميت_فاليداتورس_كوميت_ميساج_فاليداتور_فاليدات_سوبجيكت_طول` | `diff2commit.validators.CommitMessageValidator.validate_subject_length` | دالة |
| `ديف_2_كوميت_فاليداتورس_كوميت_ميساج_فاليداتور_فاليدات_كونفينتيونال` | `diff2commit.validators.CommitMessageValidator.validate_conventional` | دالة |
| `ديف_2_كوميت_فاليداتورس_كوميت_ميساج_فاليداتور_يكستراكت_بريكينج_تشانجيس` | `diff2commit.validators.CommitMessageValidator.extract_breaking_changes` | دالة |
| `ديف_2_كوميت_كلي_إعداد` | `diff2commit.cli.config` | دالة |
| `ديف_2_كوميت_كلي_جلب_بروفيدير` | `diff2commit.cli.get_provider` | دالة |
| `ديف_2_كوميت_كلي_جينيرات` | `diff2commit.cli.generate` | دالة |
| `ديف_2_كوميت_كلي_فيرسيون` | `diff2commit.cli.version` | دالة |
| `ديف_2_كوميت_كلي_مين` | `diff2commit.cli.main` | دالة |
| `ديف_2_كوميت_كلي_وساج` | `diff2commit.cli.usage` | دالة |
| `ديف_2_كوميت_وساج_تراكير_وساج_تراكير` | `diff2commit.usage_tracker.UsageTracker` | دالة |
| `ديف_2_كوميت_وساج_تراكير_وساج_تراكير_تشيك_مونثلي_حد` | `diff2commit.usage_tracker.UsageTracker.check_monthly_limit` | دالة |
| `ديف_2_كوميت_وساج_تراكير_وساج_تراكير_جلب_إجمالي_وساج` | `diff2commit.usage_tracker.UsageTracker.get_total_usage` | دالة |
| `ديف_2_كوميت_وساج_تراكير_وساج_تراكير_جلب_ريسينت_وساج` | `diff2commit.usage_tracker.UsageTracker.get_recent_usage` | دالة |
| `ديف_2_كوميت_وساج_تراكير_وساج_تراكير_جلب_مونثلي_وساج` | `diff2commit.usage_tracker.UsageTracker.get_monthly_usage` | دالة |
| `ديف_2_كوميت_وساج_تراكير_وساج_تراكير_جلب_وساج_حسب_بروفيدير` | `diff2commit.usage_tracker.UsageTracker.get_usage_by_provider` | دالة |
| `ديف_2_كوميت_وساج_تراكير_وساج_تراكير_ريكورد_وساج` | `diff2commit.usage_tracker.UsageTracker.record_usage` | دالة |
| `ديف_2_كوميت_وساج_تراكير_وساج_ريكورد` | `diff2commit.usage_tracker.UsageRecord` | دالة |
| `ديف_2_كوميت_وي_كونسول_إنشاء_بروجريس` | `diff2commit.ui.console.create_progress` | دالة |
| `ديف_2_كوميت_وي_كونسول_برينت_خطأ` | `diff2commit.ui.console.print_error` | دالة |
| `ديف_2_كوميت_وي_كونسول_برينت_سوكسيس` | `diff2commit.ui.console.print_success` | دالة |
| `ديف_2_كوميت_وي_كونسول_برينت_معلومات` | `diff2commit.ui.console.print_info` | دالة |
| `ديف_2_كوميت_وي_كونسول_برينت_وارنينج` | `diff2commit.ui.console.print_warning` | دالة |
| `ديف_2_كوميت_وي_كونسول_ديسبلي_ديف_سوماري` | `diff2commit.ui.console.display_diff_summary` | دالة |
| `ديف_2_كوميت_وي_كونسول_ديسبلي_كوميت_ميساج` | `diff2commit.ui.console.display_commit_message` | دالة |
| `ديف_2_كوميت_وي_كونسول_ديسبلي_وساج_إحصاءات` | `diff2commit.ui.console.display_usage_stats` | دالة |
| `ديف_2_كوميت_وي_ينتيراكتيف_ينتيراكتيف_يديتور` | `diff2commit.ui.interactive.InteractiveEditor` | دالة |
| `ديف_2_كوميت_وي_ينتيراكتيف_ينتيراكتيف_يديتور_ريفيو_اند_يديت` | `diff2commit.ui.interactive.InteractiveEditor.review_and_edit` | دالة |
| `ديف_2_كوميت_وي_ينتيراكتيف_ينتيراكتيف_يديتور_سيمبل_كونفيرم` | `diff2commit.ui.interactive.InteractiveEditor.simple_confirm` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_أساس_AI_بروفيدير` | `diff2commit.ai_providers.base.AIProvider` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_أساس_AI_بروفيدير_جلب_موديل_معلومات` | `diff2commit.ai_providers.base.AIProvider.get_model_info` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_أساس_AI_بروفيدير_جينيرات_كوميت_ميساج` | `diff2commit.ai_providers.base.AIProvider.generate_commit_message` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_أساس_AI_بروفيدير_فاليدات_كريدينتيالس` | `diff2commit.ai_providers.base.AIProvider.validate_credentials` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_أساس_كوميت_ميساج` | `diff2commit.ai_providers.base.CommitMessage` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_أساس_كوميت_ميساج_فاليدات_كونفينتيونال` | `diff2commit.ai_providers.base.CommitMessage.validate_conventional` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_أساس_كوميت_ميساج_فورمات` | `diff2commit.ai_providers.base.CommitMessage.format` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_انثروبيك_بروفيدير_انثروبيك_بروفيدير` | `diff2commit.ai_providers.anthropic_provider.AnthropicProvider` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_انثروبيك_بروفيدير_انثروبيك_بروفيدير_جلب_موديل_معلومات` | `diff2commit.ai_providers.anthropic_provider.AnthropicProvider.get_model_info` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_انثروبيك_بروفيدير_انثروبيك_بروفيدير_جينيرات_كوميت_ميساج` | `diff2commit.ai_providers.anthropic_provider.AnthropicProvider.generate_commit_message` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_انثروبيك_بروفيدير_انثروبيك_بروفيدير_فاليدات_كريدينتيالس` | `diff2commit.ai_providers.anthropic_provider.AnthropicProvider.validate_credentials` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_جيميني_بروفيدير_جيميني_بروفيدير` | `diff2commit.ai_providers.gemini_provider.GeminiProvider` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_جيميني_بروفيدير_جيميني_بروفيدير_جلب_موديل_معلومات` | `diff2commit.ai_providers.gemini_provider.GeminiProvider.get_model_info` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_جيميني_بروفيدير_جيميني_بروفيدير_جينيرات_كوميت_ميساج` | `diff2commit.ai_providers.gemini_provider.GeminiProvider.generate_commit_message` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_جيميني_بروفيدير_جيميني_بروفيدير_فاليدات_كريدينتيالس` | `diff2commit.ai_providers.gemini_provider.GeminiProvider.validate_credentials` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_وبيني_بروفيدير_افتح_AI_بروفيدير` | `diff2commit.ai_providers.openai_provider.OpenAIProvider` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_وبيني_بروفيدير_افتح_AI_بروفيدير_جلب_موديل_معلومات` | `diff2commit.ai_providers.openai_provider.OpenAIProvider.get_model_info` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_وبيني_بروفيدير_افتح_AI_بروفيدير_جينيرات_كوميت_ميساج` | `diff2commit.ai_providers.openai_provider.OpenAIProvider.generate_commit_message` | دالة |
| `ديف_2_كوميت_ي_بروفيديرس_وبيني_بروفيدير_افتح_AI_بروفيدير_فاليدات_كريدينتيالس` | `diff2commit.ai_providers.openai_provider.OpenAIProvider.validate_credentials` | دالة |
| `ديف_2_كوميت_يكسيبتيونس_AI_بروفيدير_خطأ` | `diff2commit.exceptions.AIProviderError` | دالة |
| `ديف_2_كوميت_يكسيبتيونس_AI_كوميت_خطأ` | `diff2commit.exceptions.AICommitError` | دالة |
| `ديف_2_كوميت_يكسيبتيونس_جيت_ريبوسيتوري_خطأ` | `diff2commit.exceptions.GitRepositoryError` | دالة |
| `ديف_2_كوميت_يكسيبتيونس_كوست_حد_يكسيديد_خطأ` | `diff2commit.exceptions.CostLimitExceededError` | دالة |
| `ديف_2_كوميت_يكسيبتيونس_كونفيجوراتيون_خطأ` | `diff2commit.exceptions.ConfigurationError` | دالة |
| `ديف_2_كوميت_يكسيبتيونس_نو_ستاجيد_تشانجيس_خطأ` | `diff2commit.exceptions.NoStagedChangesError` | دالة |
| `ديف_2_كوميت_يكسيبتيونس_ينفاليد_كوميت_ميساج_خطأ` | `diff2commit.exceptions.InvalidCommitMessageError` | دالة |
| `ديف_2_كوميت_برومبتس_سيستيم_برومبت` | `diff2commit.prompts.SYSTEM_PROMPT` | ثابت |
| `ديف_2_كوميت_ي_بروفيديرس_انثروبيك_بروفيدير_سيستيم_برومبت` | `diff2commit.ai_providers.anthropic_provider.SYSTEM_PROMPT` | ثابت |
| `ديف_2_كوميت_ي_بروفيديرس_جيميني_بروفيدير_سيستيم_برومبت` | `diff2commit.ai_providers.gemini_provider.SYSTEM_PROMPT` | ثابت |
| `ديف_2_كوميت_ي_بروفيديرس_وبيني_بروفيدير_سيستيم_برومبت` | `diff2commit.ai_providers.openai_provider.SYSTEM_PROMPT` | ثابت |

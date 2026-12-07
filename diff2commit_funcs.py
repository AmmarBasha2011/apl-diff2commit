"""مولّد تلقائياً — مكتبة diff2commit لـ APL.

مكتبة diff2commit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية diff2commit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DIFF2COMMIT_FUNCS = {
    "ديف_2_كوميت_إعداد_حمّل_إعداد": "diff2commit.config.load_config",
    "ديف_2_كوميت_إعداد_ديف_2_كوميت_إعداد": "diff2commit.config.Diff2CommitConfig",
    "ديف_2_كوميت_إعداد_ديف_2_كوميت_إعداد_جلب_إعداد_مسار": "diff2commit.config.Diff2CommitConfig.get_config_path",
    "ديف_2_كوميت_إعداد_ديف_2_كوميت_إعداد_جلب_وساج_دب_مسار": "diff2commit.config.Diff2CommitConfig.get_usage_db_path",
    "ديف_2_كوميت_إعداد_ديف_2_كوميت_إعداد_فاليدات_ابي_مفتاح": "diff2commit.config.Diff2CommitConfig.validate_api_key",
    "ديف_2_كوميت_برومبتس_بويلد_كوستوم_برومبت": "diff2commit.prompts.build_custom_prompt",
    "ديف_2_كوميت_برومبتس_بويلد_كوميت_برومبت": "diff2commit.prompts.build_commit_prompt",
    "ديف_2_كوميت_جيت_وبيراتيونس_جيت_وبيراتيونس": "diff2commit.git_operations.GitOperations",
    "ديف_2_كوميت_جيت_وبيراتيونس_جيت_وبيراتيونس_جلب_ريبو_معلومات": "diff2commit.git_operations.GitOperations.get_repo_info",
    "ديف_2_كوميت_جيت_وبيراتيونس_جيت_وبيراتيونس_جلب_ستاجيد_ديف": "diff2commit.git_operations.GitOperations.get_staged_diff",
    "ديف_2_كوميت_جيت_وبيراتيونس_جيت_وبيراتيونس_كوميت_تشانجيس": "diff2commit.git_operations.GitOperations.commit_changes",
    "ديف_2_كوميت_جيت_وبيراتيونس_جيت_وبيراتيونس_يملك_ستاجيد_تشانجيس": "diff2commit.git_operations.GitOperations.has_staged_changes",
    "ديف_2_كوميت_جيت_وبيراتيونس_ديف_سوماري": "diff2commit.git_operations.DiffSummary",
    "ديف_2_كوميت_فاليداتورس_كوميت_ميساج_فاليداتور": "diff2commit.validators.CommitMessageValidator",
    "ديف_2_كوميت_فاليداتورس_كوميت_ميساج_فاليداتور_سوجيست_نوع": "diff2commit.validators.CommitMessageValidator.suggest_type",
    "ديف_2_كوميت_فاليداتورس_كوميت_ميساج_فاليداتور_فاليدات_بودي_سطر_طول": "diff2commit.validators.CommitMessageValidator.validate_body_line_length",
    "ديف_2_كوميت_فاليداتورس_كوميت_ميساج_فاليداتور_فاليدات_سوبجيكت_طول": "diff2commit.validators.CommitMessageValidator.validate_subject_length",
    "ديف_2_كوميت_فاليداتورس_كوميت_ميساج_فاليداتور_فاليدات_كونفينتيونال": "diff2commit.validators.CommitMessageValidator.validate_conventional",
    "ديف_2_كوميت_فاليداتورس_كوميت_ميساج_فاليداتور_يكستراكت_بريكينج_تشانجيس": "diff2commit.validators.CommitMessageValidator.extract_breaking_changes",
    "ديف_2_كوميت_كلي_إعداد": "diff2commit.cli.config",
    "ديف_2_كوميت_كلي_جلب_بروفيدير": "diff2commit.cli.get_provider",
    "ديف_2_كوميت_كلي_جينيرات": "diff2commit.cli.generate",
    "ديف_2_كوميت_كلي_فيرسيون": "diff2commit.cli.version",
    "ديف_2_كوميت_كلي_مين": "diff2commit.cli.main",
    "ديف_2_كوميت_كلي_وساج": "diff2commit.cli.usage",
    "ديف_2_كوميت_وساج_تراكير_وساج_تراكير": "diff2commit.usage_tracker.UsageTracker",
    "ديف_2_كوميت_وساج_تراكير_وساج_تراكير_تشيك_مونثلي_حد": "diff2commit.usage_tracker.UsageTracker.check_monthly_limit",
    "ديف_2_كوميت_وساج_تراكير_وساج_تراكير_جلب_إجمالي_وساج": "diff2commit.usage_tracker.UsageTracker.get_total_usage",
    "ديف_2_كوميت_وساج_تراكير_وساج_تراكير_جلب_ريسينت_وساج": "diff2commit.usage_tracker.UsageTracker.get_recent_usage",
    "ديف_2_كوميت_وساج_تراكير_وساج_تراكير_جلب_مونثلي_وساج": "diff2commit.usage_tracker.UsageTracker.get_monthly_usage",
    "ديف_2_كوميت_وساج_تراكير_وساج_تراكير_جلب_وساج_حسب_بروفيدير": "diff2commit.usage_tracker.UsageTracker.get_usage_by_provider",
    "ديف_2_كوميت_وساج_تراكير_وساج_تراكير_ريكورد_وساج": "diff2commit.usage_tracker.UsageTracker.record_usage",
    "ديف_2_كوميت_وساج_تراكير_وساج_ريكورد": "diff2commit.usage_tracker.UsageRecord",
    "ديف_2_كوميت_وي_كونسول_إنشاء_بروجريس": "diff2commit.ui.console.create_progress",
    "ديف_2_كوميت_وي_كونسول_برينت_خطأ": "diff2commit.ui.console.print_error",
    "ديف_2_كوميت_وي_كونسول_برينت_سوكسيس": "diff2commit.ui.console.print_success",
    "ديف_2_كوميت_وي_كونسول_برينت_معلومات": "diff2commit.ui.console.print_info",
    "ديف_2_كوميت_وي_كونسول_برينت_وارنينج": "diff2commit.ui.console.print_warning",
    "ديف_2_كوميت_وي_كونسول_ديسبلي_ديف_سوماري": "diff2commit.ui.console.display_diff_summary",
    "ديف_2_كوميت_وي_كونسول_ديسبلي_كوميت_ميساج": "diff2commit.ui.console.display_commit_message",
    "ديف_2_كوميت_وي_كونسول_ديسبلي_وساج_إحصاءات": "diff2commit.ui.console.display_usage_stats",
    "ديف_2_كوميت_وي_ينتيراكتيف_ينتيراكتيف_يديتور": "diff2commit.ui.interactive.InteractiveEditor",
    "ديف_2_كوميت_وي_ينتيراكتيف_ينتيراكتيف_يديتور_ريفيو_اند_يديت": "diff2commit.ui.interactive.InteractiveEditor.review_and_edit",
    "ديف_2_كوميت_وي_ينتيراكتيف_ينتيراكتيف_يديتور_سيمبل_كونفيرم": "diff2commit.ui.interactive.InteractiveEditor.simple_confirm",
    "ديف_2_كوميت_ي_بروفيديرس_أساس_AI_بروفيدير": "diff2commit.ai_providers.base.AIProvider",
    "ديف_2_كوميت_ي_بروفيديرس_أساس_AI_بروفيدير_جلب_موديل_معلومات": "diff2commit.ai_providers.base.AIProvider.get_model_info",
    "ديف_2_كوميت_ي_بروفيديرس_أساس_AI_بروفيدير_جينيرات_كوميت_ميساج": "diff2commit.ai_providers.base.AIProvider.generate_commit_message",
    "ديف_2_كوميت_ي_بروفيديرس_أساس_AI_بروفيدير_فاليدات_كريدينتيالس": "diff2commit.ai_providers.base.AIProvider.validate_credentials",
    "ديف_2_كوميت_ي_بروفيديرس_أساس_كوميت_ميساج": "diff2commit.ai_providers.base.CommitMessage",
    "ديف_2_كوميت_ي_بروفيديرس_أساس_كوميت_ميساج_فاليدات_كونفينتيونال": "diff2commit.ai_providers.base.CommitMessage.validate_conventional",
    "ديف_2_كوميت_ي_بروفيديرس_أساس_كوميت_ميساج_فورمات": "diff2commit.ai_providers.base.CommitMessage.format",
    "ديف_2_كوميت_ي_بروفيديرس_انثروبيك_بروفيدير_انثروبيك_بروفيدير": "diff2commit.ai_providers.anthropic_provider.AnthropicProvider",
    "ديف_2_كوميت_ي_بروفيديرس_انثروبيك_بروفيدير_انثروبيك_بروفيدير_جلب_موديل_معلومات": "diff2commit.ai_providers.anthropic_provider.AnthropicProvider.get_model_info",
    "ديف_2_كوميت_ي_بروفيديرس_انثروبيك_بروفيدير_انثروبيك_بروفيدير_جينيرات_كوميت_ميساج": "diff2commit.ai_providers.anthropic_provider.AnthropicProvider.generate_commit_message",
    "ديف_2_كوميت_ي_بروفيديرس_انثروبيك_بروفيدير_انثروبيك_بروفيدير_فاليدات_كريدينتيالس": "diff2commit.ai_providers.anthropic_provider.AnthropicProvider.validate_credentials",
    "ديف_2_كوميت_ي_بروفيديرس_جيميني_بروفيدير_جيميني_بروفيدير": "diff2commit.ai_providers.gemini_provider.GeminiProvider",
    "ديف_2_كوميت_ي_بروفيديرس_جيميني_بروفيدير_جيميني_بروفيدير_جلب_موديل_معلومات": "diff2commit.ai_providers.gemini_provider.GeminiProvider.get_model_info",
    "ديف_2_كوميت_ي_بروفيديرس_جيميني_بروفيدير_جيميني_بروفيدير_جينيرات_كوميت_ميساج": "diff2commit.ai_providers.gemini_provider.GeminiProvider.generate_commit_message",
    "ديف_2_كوميت_ي_بروفيديرس_جيميني_بروفيدير_جيميني_بروفيدير_فاليدات_كريدينتيالس": "diff2commit.ai_providers.gemini_provider.GeminiProvider.validate_credentials",
    "ديف_2_كوميت_ي_بروفيديرس_وبيني_بروفيدير_افتح_AI_بروفيدير": "diff2commit.ai_providers.openai_provider.OpenAIProvider",
    "ديف_2_كوميت_ي_بروفيديرس_وبيني_بروفيدير_افتح_AI_بروفيدير_جلب_موديل_معلومات": "diff2commit.ai_providers.openai_provider.OpenAIProvider.get_model_info",
    "ديف_2_كوميت_ي_بروفيديرس_وبيني_بروفيدير_افتح_AI_بروفيدير_جينيرات_كوميت_ميساج": "diff2commit.ai_providers.openai_provider.OpenAIProvider.generate_commit_message",
    "ديف_2_كوميت_ي_بروفيديرس_وبيني_بروفيدير_افتح_AI_بروفيدير_فاليدات_كريدينتيالس": "diff2commit.ai_providers.openai_provider.OpenAIProvider.validate_credentials",
    "ديف_2_كوميت_يكسيبتيونس_AI_بروفيدير_خطأ": "diff2commit.exceptions.AIProviderError",
    "ديف_2_كوميت_يكسيبتيونس_AI_كوميت_خطأ": "diff2commit.exceptions.AICommitError",
    "ديف_2_كوميت_يكسيبتيونس_جيت_ريبوسيتوري_خطأ": "diff2commit.exceptions.GitRepositoryError",
    "ديف_2_كوميت_يكسيبتيونس_كوست_حد_يكسيديد_خطأ": "diff2commit.exceptions.CostLimitExceededError",
    "ديف_2_كوميت_يكسيبتيونس_كونفيجوراتيون_خطأ": "diff2commit.exceptions.ConfigurationError",
    "ديف_2_كوميت_يكسيبتيونس_نو_ستاجيد_تشانجيس_خطأ": "diff2commit.exceptions.NoStagedChangesError",
    "ديف_2_كوميت_يكسيبتيونس_ينفاليد_كوميت_ميساج_خطأ": "diff2commit.exceptions.InvalidCommitMessageError",
}

DIFF2COMMIT_CONSTS = {
    "ديف_2_كوميت_برومبتس_سيستيم_برومبت": "diff2commit.prompts.SYSTEM_PROMPT",
    "ديف_2_كوميت_ي_بروفيديرس_انثروبيك_بروفيدير_سيستيم_برومبت": "diff2commit.ai_providers.anthropic_provider.SYSTEM_PROMPT",
    "ديف_2_كوميت_ي_بروفيديرس_جيميني_بروفيدير_سيستيم_برومبت": "diff2commit.ai_providers.gemini_provider.SYSTEM_PROMPT",
    "ديف_2_كوميت_ي_بروفيديرس_وبيني_بروفيدير_سيستيم_برومبت": "diff2commit.ai_providers.openai_provider.SYSTEM_PROMPT",
}

IMPORT_MODULES = ['diff2commit', 'diff2commit.ai_providers.anthropic_provider', 'diff2commit.ai_providers.base', 'diff2commit.ai_providers.gemini_provider', 'diff2commit.ai_providers.openai_provider', 'diff2commit.cli', 'diff2commit.config', 'diff2commit.exceptions', 'diff2commit.git_operations', 'diff2commit.prompts', 'diff2commit.ui.console', 'diff2commit.ui.interactive', 'diff2commit.usage_tracker', 'diff2commit.validators']
IMPORT_CHECK = r"(?<![\w.])(?:diff2commit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DIFF2COMMIT_HELP = [
    "# diff2commit - مكتبة diff2commit للغة APL",
]

_DIFF2COMMIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _diff2commit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DIFF2COMMIT_CONSTS:
        return DIFF2COMMIT_CONSTS[word]
    if word in DIFF2COMMIT_FUNCS:
        return DIFF2COMMIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DIFF2COMMIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DIFF2COMMIT_TOKEN.sub(_diff2commit_replace, text)

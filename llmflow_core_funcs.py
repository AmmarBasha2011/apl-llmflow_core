"""مولّد تلقائياً — مكتبة llmflow_core لـ APL.

مكتبة llmflow للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية llmflow، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LLMFLOW_CORE_FUNCS = {
    "لمفلو_ارتيفاكتس_ارتيفاكتس_وريتير": "llmflow.artifacts.ArtifactsWriter",
    "لمفلو_ارتيفاكتس_ارتيفاكتس_وريتير_اكتب_اوتبوتس": "llmflow.artifacts.ArtifactsWriter.write_outputs",
    "لمفلو_ارتيفاكتس_ارتيفاكتس_وريتير_اكتب_خطأ": "llmflow.artifacts.ArtifactsWriter.write_error",
    "لمفلو_ارتيفاكتس_ارتيفاكتس_وريتير_اكتب_رينديريد_برومبت": "llmflow.artifacts.ArtifactsWriter.write_rendered_prompt",
    "لمفلو_ارتيفاكتس_ارتيفاكتس_وريتير_اكتب_ستيب_اوتبوت": "llmflow.artifacts.ArtifactsWriter.write_step_output",
    "لمفلو_ارتيفاكتس_ارتيفاكتس_وريتير_اكتب_لم_استدعاء": "llmflow.artifacts.ArtifactsWriter.write_llm_call",
    "لمفلو_ارتيفاكتس_ارتيفاكتس_وريتير_اكتب_ينبوتس": "llmflow.artifacts.ArtifactsWriter.write_inputs",
    "لمفلو_ارتيفاكتس_ارتيفاكتس_وريتير_فيناليز": "llmflow.artifacts.ArtifactsWriter.finalize",
    "لمفلو_ارتيفاكتس_شغّل_ميتاداتا": "llmflow.artifacts.RunMetadata",
    "لمفلو_ارتيفاكتس_شغّل_ميتاداتا_اس_قاموس": "llmflow.artifacts.RunMetadata.as_dict",
    "لمفلو_بروفيديرس_أساس_بروفيدير": "llmflow.providers.base.Provider",
    "لمفلو_بروفيديرس_أساس_بروفيدير_استدعاء": "llmflow.providers.base.Provider.call",
    "لمفلو_بروفيديرس_أساس_بروفيدير_ريسبونس": "llmflow.providers.base.ProviderResponse",
    "لمفلو_بروفيديرس_أساس_بروفيدير_ريكويست": "llmflow.providers.base.ProviderRequest",
    "لمفلو_بروفيديرس_أساس_بروفيدير_ميساج": "llmflow.providers.base.ProviderMessage",
    "لمفلو_بروفيديرس_أساس_بروفيدير_وساج": "llmflow.providers.base.ProviderUsage",
    "لمفلو_بروفيديرس_موك_موك_بروفيدير": "llmflow.providers.mock.MockProvider",
    "لمفلو_بروفيديرس_موك_موك_بروفيدير_استدعاء": "llmflow.providers.mock.MockProvider.call",
    "لمفلو_جراف_بويلد_جراف": "llmflow.graph.build_graph",
    "لمفلو_جراف_توبو_رتّب": "llmflow.graph.topo_sort",
    "لمفلو_جراف_جراف": "llmflow.graph.Graph",
    "لمفلو_رونير_رونير": "llmflow.runner.Runner",
    "لمفلو_رونير_رونير_شغّل": "llmflow.runner.Runner.run",
    "لمفلو_رونير_شغّل_إعداد": "llmflow.runner.RunConfig",
    "لمفلو_رونير_شغّل_نتيجة": "llmflow.runner.RunResult",
    "لمفلو_ريجيستري_تول_ريجيستري": "llmflow.registry.ToolRegistry",
    "لمفلو_ريجيستري_تول_ريجيستري_استدعاء": "llmflow.registry.ToolRegistry.call",
    "لمفلو_ريجيستري_تول_ريجيستري_جلب": "llmflow.registry.ToolRegistry.get",
    "لمفلو_ريجيستري_تول_ريجيستري_ريجيستير": "llmflow.registry.ToolRegistry.register",
    "لمفلو_ريجيستري_ستيب_ريجيستري": "llmflow.registry.StepRegistry",
    "لمفلو_ريجيستري_ستيب_ريجيستري_إنشاء": "llmflow.registry.StepRegistry.create",
    "لمفلو_ريجيستري_ستيب_ريجيستري_جلب": "llmflow.registry.StepRegistry.get",
    "لمفلو_ريجيستري_ستيب_ريجيستري_ريجيستير": "llmflow.registry.StepRegistry.register",
    "لمفلو_ريجيستري_فاليداتور_ريجيستري": "llmflow.registry.ValidatorRegistry",
    "لمفلو_ريجيستري_فاليداتور_ريجيستري_جلب": "llmflow.registry.ValidatorRegistry.get",
    "لمفلو_ريجيستري_فاليداتور_ريجيستري_ريجيستير": "llmflow.registry.ValidatorRegistry.register",
    "لمفلو_ريجيستري_فاليداتور_ريجيستري_فاليدات": "llmflow.registry.ValidatorRegistry.validate",
    "لمفلو_ستيبس_أساس_ستيب": "llmflow.steps.base.Step",
    "لمفلو_ستيبس_أساس_ستيب_يكسيكوت": "llmflow.steps.base.Step.execute",
    "لمفلو_ستيبس_تول_تول_ستيب": "llmflow.steps.tool.ToolStep",
    "لمفلو_ستيبس_تول_تول_ستيب_يكسيكوت": "llmflow.steps.tool.ToolStep.execute",
    "لمفلو_ستيبس_فاليدات_فاليدات_ستيب": "llmflow.steps.validate.ValidateStep",
    "لمفلو_ستيبس_فاليدات_فاليدات_ستيب_يكسيكوت": "llmflow.steps.validate.ValidateStep.execute",
    "لمفلو_ستيبس_لم_LLM_ستيب": "llmflow.steps.llm.LLMStep",
    "لمفلو_ستيبس_لم_LLM_ستيب_يكسيكوت": "llmflow.steps.llm.LLMStep.execute",
    "لمفلو_كلي_جراف": "llmflow.cli.graph",
    "لمفلو_كلي_ريبلي_كمد": "llmflow.cli.replay_cmd",
    "لمفلو_كلي_شغّل": "llmflow.cli.run",
    "لمفلو_هاشينج_شا_256_بايتات": "llmflow.hashing.sha256_bytes",
    "لمفلو_هاشينج_شا_256_نص": "llmflow.hashing.sha256_text",
    "لمفلو_وركفلو_ستيب_LLM_إعداد": "llmflow.workflow.StepLLMConfig",
    "لمفلو_وركفلو_ستيب_تول_إعداد": "llmflow.workflow.StepToolConfig",
    "لمفلو_وركفلو_ستيب_ديف": "llmflow.workflow.StepDef",
    "لمفلو_وركفلو_ستيب_فاليدات_إعداد": "llmflow.workflow.StepValidateConfig",
    "لمفلو_وركفلو_وركفلو": "llmflow.workflow.Workflow",
    "لمفلو_وركفلو_وركفلو_جراف": "llmflow.workflow.Workflow.graph",
    "لمفلو_وركفلو_وركفلو_حمّل": "llmflow.workflow.Workflow.load",
    "لمفلو_وركفلو_وركفلو_سبيك": "llmflow.workflow.WorkflowSpec",
    "لمفلو_وركفلو_وركفلو_ميتا": "llmflow.workflow.WorkflowMeta",
    "لمفلو_وركفلو_ينبوت_ديف": "llmflow.workflow.InputDef",
    "لمفلو_يرورس_LLM_إعداد_خطأ": "llmflow.errors.LLMConfigError",
    "لمفلو_يرورس_LLM_اوتبوت_ستشيما_خطأ": "llmflow.errors.LLMOutputSchemaError",
    "لمفلو_يرورس_LLM_اوتبوت_فاليداتيون_خطأ": "llmflow.errors.LLMOutputValidationError",
    "لمفلو_يرورس_LLM_ريندير_خطأ": "llmflow.errors.LLMRenderError",
    "لمفلو_يرورس_ارتيفاكتس_اكتب_خطأ": "llmflow.errors.ArtifactsWriteError",
    "لمفلو_يرورس_ارتيفاكتس_خطأ": "llmflow.errors.ArtifactsError",
    "لمفلو_يرورس_بروفيدير_خطأ": "llmflow.errors.ProviderError",
    "لمفلو_يرورس_تول_خطأ": "llmflow.errors.ToolError",
    "لمفلو_يرورس_تول_ريجيستراتيون_خطأ": "llmflow.errors.ToolRegistrationError",
    "لمفلو_يرورس_تول_نوت_فاوند_خطأ": "llmflow.errors.ToolNotFoundError",
    "لمفلو_يرورس_تول_يكسيكوتيون_خطأ": "llmflow.errors.ToolExecutionError",
    "لمفلو_يرورس_جراف_خطأ": "llmflow.errors.GraphError",
    "لمفلو_يرورس_جراف_دورة_خطأ": "llmflow.errors.GraphCycleError",
    "لمفلو_يرورس_جراف_ديبيندينسي_خطأ": "llmflow.errors.GraphDependencyError",
    "لمفلو_يرورس_ريبلي_خطأ": "llmflow.errors.ReplayError",
    "لمفلو_يرورس_ريجيستري_خطأ": "llmflow.errors.RegistryError",
    "لمفلو_يرورس_ستيب_ريجيستراتيون_خطأ": "llmflow.errors.StepRegistrationError",
    "لمفلو_يرورس_ستيب_نوت_فاوند_خطأ": "llmflow.errors.StepNotFoundError",
    "لمفلو_يرورس_ستيب_يكسيكوتيون_خطأ": "llmflow.errors.StepExecutionError",
    "لمفلو_يرورس_فاليداتور_خطأ": "llmflow.errors.ValidatorError",
    "لمفلو_يرورس_فاليداتور_ريجيستراتيون_خطأ": "llmflow.errors.ValidatorRegistrationError",
    "لمفلو_يرورس_فاليداتور_نوت_فاوند_خطأ": "llmflow.errors.ValidatorNotFoundError",
    "لمفلو_يرورس_فاليداتيون_رول_خطأ": "llmflow.errors.ValidationRuleError",
    "لمفلو_يرورس_وركفلو_حمّل_خطأ": "llmflow.errors.WorkflowLoadError",
    "لمفلو_يرورس_وركفلو_خطأ": "llmflow.errors.WorkflowError",
    "لمفلو_يرورس_وركفلو_فاليداتيون_خطأ": "llmflow.errors.WorkflowValidationError",
}

LLMFLOW_CORE_CONSTS = {
    "لمفلو_ارتيفاكتس_ارتيفاكتس_فيرسيون": "llmflow.artifacts.ARTIFACTS_VERSION",
    "لمفلو_ارتيفاكتس_فيرسيون": "llmflow.ARTIFACTS_VERSION",
    "لمفلو_جراف_TYPE_تشيكينج": "llmflow.graph.TYPE_CHECKING",
}

IMPORT_MODULES = ['llmflow', 'llmflow.artifacts', 'llmflow.cli', 'llmflow.errors', 'llmflow.graph', 'llmflow.hashing', 'llmflow.providers.base', 'llmflow.providers.mock', 'llmflow.registry', 'llmflow.replay', 'llmflow.runner', 'llmflow.steps.base', 'llmflow.steps.llm', 'llmflow.steps.tool', 'llmflow.steps.validate', 'llmflow.workflow']
IMPORT_CHECK = r"(?<![\w.])(?:llmflow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LLMFLOW_CORE_HELP = [
    "# llmflow_core - مكتبة llmflow للغة APL",
]

_LLMFLOW_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _llmflow_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LLMFLOW_CORE_CONSTS:
        return LLMFLOW_CORE_CONSTS[word]
    if word in LLMFLOW_CORE_FUNCS:
        return LLMFLOW_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LLMFLOW_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LLMFLOW_CORE_TOKEN.sub(_llmflow_core_replace, text)

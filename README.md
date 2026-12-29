Last updated: 2026-12-08

# مكتبة llmflow_core للغة APL

مكتبة llmflow للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `llmflow`.

## التثبيت

```
عمار مكتبة تحميل llmflow_core
```

أو من داخل مشروعك:

```apl
استورد llmflow
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `llmflow`، فلازم تكون متسطبة:

```
pip install llmflow-core
```

## الكلمات اللي بتضيفها

**89 عنصراً عربياً** (الدوال: 86، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لمفلو_ارتيفاكتس_ارتيفاكتس_وريتير` | `llmflow.artifacts.ArtifactsWriter` | دالة |
| `لمفلو_ارتيفاكتس_ارتيفاكتس_وريتير_اكتب_اوتبوتس` | `llmflow.artifacts.ArtifactsWriter.write_outputs` | دالة |
| `لمفلو_ارتيفاكتس_ارتيفاكتس_وريتير_اكتب_خطأ` | `llmflow.artifacts.ArtifactsWriter.write_error` | دالة |
| `لمفلو_ارتيفاكتس_ارتيفاكتس_وريتير_اكتب_رينديريد_برومبت` | `llmflow.artifacts.ArtifactsWriter.write_rendered_prompt` | دالة |
| `لمفلو_ارتيفاكتس_ارتيفاكتس_وريتير_اكتب_ستيب_اوتبوت` | `llmflow.artifacts.ArtifactsWriter.write_step_output` | دالة |
| `لمفلو_ارتيفاكتس_ارتيفاكتس_وريتير_اكتب_لم_استدعاء` | `llmflow.artifacts.ArtifactsWriter.write_llm_call` | دالة |
| `لمفلو_ارتيفاكتس_ارتيفاكتس_وريتير_اكتب_ينبوتس` | `llmflow.artifacts.ArtifactsWriter.write_inputs` | دالة |
| `لمفلو_ارتيفاكتس_ارتيفاكتس_وريتير_فيناليز` | `llmflow.artifacts.ArtifactsWriter.finalize` | دالة |
| `لمفلو_ارتيفاكتس_شغّل_ميتاداتا` | `llmflow.artifacts.RunMetadata` | دالة |
| `لمفلو_ارتيفاكتس_شغّل_ميتاداتا_اس_قاموس` | `llmflow.artifacts.RunMetadata.as_dict` | دالة |
| `لمفلو_بروفيديرس_أساس_بروفيدير` | `llmflow.providers.base.Provider` | دالة |
| `لمفلو_بروفيديرس_أساس_بروفيدير_استدعاء` | `llmflow.providers.base.Provider.call` | دالة |
| `لمفلو_بروفيديرس_أساس_بروفيدير_ريسبونس` | `llmflow.providers.base.ProviderResponse` | دالة |
| `لمفلو_بروفيديرس_أساس_بروفيدير_ريكويست` | `llmflow.providers.base.ProviderRequest` | دالة |
| `لمفلو_بروفيديرس_أساس_بروفيدير_ميساج` | `llmflow.providers.base.ProviderMessage` | دالة |
| `لمفلو_بروفيديرس_أساس_بروفيدير_وساج` | `llmflow.providers.base.ProviderUsage` | دالة |
| `لمفلو_بروفيديرس_موك_موك_بروفيدير` | `llmflow.providers.mock.MockProvider` | دالة |
| `لمفلو_بروفيديرس_موك_موك_بروفيدير_استدعاء` | `llmflow.providers.mock.MockProvider.call` | دالة |
| `لمفلو_جراف_بويلد_جراف` | `llmflow.graph.build_graph` | دالة |
| `لمفلو_جراف_توبو_رتّب` | `llmflow.graph.topo_sort` | دالة |
| `لمفلو_جراف_جراف` | `llmflow.graph.Graph` | دالة |
| `لمفلو_رونير_رونير` | `llmflow.runner.Runner` | دالة |
| `لمفلو_رونير_رونير_شغّل` | `llmflow.runner.Runner.run` | دالة |
| `لمفلو_رونير_شغّل_إعداد` | `llmflow.runner.RunConfig` | دالة |
| `لمفلو_رونير_شغّل_نتيجة` | `llmflow.runner.RunResult` | دالة |
| `لمفلو_ريجيستري_تول_ريجيستري` | `llmflow.registry.ToolRegistry` | دالة |
| `لمفلو_ريجيستري_تول_ريجيستري_استدعاء` | `llmflow.registry.ToolRegistry.call` | دالة |
| `لمفلو_ريجيستري_تول_ريجيستري_جلب` | `llmflow.registry.ToolRegistry.get` | دالة |
| `لمفلو_ريجيستري_تول_ريجيستري_ريجيستير` | `llmflow.registry.ToolRegistry.register` | دالة |
| `لمفلو_ريجيستري_ستيب_ريجيستري` | `llmflow.registry.StepRegistry` | دالة |
| `لمفلو_ريجيستري_ستيب_ريجيستري_إنشاء` | `llmflow.registry.StepRegistry.create` | دالة |
| `لمفلو_ريجيستري_ستيب_ريجيستري_جلب` | `llmflow.registry.StepRegistry.get` | دالة |
| `لمفلو_ريجيستري_ستيب_ريجيستري_ريجيستير` | `llmflow.registry.StepRegistry.register` | دالة |
| `لمفلو_ريجيستري_فاليداتور_ريجيستري` | `llmflow.registry.ValidatorRegistry` | دالة |
| `لمفلو_ريجيستري_فاليداتور_ريجيستري_جلب` | `llmflow.registry.ValidatorRegistry.get` | دالة |
| `لمفلو_ريجيستري_فاليداتور_ريجيستري_ريجيستير` | `llmflow.registry.ValidatorRegistry.register` | دالة |
| `لمفلو_ريجيستري_فاليداتور_ريجيستري_فاليدات` | `llmflow.registry.ValidatorRegistry.validate` | دالة |
| `لمفلو_ستيبس_أساس_ستيب` | `llmflow.steps.base.Step` | دالة |
| `لمفلو_ستيبس_أساس_ستيب_يكسيكوت` | `llmflow.steps.base.Step.execute` | دالة |
| `لمفلو_ستيبس_تول_تول_ستيب` | `llmflow.steps.tool.ToolStep` | دالة |
| `لمفلو_ستيبس_تول_تول_ستيب_يكسيكوت` | `llmflow.steps.tool.ToolStep.execute` | دالة |
| `لمفلو_ستيبس_فاليدات_فاليدات_ستيب` | `llmflow.steps.validate.ValidateStep` | دالة |
| `لمفلو_ستيبس_فاليدات_فاليدات_ستيب_يكسيكوت` | `llmflow.steps.validate.ValidateStep.execute` | دالة |
| `لمفلو_ستيبس_لم_LLM_ستيب` | `llmflow.steps.llm.LLMStep` | دالة |
| `لمفلو_ستيبس_لم_LLM_ستيب_يكسيكوت` | `llmflow.steps.llm.LLMStep.execute` | دالة |
| `لمفلو_كلي_جراف` | `llmflow.cli.graph` | دالة |
| `لمفلو_كلي_ريبلي_كمد` | `llmflow.cli.replay_cmd` | دالة |
| `لمفلو_كلي_شغّل` | `llmflow.cli.run` | دالة |
| `لمفلو_هاشينج_شا_256_بايتات` | `llmflow.hashing.sha256_bytes` | دالة |
| `لمفلو_هاشينج_شا_256_نص` | `llmflow.hashing.sha256_text` | دالة |
| `لمفلو_وركفلو_ستيب_LLM_إعداد` | `llmflow.workflow.StepLLMConfig` | دالة |
| `لمفلو_وركفلو_ستيب_تول_إعداد` | `llmflow.workflow.StepToolConfig` | دالة |
| `لمفلو_وركفلو_ستيب_ديف` | `llmflow.workflow.StepDef` | دالة |
| `لمفلو_وركفلو_ستيب_فاليدات_إعداد` | `llmflow.workflow.StepValidateConfig` | دالة |
| `لمفلو_وركفلو_وركفلو` | `llmflow.workflow.Workflow` | دالة |
| `لمفلو_وركفلو_وركفلو_جراف` | `llmflow.workflow.Workflow.graph` | دالة |
| `لمفلو_وركفلو_وركفلو_حمّل` | `llmflow.workflow.Workflow.load` | دالة |
| `لمفلو_وركفلو_وركفلو_سبيك` | `llmflow.workflow.WorkflowSpec` | دالة |
| `لمفلو_وركفلو_وركفلو_ميتا` | `llmflow.workflow.WorkflowMeta` | دالة |
| `لمفلو_وركفلو_ينبوت_ديف` | `llmflow.workflow.InputDef` | دالة |
| `لمفلو_يرورس_LLM_إعداد_خطأ` | `llmflow.errors.LLMConfigError` | دالة |
| `لمفلو_يرورس_LLM_اوتبوت_ستشيما_خطأ` | `llmflow.errors.LLMOutputSchemaError` | دالة |
| `لمفلو_يرورس_LLM_اوتبوت_فاليداتيون_خطأ` | `llmflow.errors.LLMOutputValidationError` | دالة |
| `لمفلو_يرورس_LLM_ريندير_خطأ` | `llmflow.errors.LLMRenderError` | دالة |
| `لمفلو_يرورس_ارتيفاكتس_اكتب_خطأ` | `llmflow.errors.ArtifactsWriteError` | دالة |
| `لمفلو_يرورس_ارتيفاكتس_خطأ` | `llmflow.errors.ArtifactsError` | دالة |
| `لمفلو_يرورس_بروفيدير_خطأ` | `llmflow.errors.ProviderError` | دالة |
| `لمفلو_يرورس_تول_خطأ` | `llmflow.errors.ToolError` | دالة |
| `لمفلو_يرورس_تول_ريجيستراتيون_خطأ` | `llmflow.errors.ToolRegistrationError` | دالة |
| `لمفلو_يرورس_تول_نوت_فاوند_خطأ` | `llmflow.errors.ToolNotFoundError` | دالة |
| `لمفلو_يرورس_تول_يكسيكوتيون_خطأ` | `llmflow.errors.ToolExecutionError` | دالة |
| `لمفلو_يرورس_جراف_خطأ` | `llmflow.errors.GraphError` | دالة |
| `لمفلو_يرورس_جراف_دورة_خطأ` | `llmflow.errors.GraphCycleError` | دالة |
| `لمفلو_يرورس_جراف_ديبيندينسي_خطأ` | `llmflow.errors.GraphDependencyError` | دالة |
| `لمفلو_يرورس_ريبلي_خطأ` | `llmflow.errors.ReplayError` | دالة |
| `لمفلو_يرورس_ريجيستري_خطأ` | `llmflow.errors.RegistryError` | دالة |
| `لمفلو_يرورس_ستيب_ريجيستراتيون_خطأ` | `llmflow.errors.StepRegistrationError` | دالة |
| `لمفلو_يرورس_ستيب_نوت_فاوند_خطأ` | `llmflow.errors.StepNotFoundError` | دالة |
| `لمفلو_يرورس_ستيب_يكسيكوتيون_خطأ` | `llmflow.errors.StepExecutionError` | دالة |
| `لمفلو_يرورس_فاليداتور_خطأ` | `llmflow.errors.ValidatorError` | دالة |
| `لمفلو_يرورس_فاليداتور_ريجيستراتيون_خطأ` | `llmflow.errors.ValidatorRegistrationError` | دالة |
| `لمفلو_يرورس_فاليداتور_نوت_فاوند_خطأ` | `llmflow.errors.ValidatorNotFoundError` | دالة |
| `لمفلو_يرورس_فاليداتيون_رول_خطأ` | `llmflow.errors.ValidationRuleError` | دالة |
| `لمفلو_يرورس_وركفلو_حمّل_خطأ` | `llmflow.errors.WorkflowLoadError` | دالة |
| `لمفلو_يرورس_وركفلو_خطأ` | `llmflow.errors.WorkflowError` | دالة |
| `لمفلو_يرورس_وركفلو_فاليداتيون_خطأ` | `llmflow.errors.WorkflowValidationError` | دالة |
| `لمفلو_ارتيفاكتس_ارتيفاكتس_فيرسيون` | `llmflow.artifacts.ARTIFACTS_VERSION` | ثابت |
| `لمفلو_ارتيفاكتس_فيرسيون` | `llmflow.ARTIFACTS_VERSION` | ثابت |
| `لمفلو_جراف_TYPE_تشيكينج` | `llmflow.graph.TYPE_CHECKING` | ثابت |

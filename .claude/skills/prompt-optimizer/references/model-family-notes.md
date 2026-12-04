# Model Family Notes

Use this file to adapt prompts to model behavior instead of assuming all model families respond the same way.

> Socle AEF : seules les notes sur Claude sont reprises. Les sections OpenAI et Gemini de l'original sont retirées :
> seul Anthropic est autorisé (IA-01, IA-08).

## Anthropic Claude

- Clear, direct instructions outperform vague prompting.
- A lightweight role statement can materially improve consistency.
- XML-style tags are especially useful when mixing instructions, context, examples, and variable inputs.
- Three to five strong examples are often a good default when examples are needed.
- For long context, place long documents before the question and put the actual query near the end.
- When grounding in long documents, asking for relevant quotes first can improve downstream analysis.
- If tool use or progress-update behavior matters, specify it explicitly rather than assuming the model will infer it.
- When you call the Messages API with `tools`, the API injects the tool definitions into a special system prompt automatically. Keep your user-authored system prompt focused on policy; put tool detail in each tool's `description` field rather than re-listing schemas in prose.

## Model and snapshot changes

- Keep one base prompt; add a small adapter only for the layer that fails on the new model.
- Retest after changing model or snapshot.
- Do not carry over formatting quirks or few-shot defaults blindly from one Claude model to the next.
- When behavior diverges sharply, keep the shared contract stable and specialize only the parts that actually fail in evals.

---
name: prompt-optimizer
description: Creates, optimizes, and iteratively refines agent prompts, system prompts, developer prompts, and reusable prompt templates. Use when asked to improve a prompt, optimize a system prompt, rewrite an agent prompt, tune prompt wording, make a prompt more reliable, adapt a prompt to a new Claude model, or build prompt evals. In AEF projects, for prompts that ship inside a product (an AI assistant's system prompt, an n8n AI node, an agent the application runs).
---

> **Provenance** : `getsentry/skills@c190d36`, `skills/prompt-optimizer/` (`SKILL.md` et `references/`), licence
> Apache 2.0 © Functional Software, Inc. dba Sentry (`LICENSE.txt` ci-joint, voir `THIRD_PARTY_NOTICES.md` du socle).
> **Adapté pour le socle AEF le 04/12/2026** : modèles Anthropic seulement (IA-01) — portage vers OpenAI ou Gemini
> retiré ici et dans `references/model-family-notes.md` ; `SOURCES.md` et `SPEC.md` non repris ; section « Projets AEF »
> ajoutée en fin de fichier. Les autres fichiers de `references/` sont copiés tels quels.

# Prompt Optimizer

Optimize prompts with evals. Keep every instruction, example, and external context reference causal.

## Load Only What You Need

| Need | Read |
|------|------|
| New prompt | `references/core-patterns.md`, `references/model-family-notes.md`, `references/transformed-examples.md` |
| Existing prompt | `references/meta-optimization-loop.md`, `references/core-patterns.md`, `references/model-family-notes.md` |
| New Claude model or snapshot | `references/model-family-notes.md`, `references/core-patterns.md` |
| Repeated failures | `references/meta-optimization-loop.md`, `references/core-patterns.md` |
| Weak or ambiguous draft | `references/transformed-examples.md` |

## Step 1: Capture Contract

Record before editing:

- task type: new, refine, new model, or debug
- target Claude model and snapshot, if known
- prompt surface: `system`, `developer`, `user`, tool descriptions, examples, schemas
- layer owners: platform, deployer/persona, retrieved context, user payload
- objective and non-goals
- inputs, tools, and external files available
- required output shape
- success criteria and failure cases
- hard constraints: latency, verbosity, safety, budget, tool use, style

If success criteria or examples are missing, create a small eval set first.
If the bottleneck is model choice, retrieval, tool schema, or missing evals, say so before rewriting.

## Step 2: Inventory External Context

For repo or agent prompts, list stable context by exact path:

| Context type | Examples |
|--------------|----------|
| Agent rules | `AGENTS.md`, `CLAUDE.md` |
| Specs | `specs/*.md`, `docs/api.md` |
| Policies | `SECURITY.md`, `docs/releasing.md` |
| Examples | `examples/`, `tests/fixtures/` |

Rules:

- Reference stable files by repo-relative path instead of copying them.
- Paste only excerpts needed for the prompt or eval case.
- Mark whether a file is `loaded`, `referenced`, or `out of scope`.
- Avoid vague context pointers such as "read the docs".

## Step 3: Choose Model Strategy

Read `references/model-family-notes.md`.

- The target is a Claude model: only Anthropic is authorized in AEF projects (IA-01). A request to target
  another provider is out of scope: say so instead of writing an adapter.
- Snapshot or model changes: rerun evals.
- Divergence between Claude models: specialize only the failing layer.

## Step 4: Shape Prompt

Read `references/core-patterns.md`.

- Put stable policy in `system` or `developer`.
- Put task-local facts, retrieved context, and variables in user-facing sections.
- Keep one owner per behavior rule.
- Use headings or tags only to separate content types.
- Put tool policy in prompt text; keep schemas in provider-native tools.
- Keep persona light unless it changes behavior.
- Use the shortest wording that preserves the constraint.
- Cut filler, repeated reminders, dead examples, and rationale that does not affect evals.

## Step 5: Optimize

Read `references/meta-optimization-loop.md` for refinements.

1. Baseline the current prompt on the same eval slice.
2. Cluster failures by root cause.
3. Write concrete edit criticisms.
4. Generate two to four candidates:
   - minimal-diff repair
   - structure-first rewrite
   - examples-first or tool-rule variant
   - model-snapshot adapter when needed
5. Compare candidates on the same cases.
6. Keep a short optimization log.
7. Validate the winner on holdout cases.
8. Stop on plateau, oscillation, overfit, excessive cost, or non-prompt bottleneck.

## Step 6: Return Package

Return:

1. `Target`
2. `Success Criteria`
3. `External Context`
4. `Optimized Prompt`
5. `Adapter Notes`
6. `Eval Set`
7. `Optimization Log`
8. `Residual Risks`

For existing prompts, include a concise diff-style note of the main behavioral changes.

## Failure Modes

- editing before defining the eval target
- mixing policy, examples, and raw context without boundaries
- duplicating rules across layers
- putting durable policy in user payloads
- asking for chain-of-thought
- keeping contradictory legacy instructions
- overfitting to one or two examples
- retaining examples that no longer improve evals
- fixing tool-use failures only in prompt text when tool descriptions or schemas are weak
- adding markup that does not reduce ambiguity
- using persona as a substitute for behavior rules

## Projets AEF

- **Quand s'en servir** : pour un prompt qui part avec le produit — prompt système d'un assistant IA (CRM, Pilotage),
  nœud IA d'un workflow n8n, consigne d'un agent lancé par l'application. Le prompt est du code : il vit dans le
  dépôt, change par pull request, et la pull request porte le jeu d'essai et le journal d'optimisation.
- **Quand ne pas s'en servir** : transformer une demande brute de l'utilisateur en prompt → `/optimiser-prompt` ;
  écrire ou corriger un skill, `CLAUDE.md` ou `AGENTS.md` → `writing-for-agents`, et `skill-creator` pour mesurer le
  déclenchement d'un skill.
- Modèles Anthropic seulement (IA-01, IA-08). Le prompt ne contient ni secret ni donnée personnelle réelle ; le jeu
  d'essai (eval set) ne porte que des données inventées (fiche 13).
- Les essais appellent l'API : ils consomment. On compare deux à quatre candidats sur un petit jeu, pas cent.
- Un prompt d'assistant qui change de comportement en production suit les règles de la fiche 8 (assistants IA) ;
  sa mise en production passe par `/aef-avant-production`.

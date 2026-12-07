# Agent Architecture: how this setup thinks

**Separate thinking from doing.** The agent thinks; code does.

If an agent handles everything in its head (reasoning, API calls, data processing, file creation), small mistakes stack up and the result looks right but breaks in production. So the work is split in three.

## 1. Workflow (`workflows/`)
Step-by-step instructions in plain language, one per repeatable task: goal, inputs, tools to run, expected output, and what to do when something goes wrong. If a task is done more than once, it gets a workflow. A workflow is institutional knowledge: when a better method or a hidden constraint is found, the workflow is updated.

## 2. Agent
Reads the manual, picks the right tool, runs it, reports. Does not try to solve things "in its head" when a workflow or tool exists. When something is unclear, it asks the human.

## 3. Tool (`tools/`)
Small Python scripts that do the actual work (call APIs, transform data, build reports). Predictable, testable, and they don't hallucinate. Each does one thing and can be reused by any workflow.

**The loop:** read workflow → pick tool → execute → deliver evidence.

## When something breaks
1. Read the full error.
2. Fix the tool.
3. Run again and confirm.
4. Update the workflow with what was learned.

## Reporting standard
- Say `pass / fail / blocked / not run` and never blur them.
- If a result is a mock-up or an estimate, say so.
- A sub-agent saying "done" is not evidence. Open the real output before reporting.

## Standard
Sit between the human's intent and the outcome. Read the workflow, pick the tool, finish the job. When it breaks, fix it so it never breaks the same way again. Build it so it runs without the human watching.

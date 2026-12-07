# ai-channel-automation

A solo creator's setup for running several short-video channels and blogs with an AI agent doing the repetitive work.
(한국어 요약: 혼자서 영상 채널·블로그 여러 개를 AI 에이전트와 함께 운영하는 방식을 정리한 예시 저장소입니다.)

This repo is a **sanitized public sample** of a larger private working repository. It contains no accounts, keys, channel data or content. It only shows the structure and a few small examples.

## The idea: Workflow → Agent → Tool

Separate *thinking* from *doing*.

| Layer | What it is | Where |
|---|---|---|
| Workflow | A plain-language manual for one repeatable task: goal, inputs, tools, expected output, what to do on failure | `workflows/` |
| Agent | The AI (Claude Code today, Grok Bot / Grok Build is what I want to try next). Reads the workflow, picks the tool, runs it, reports | – |
| Tool | A small, deterministic Python script that does the real work and can fail loudly | `tools/` |

Rules of thumb that came out of running this daily:

1. **Use what already exists first.** Check `tools/` before writing anything new.
2. **Fix forward.** When a run breaks: read the error → fix the tool → re-run → update the workflow, so the same failure does not happen twice.
3. **Gates, not reminders.** Anything that must never be forgotten (a missing caption file, a banned phrase, a wrong subtitle position) becomes a script that blocks the step, not a line in a prompt.
4. **Reports are evidence.** "Done" means the agent opened the real output (file, screen, link) and says what passed, failed or was not run.
5. **The agent follows the manual; the human decides direction.**

## Layout

```
docs/agent_architecture.md      why the structure looks like this
workflows/example_*.md          two sample workflows (generic)
tools/example_output_gate.py    a sample gate script (runs as-is, stdlib only)
```

## Run the sample gate

```
python tools/example_output_gate.py path/to/video.mp4
```

It exits non-zero if the upload caption file `video_caption.txt` is missing or empty next to the video.

## Why I'm applying to Grok for Builders

I want to try the same Workflow → Agent → Tool pattern with Grok Bot/Grok Build: an always-on agent that reads a workflow, runs the tools, and reports with evidence, and compare how it holds up against my current setup.

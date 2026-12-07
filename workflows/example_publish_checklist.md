# Workflow: Pre-publish checklist for a rendered video (sample)

**Goal:** nothing leaves the machine without its upload text and passing checks.

**Inputs:** a rendered video file.

**Tools:** `tools/example_output_gate.py`

**Steps**
1. Put `<video name>_caption.txt` (title + description for the upload) in the same folder as the video.
2. Run `python tools/example_output_gate.py <video>`.
3. If it exits non-zero, fix what it names and run it again. Do not upload on a failed gate.
4. After upload, record the URL and report it.

**Why a script and not a reminder:** a missing caption file was forgotten more than once. A gate cannot forget.

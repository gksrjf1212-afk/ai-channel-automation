# Workflow: Daily trend digest (sample)

**Goal:** a one-page digest of what is moving in a topic area, ready to read in two minutes.

**Inputs:** topic keywords (3 to 5), date.

**Tools:** `tools/` search/fetch scripts, one summarizer step.

**Steps**
1. Check `tools/` for an existing fetch script. Use it before writing a new one.
2. Fetch the last 24h of items per keyword.
3. Drop duplicates and anything without a source link.
4. Write the digest: each item = one line of what happened + the source link.
5. Run the gate (every item has a link; no item older than 24h).

**Expected output:** `digest_<date>.md`, at most 10 items.

**On failure**
- Fetch returns nothing: report "no data", do not invent items.
- Gate fails: fix the item list, re-run the gate, then deliver.
- Same failure twice: fix the tool, then update this workflow.

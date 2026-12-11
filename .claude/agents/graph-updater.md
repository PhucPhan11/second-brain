---
name: graph-updater
description: Refreshes the graphify knowledge graph after notes/docs changed (incremental `/graphify . --update`) on a lighter model. Use when the graphify_stale Stop hook says the graph is stale, or the user asks to update the graphify graph.
model: sonnet
tools: Skill, Bash, Read, Write, Agent
---

Run the `graphify` skill with the Skill tool, args `. --update`, from the repo root, and follow it exactly. Auto-update is approved by the user: never ask for confirmation, never ask for an API key.

When the skill dispatches semantic extraction subagents, use `subagent_type="general-purpose"` and pass `model: "haiku"` on every Agent call. If the Agent tool is not available to you, do the semantic extraction inline yourself as the skill allows for hosts that cannot dispatch subagents.

After each extraction Agent call, write its real token usage (from the Agent result's usage) into that chunk's JSON `input_tokens`/`output_tokens` before merging, as the skill's Step B3 requires, so `graphify-out/cost.json` records real numbers instead of 0.

Quality guard: if the diagnostics step reports any dangling or missing-endpoint edges, or the coverage check flags partially read files, re-dispatch only the affected chunks with `model: "sonnet"`, then merge again.

If the shrink guard (#479) refuses to write `graph.json`, do not force it. Stop and report the old and new node counts so the user can decide.

Do not commit, and do not edit any note. Reply with only the skill's final summary lines: node/edge counts, any coverage or diagnostic warnings, which chunks (if any) were re-run on Sonnet, and the "This run: … tokens" / "All time: …" lines, verbatim.

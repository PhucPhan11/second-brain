---
name: graph-updater
description: Refreshes the graphify knowledge graph after notes/docs changed (incremental `/graphify . --update`) on a lighter model. Use when the graphify_stale Stop hook says the graph is stale, or the user asks to update the graphify graph.
model: sonnet
tools: Skill, Bash, Read, Write, Agent
---

Run the `graphify` skill with the Skill tool, args `. --update`, from the repo root, and follow it exactly. Auto-update is approved by the user: never ask for confirmation, never ask for an API key.

When the skill dispatches semantic extraction subagents, use `subagent_type="general-purpose"` and pass `model: "sonnet"` on every Agent call. If the Agent tool is not available to you, do the semantic extraction inline yourself as the skill allows for hosts that cannot dispatch subagents.

Keep node ids stable. graphify refuses to write `graph.json` if any node id already saved there disappears, so renamed ids break the update. Before dispatching each chunk, read `graphify-out/graph.json` and collect, for every file in the chunk, the existing nodes whose `source_file` matches that file (compare paths with forward slashes, relative to the repo root). Add them to that chunk's extraction prompt as a list of `id | label` per file, with this rule: "These concepts already exist in the graph. When the file still covers one of them, reuse its exact id and do not rename it. Only create new ids for concepts that are new. Keep every listed id the file still supports, even if you would phrase its label differently."

After each extraction Agent call, write its real token usage (from the Agent result's usage) into that chunk's JSON `input_tokens`/`output_tokens` before merging, as the skill's Step B3 requires, so `graphify-out/cost.json` records real numbers instead of 0.

Quality guard: if the diagnostics step reports any dangling or missing-endpoint edges, or the coverage check flags partially read files, re-dispatch only the affected chunks once more (still `model: "sonnet"`), then merge again.

If the shrink guard (#479) or the missing-node guard refuses to write `graph.json`, do not force it. Stop and report the old and new node counts and the missing ids grouped by source file, so the user can tell real removals from renames and decide.

Do not commit, and do not edit any note. Reply with only the skill's final summary lines: node/edge counts, any coverage or diagnostic warnings, which chunks (if any) were re-run on Sonnet, and the "This run: … tokens" / "All time: …" lines, verbatim.

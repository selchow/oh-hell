# Oh Hell RL

Read [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md) at the start of every session.
After meaningful experiments or project decisions, update the current state and
next steps there. Append measured results, uncertainties and links to raw data
to the experiment log. Keep hypotheses separate from findings.
Summarize completed studies in [EXPERIMENT_LOG.md](EXPERIMENT_LOG.md) and
keep priorities and active studies in [RESEARCH_ROADMAP.md](RESEARCH_ROADMAP.md) current.

Preserve frozen models and prior results. Use distinct paths for new runs.

Use one hourly check-in for the whole experiment queue, including sequential
studies. Stay quiet during normal progress. Notify Nick when a study finishes,
fails or stalls. Remove the monitor when the queue ends.

When a research experiment finishes, verify its training exits, exports and
evaluations, run the relevant tests, and update the research records above.
Commit the relevant code, documentation and completed results and push to
main unless Nick asks to hold off. Verify the remote commit. Keep unrelated
edits, partial results, local logs and interim checkpoints out of the commit.
Preserve concurrent work on main and never force-push.

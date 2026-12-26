# deep-debug

Codex and Claude Code skill for fresh, complete iterative deep debugging across the full applicable problem surface:

1. run a fresh complete from-scratch audit,
2. verify suspected bugs before treating them as real,
3. cover domain correctness, implementation correctness, memory/resource behavior, and performance where relevant,
4. fix confirmed issues,
5. CRC-reverify every fix, which means checking its correctness, robustness, and completeness,
6. repeat until a final independent fresh pass finds no confirmed bugs.

The default is deliberately not narrow. A request for `deep-debug`, `deep debugging`, `fresh audit`, `bug hunt`, `audit`, or verify/fix/reverify means rebuild the repo and problem map from current sources and audit the applicable surface end to end. A narrow audit is allowed only when the user explicitly bounds the work to a specific file, function, module, failing behavior, or command; even then, the audit must be fresh and deep inside that boundary.

The skill is designed for users who want stronger assurance on:

- math and physics correctness when the target contains domain logic,
- code implementation correctness,
- memory allocation and resource efficiency,
- performance and optimization claims backed by measurement rather than guesswork.

It does not permit unverified claims such as "fully optimized" or "physically correct". Those claims require evidence, or the remaining gap must be stated explicitly.

All instructions stand in one page, [SKILL.md](skills/deep-debug/SKILL.md).

## Install

### Codex

Ask Codex to install the skill:

```text
$skill-installer https://github.com/jake-w-liu/deep-debug/tree/main/skills/deep-debug
```

The installer stops when a folder `deep-debug` already exists among your skills, so move an older copy out of the skills folder first.

### Claude Code

```bash
claude plugin marketplace add jake-w-liu/deep-debug
claude plugin install deep-debug@deep-debug
```

### By hand

Copy the folder `skills/deep-debug` into the skills folder of the agent. Codex and OpenCode both read `~/.agents/skills`:

```bash
git clone https://github.com/jake-w-liu/deep-debug.git
mkdir -p ~/.agents/skills
cp -R deep-debug/skills/deep-debug ~/.agents/skills/
```

Do not clone the repository into the skills folder itself, because Codex then gives the skill another name and `$deep-debug` no longer loads it.

Start a new session after an installation or an update.

## Update

- **Codex:** move the old copy out of the skills folder and install again.
- **Claude Code:** run `claude plugin marketplace update deep-debug` and then `claude plugin update deep-debug@deep-debug`.
- **By hand:** run `git pull` in the clone and copy the folder again.

## Use

In Codex, invoke the skill explicitly with the `$` prefix:

```text
Use $deep-debug and set this as a goal to audit this code path from scratch for real bugs across domain correctness, implementation correctness, memory/resource behavior, and performance where applicable; verify each finding, fix confirmed issues, and CRC-reverify until no confirmed bugs remain.
```

In Claude Code, type `/deep-debug:deep-debug` followed by the target. The skill also activates when your request matches its description or names it:

```text
Use deep-debug to audit this code path from scratch for real bugs across domain correctness, implementation correctness, memory/resource behavior, and performance where applicable; verify each finding, fix confirmed issues, and CRC-reverify until no confirmed bugs remain.
```

It is useful for requests like:

- `Use $deep-debug and set this as a goal on this failing workflow.`
- `Deep-debug this PR and fix real bugs only.`
- `Run a fresh complete audit, verify findings, fix, and reverify.`
- `Use $deep-debug for a from-scratch audit of math correctness, implementation correctness, memory behavior, and performance, then fix and CRC-reverify everything you can prove.`

Goal creation still needs to be explicit. Invoking the skill alone (`$deep-debug` in Codex, or asking for `deep-debug` by name in Claude Code) should run the workflow, but a prompt that says `set this as a goal` should create and complete a goal around the full audit, fix, and reverify loop.

## Files

- `skills/deep-debug/SKILL.md`: the instructions, the same for every agent.
- `skills/deep-debug/agents/openai.yaml`: title and default prompt for Codex.
- `.claude-plugin/`: the manifests of the plugin and its marketplace. They name no version, because Claude Code then takes every new commit as an update.
- `tests/`: checks of this layout. Run `python3 -B -m unittest discover tests`.

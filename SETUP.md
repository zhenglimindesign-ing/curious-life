# Using Curious Life

[Back to the collection](README.md)

## Without an installation

Download [start.html](dist/start.html) and open it locally. The guide has no remote scripts, account connection, built-in analytics or storage. It prepares text. It cannot read your conversations or run an AI model. Use the copy button or select the text yourself. Review it before using it with your preferred assistant.

Start with one conversation. A reader’s explicit choice and the host’s actual retrieval boundary both matter. A preference to omit a subject from a letter does not prevent a tool from retrieving it. If the host cannot enforce the boundary you need, use only a short non-sensitive example in an isolated conversation and skip recurring access.

## Plugin or individual skills

The [combined ZIP](dist/curious-life.zip) contains a portable `plugin.json` at the root and 8 skills under `skills/`. If your host accepts that format, use its plugin importer. A single-skill ZIP contains just one named folder with its `SKILL.md`. Inspect the instructions first. Only use an upload option that is present and permitted on your account. An archive of this entire repository is a source download. Choose the file under `dist/` for a plugin or a single skill.

**Codex CLI** · With a recent version that supports `codex plugin`, run these commands from the root of the downloaded or cloned source. Keep the folder available while it is a local source.

```sh
codex plugin marketplace add .
codex plugin list --available --marketplace curious-life-collection --json
codex plugin add curious-life@curious-life-collection
codex plugin list --marketplace curious-life-collection --json
```

These commands were checked with Codex CLI 0.172.0-alpha.2. The first list shows what is available. After installation, look for `"installed": true` and `"enabled": true` in the second list.

Start a fresh conversation and explicitly choose the skill you want. Try this request with Evening Letter.

> I did not read a page today. While it rained, I watched someone mend one at the library for fifteen minutes. I stayed after the rain stopped. Write me a short evening letter.

**ChatGPT** · Where individual skill uploads are available, use the Skills tab in Plugins, then Add and Upload from your computer. Select one individual skill archive. Availability depends on the product and workspace. If unavailable, the plain-text route still works. Live discovery needs web access.

## Recurring delivery is a separate choice

1. Verify a single output with a safe example. In the guide choose a method with *Plan a routine*. Replace all placeholders and change the suggested times. The example run limit is editable.
2. Paste the draft in a private destination with a scheduler that can access the selected source at run time. Review its proposed scope, cadence, end and destination. If a control is unavailable, use a single run. Never assume an installed plugin, a project file or a past chat is visible to a scheduled process.
3. Confirm the task separately. Check the scheduler’s actual saved settings and the first delivered result. For missing context, reduce the scope or pause. To stop, use the task’s pause or delete control. Removing a plugin is separate from stopping a task.
4. Check release notes when updating. Review older tasks separately. Copies of a shared task do not automatically inherit later edits. Never share a personalized task link without checking its complete instructions.

Your assistant or scheduler may use plan allowances or incur costs under your own account. Do not post private material in issues, screenshots, contributions or task templates.

## Format references

[Agent Skills](https://agentskills.io/specification) · [Plugin packaging](https://developers.openai.com/plugins/build/plugins) · [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Scheduled tasks](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt) · [Sharing](https://help.openai.com/en/articles/7925741-sharing-conversations-and-scheduled-tasks-in-chatgpt)

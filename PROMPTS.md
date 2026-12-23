# AI usage

Tool: Claude Code (Claude Opus 5.6) in VS Code.
Part 1 prompts are in the Part 1 document.

## Part 2: UI automation

Main prompts:

1. "build part 2 using playwright with python and pytest, for the automation lets use code gen, start the playwright recorder."
2. "https://www.saucedemo.com/ start with this link on code gen"
3. "done recording, build the framework from it"
4. "check what i recorded"
5. "turn on the recorder again, i want to cover more cases"
6. "done recording, add these cases to the framework"
7. "also, i just gave a space on the zip code and it accepted. i tried this with all three fields, and all three accepted the space"
8. "run the tests, then create the repo and push it"

### Who did what

- I recorded two sessions with Playwright codegen (`ui-automation/recordings/`). I also found that the checkout form accepts a space in all three fields.
- AI built the framework around the recordings: page objects, fixtures, test data, settings, checks and README. It reused some page objects, settings and tests from the earlier Python draft.
- AI also added the tests that were not in the recordings: most rejected logins, logout, cart reload and totals.

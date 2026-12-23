# AI usage

Tool: Claude Code (Claude Opus 5.6) in VS Code. Prompts are copied as written.
Part 1 prompts are in the Part 1 document.

## Part 2: UI automation

1. "delete everything in that repo, write playwright with python"

   Replaced an earlier AI-written TypeScript version with a Python draft.

2. "first delete everything from github. EVERYTHING. we will start fresh for part 2 and onwards. for now, only part 1 is done"

3. "build part 2 using playwright with python and pytest. and also i deleted all the repos you made and we will start fresh, for the automation lets use code gen, start the playwright recorder."

4. "https://www.saucedemo.com/ start with this link on code gen"

5. "done recording, build the framework from it"

6. "check what i recorded"

7. "turn on the recorder again, i want to cover more cases"

8. "done recording, add these cases to the framework"

9. "also, i just gave a space on the zip code and it accepted. i tried this with all three fields, and all three accepted the space"

10. "run the tests, then create the repo and push it"

### Who did what

- I recorded two sessions with Playwright codegen (`ui-automation/recordings/`). I also found that the checkout form accepts a space in all three fields.
- AI built the framework around the recordings: page objects, fixtures, test data, settings, checks and README. It reused some page objects, settings and tests from the earlier Python draft.
- AI also added the tests that were not in the recordings: most rejected logins, logout, cart reload and totals.

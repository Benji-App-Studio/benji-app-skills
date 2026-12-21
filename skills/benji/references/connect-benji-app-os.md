# Connect Benji App OS (optional)

[Benji App OS](https://os.benji.app) keeps an app's revenue, funnel, ads and research in one place. Connected, the agent reads those numbers itself instead of asking for them. Nothing in this package needs it.

## Connect

1. The user signs in at os.benji.app and opens **Settings › Connect to Claude**. That page makes a token and shows the exact command or settings to paste for their AI tool. They do this themselves: the token is a password, so it never goes in the chat or in the project folder.
2. The server's address is `https://os.benji.app/api/mcp`.
3. They restart the AI tool. Its tools appear under the name given in the command.

## Check

Ask for the account's apps or the latest numbers. If the answer is "token isn't valid", the token was deleted or belongs to another account: they make a new one on the same page.

## Use it for

- the numbers in `s5-connect-sources`, `s5-read-numbers` and `s5-weekly-review`
- competitors' ads and saved research
- their course workspace, if their account has Benji's course: call `course_status` first. Its projects are separate from the `benji/` folder this package writes, so pick one place to keep the plan and say which.

Anything it writes or sends still needs the user's clear yes. Ads are created paused.

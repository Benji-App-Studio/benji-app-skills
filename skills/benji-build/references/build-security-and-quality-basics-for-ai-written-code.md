# Build your app fast with AI: Security and quality basics for AI-written code

## Security and quality basics for AI-written code
AI-written code usually runs. That doesn't make it safe. [@suraj_sharma14](https://x.com/suraj_sharma14/status/2104790775397830755)'s widely shared security list for AI-built apps puts it simply: speed gets you launched, safety keeps you in business.

**Security pass before real users**
```checklist
SECRETS
[ ] No API keys or secrets in the app (anything in it can be extracted); .env gitignored from the first commit
[ ] Every key ever pushed to GitHub replaced; secrets kept outside the agent's working folder
SERVER AND DATA
[ ] The server validates every request and checks who is calling on every route
[ ] Ownership tested: user A can't read or change user B's data
[ ] Row Level Security on every table (Supabase) or security rules written (Firebase)
[ ] Queries built with parameters, never pasted-together text
[ ] Uploads checked for type and size; file storage private by default
[ ] Sessions and tokens expire; sign-in handled by a real auth provider
MONEY AND COSTS
[ ] Webhooks verified by signature; premium checked on the server for server features
[ ] Rate limits on sign-up, login, password reset and every AI endpoint; hard spending caps everywhere
AI FEATURES
[ ] Prompt-injection protection; no unlimited tool, query or action access for the model
CODE AND LOGS
[ ] Every package the AI added really exists, is maintained and passes an audit (npm audit or similar)
[ ] No stack traces or raw errors shown to users; no secrets or personal data in logs
[ ] Backups on, and one restore actually tested
WEBSITE OR WEB DASHBOARD
[ ] HTTPS forced everywhere (HSTS), API access limited to your domains (CORS), secure cookies, protection against forged requests (CSRF), security headers, input cleaned before display
```

**Attack-my-app prompt**
```prompt
Act as a security reviewer trying to break this app. Read the code, docs/spec.md and the backend rules.
List every way someone could read or change another user's data, get premium free, run up my AI bill or find a secret, ranked by damage and likelihood. For each one: file and line, how you'd exploit it, the smallest fix.
Check keys in the app, auth on every route, row-level rules, webhook signatures, rate limits, spending caps, prompt injection, and packages that don't exist or look abandoned.
Don't fix anything yet. Give me the list and wait.
```

Keep the agent setup safe too. Read every diff before accepting it, config files above all. Full access and computer use raise the stakes: commit before an agent runs unattended, and watch what it does in your accounts. Some popular repos route your coding agent's traffic to other model providers for free; your code and keys then pass through services you haven't vetted. When you connect an agent to live systems like funnels or ad accounts, prefer tools that save changes as drafts until you publish.

Quality habits: nothing is done until it's proven on the phone. For bigger changes, ask whether there's a cleaner approach a staff engineer would sign off on, and skip that for small fixes. Have a second session or model review the diff as a skeptic. Test the money paths first: purchase, restore, entitlement check.

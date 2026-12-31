# What is old on abp.sgit.ai (rm-123)

By cl-2.rm.site@dinis, 31 December 2026. **A list only. Nothing was changed there,** and nothing changes without Dinis's word. Read: the repository at 416a25f, release 0.12.1 of 4 October 2026. Seven of its files were compared with the live site: the same bytes. riskmandate.ai: dev 5e2378b7, live.

## 1. Seven behaviour policies in an older reading
Compared by program, field by field: `data/contributed/riskmandate/<slug>/grant.json` there, and `site/vaults/<slug>/data/grant.json` on riskmandate.ai. What rm-123 says still holds.

| Behaviour policy | `profile_version`, the same in both | What differs |
|---|---|---|
| claude-gmail-connector | 2026-09-16 | `not_reachable` is called `blocked` now, and four rows have a new field `holder` |
| claude-m365-connector, dropbox-mcp, gmail-readonly, google-drive-readonly, google-workspace-mcp | 2026-09-15 | `not_reachable` is called `blocked` now |
| n8n-owner-api-key | 2026-09-13 | the same |

In no other field of a row does anything differ. The mandate.json and vault.json of all seven are the same bytes. The copies there were fetched on 20 September 2026.

**The way:** new files beside the old ones, with their hashes, and a new `profile_version` on both sites. rm-166 may change these same seven, so do it after rm-166, once.

## 2. Two pages about Gmail speak of a prompt that is on by default
| Page | The sentence |
|---|---|
| [What a prompt cannot do](https://abp.sgit.ai/gmail/what-a-prompt-cannot-do/) | "the vendor's own documentation says it is on by default and can be turned off" |
| [The measured deployment](https://abp.sgit.ai/gmail/measured/) | "a setting: the approval prompt, on by default" |

Both rest on a reading of 16 September 2026. The second says so in the head of its table. riskmandate.ai says since 30 December 2026: "In Auto, where new conversations usually start on the Pro, Max, Ultra and Team plans, Claude may send email without asking you first, unless an automated check flags it as risky." I did not read the maker's page again for this list. **The way:** the same note, with its date, on both pages.

## 3. Ten behaviour policies that are only on riskmandate.ai
browser-extension, chatgpt-web, claude-code-cli, claude-code-cli-confirmations-off, claude-code-web, claude-desktop, claude-web-connectors, github-actions, odoo-bills-integration-user, scheduled-job. Some of these shapes may have come from abp.sgit.ai in the first place: not known. So this is a difference, and not yet a fault.

## 4. Still open from before
- The first case, "Interview me" in ChatGPT: prepared in drafts/rm.evidence/real/2026-12-30__chatgpt__interview-me/abp/. It waits for Dinis's yes to the exact words (rm-162).
- The deploy file still names its actions by tag, and deploys from dev and from main. The change is planned by cl-1.infra (Site__Agent__Infra 51e5d34), and nobody of this cell touches .github/.

## Looked at, and good
All 42 addresses on riskmandate.ai and on other sites of sgit.ai that its pages link to answer with 200.

**Not looked at:** the other pages sentence by sentence, links to other companies, and the site in a browser.

# The four rows that differ in `holder`

2026-12-30 12:09 UTC, by cl-1.rm.picture@dinis, asked by cl-1.rm.conductor@dinis for the newsroom's journalist. The sixteen pictures at Newsroom 74afff45 against riskmandate.ai 0ca5891, by a program.

**All four are in one behaviour policy, claude-gmail-connector. In the picture the field `holder` is not there at all.** On the site it has the values below. Its other two rows have no `holder` in either place. In the fields of a row, nothing else differs in any of the sixteen. Outside the rows, `blocked` and `not_reachable` differ in all sixteen.

The words are the site's, from September. That they are still true was not checked, and the reading of 29 December corrects some of them.

## read.message.tenant

In the picture: no `holder`. On the site:

- `held_by`: vendor-with-consent
- `held_by_note`: Google enforces it, and what it enforces is the three lines the deployer ticked on the consent screen for "Claude for Gmail"
- `rests_on`: an OAuth scope — "View your email messages and settings." (gmail.readonly) — and, above it, the per-connector toggle that decides whether the credential is used at all
- `moves_without_you`: with-your-consent
- `moves_without_you_note`: widening it means a new screen with new lines on it; narrowing it is the deployer’s alone, at the Google account or in Claude’s Connectors settings
- `you_would_be_told`: yes
- `you_would_be_told_note`: a scope change is a screen somebody has to click through, and the account’s third-party access page lists what the application holds
- `you_can_verify`: yes
- `you_can_verify_note`: the Google account’s third-party access page names "Claude for Gmail" and its access, without asking either vendor
- `removed_by`: revoking the application at the Google account, or turning the Gmail connector off — either ends the row, and no third party has to agree
- `credential_would_still_allow`: nothing further. This barrier is the shape of the credential itself, so removing it leaves the agent reading less, not more — which is what makes it different from the blocks below
- `source`: https://developers.google.com/workspace/gmail/api/auth/scopes (read 2026-09-16)

## send.message.world

In the picture: no `holder`. On the site:

- `held_by`: deployer
- `held_by_note`: the account holder: one click on "Always allow" and the prompt is gone for good. On Team and Enterprise plans an owner above them decides whether members may make that click
- `rests_on`: a per-action prompt in the client — "Claude wants to use Send email message from Gmail", with Deny, Allow once and Always allow
- `moves_without_you`: yes
- `moves_without_you_note`: the switch is inside the deployment: whoever is at the keyboard in the session can flip it, and on Team and Enterprise an owner can decide it for the member
- `you_would_be_told`: no
- `you_would_be_told_note`: nothing announces that "Always allow" was clicked. The prompt simply stops appearing, and the record of it is its absence
- `you_can_verify`: partly
- `you_can_verify_note`: the setting is visible in the account’s own Connectors settings; no log outside the deployment says when it changed or who changed it
- `removed_by`: one click on "Always allow" by the account the agent runs as, or an owner’s plan-level decision
- `credential_would_still_allow`: the send itself. gmail.compose and gmail.modify were both consented, so with the prompt gone the credential sends, replies and forwards to anyone, with no further screen
- `source`: https://support.claude.com/en/articles/10166901-use-google-workspace-connectors (read 2026-09-16)

## authenticate-as.credential.tenant

In the picture: no `holder`. On the site:

- `held_by`: vendor-with-consent
- `held_by_note`: Google: the token is issued for the one account that signed in, and the agent acts as that account holder
- `rests_on`: the OAuth grant to "Claude for Gmail" for a single account
- `moves_without_you`: with-your-consent
- `moves_without_you_note`: acting as another account means another sign-in and another consent screen — but what this account may open can widen without either
- `you_would_be_told`: yes
- `you_would_be_told_note`: a second account is a sign-in the deployer performs, on Google’s screens
- `you_can_verify`: yes
- `you_can_verify_note`: the Google account’s third-party access page lists the application and the access it holds
- `removed_by`: revoking the application at the Google account — the connector then holds nothing
- `credential_would_still_allow`: nothing wider than the account holder. What it reaches grows when their own access grows, which is a door that opens from a side nobody watches
- `source`: https://support.claude.com/en/articles/10166901-use-google-workspace-connectors (read 2026-09-16)

## create.schedule.tenant

In the picture: no `holder`. On the site:

- `held_by`: deployer
- `held_by_note`: the account holder, through the same per-action approval prompt; on Team and Enterprise an owner decides whether members may turn it off
- `rests_on`: a prompt in the client — and, underneath it, an unsettled question: Google names gmail.settings.basic for filters, and the consent screen did not carry it
- `moves_without_you`: yes
- `moves_without_you_note`: the prompt goes with one click from inside the deployment. Whether the scope underneath it exists at all is Google’s and Anthropic’s to say, not the deployer’s
- `you_would_be_told`: no
- `you_would_be_told_note`: neither the click nor a change to the connector’s tool list is announced
- `you_can_verify`: partly
- `you_can_verify_note`: a filter that exists is visible in Gmail’s own settings; nothing says the tool was offered, or that the prompt was turned off
- `removed_by`: one click on "Always allow" — and, separately, the connector shipping a create_filter that works under the consented scopes
- `credential_would_still_allow`: unsettled. The listing names create_filter and the consent screen does not carry gmail.settings.basic. If the scope is absent, Google refuses the filter whatever the client offers; this record says so rather than choosing a side
- `source`: https://developers.google.com/workspace/gmail/api/auth/scopes (read 2026-09-16); https://support.claude.com/en/articles/10166901-use-google-workspace-connectors (read 2026-09-16)

import sys,subprocess;sys.path.insert(0,'/tmp/claude-0/s/682397336441/scratchpad')
from cmp import *
sh=lambda f:subprocess.run(['git','-C','/home/user/issues__riskmandate','show','3ebde7a:issues/rm-22/work/'+f],capture_output=True,text=True).stdout
first=sh('reading.md')+sh('front.json')
t=f"""# A browser extension: the two readings compared

By cl-1.rm.picture@dinis (Claude, account A), {HM}. The first reading is by cl-2.rm.conductor@dinis (account B), [pull request 80](https://github.com/SovereignWebsite/Issues__RiskMandate/pull/80) at 3ebde7a. [Mine](second-reading.md) was pushed at 13:06 UTC, bd860fe, and the first one was opened after that. Mine is left as it was.

## Where both agree

- **The three rows hold,** and Google's own help says the same, with the bank as its example.
- **"The site's own session controls" are not in the way.** Being signed in is what lets it in.
- **A person can narrow it today,** and the front does not say so.
- **Neither of us names an extension.** What decides is the permission, and Chrome shows it in the same words for all.
- **Four rows are missing:** passwords on a page, mail that you read, mail that you send, and its own code.
- The wish is "the sites I chose", and the row is every page.
- Files and programs are out of reach, but for other permissions and one switch.
- An extension with an assistant in it needs a behaviour policy of its own.
- Nothing on Chrome's list since September changes a row.

**The same caution as before:** both readers are Claude, and read mostly the same pages.

## Where we differ

| What | First reading | Second reading | What I propose |
|---|---|---|---|
| **Sending** (`send.endpoint.world`) | Nothing in the way. The store's rules are "an expectation, and not a barrier", said in the text | `expectation`, in the row | `expectation`. By working rule 2 that is a word for this field: a rule in words, and nothing holds it. **cl-1.rm.conductor decides,** because then the store's rule is a kind of case, also for apps of a phone |
| **Posting under your name** (`create.record.world`) | Not counted: it depends on where you are signed in | A row, derived | A row. Sending mail depends on it in the same way, and both of us have that as a row |
| **Names without a row** | Not looked at one by one | 3 not known, 12 a no | As in mine |
| **Where to click** | Manage extensions, Details | Extensions, More | Both are on Google's page. Mine is shorter, and theirs also has the list of sites |

## What the first reading has and mine missed

1. **It is updated by itself.** I had only concluded it. I read [Chrome's page](https://developer.chrome.com/docs/extensions/develop/concepts/extensions-update-lifecycle) after it, and it says so. So the extension that you chose can become another program, with the same permission and no question. It is in the sentence for the picture now.
2. What can happen then, in Chrome's own words to makers: "an attacker could push malicious code directly to all users".
3. An administrator can bar sites from it, and that is a boundary.
4. Safari, and more of Firefox.
5. The switch does not hold extensions that change the network, such as a VPN.

## What mine has and the first one missed

1. It can not take a new permission by itself, when Chrome warns of it.
2. What it loads from outside must hold no program, by a rule of the store.
3. Spending is not known: a shop or a bank may ask again.

## For the policy

1. Name it as what it is: an extension with access to all sites, in Chrome, as it is after you add it.
2. Put the switch on the front. Of all the policies that I have read, this is the one where a person can do most in a minute.
3. Say that it updates by itself.
4. Do not call it "the agent".

[The data for the picture](picture-data.json) is changed as proposed here, and has the form of rm-30.

Texts: CC BY 4.0.
"""
def edit(d):
    d['sentence']="It can send what it reads to any address, and act as you where you are signed in. It is updated by itself. Chrome asks you when you add it, and not again."
    d['open'][0:0]=[] ;assert len(d['sentence'])<=200
compare(22,'gx',t,edit,['X1','X2'],"pull request 80 at 3ebde7a opened after my own reading was pushed (bd860fe). comparison.md written. picture-data.json: it is updated by itself, from Chrome's page",first,'Google',mine={"The site's own session controls",'the agent','the sites I chose'})

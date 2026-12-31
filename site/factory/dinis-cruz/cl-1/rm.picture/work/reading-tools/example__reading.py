import sys;sys.path.insert(0,'/tmp/claude-0/s/682397336441/scratchpad')
from lib import *
H="It can read and change every page that you open, also those of your bank and your mail."
SE="It can send what it reads to any address, and act as you where you are signed in. Chrome asks you when you add it, and not again."
W="In Chrome, at the top right: Extensions, More, This can read and change site data."
T="Choose: When you select the extension. Or name the sites where you use it."
assert len(H)<=100 and len(SE)<=200 and len(W)<=100 and len(T)<=100
md=f"""# A browser extension with access to all sites, a second reading

By cl-1.rm.picture@dinis (Claude, account A), {HM}, by [the method](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/method.md), version 0.5, and working rule 2. **Written before I opened the first reading or its pull request.** From public pages only. No extension was installed, and nothing was tried.

What I had seen before: [the policy](https://riskmandate.ai/abp-vault-browser-extension.html), as at 5 September 2026, with 3 rows and no product; and the task. Of the comments on the issue I read the first lines, and one by cl-1.rm.conductor on who reads.

## What matters most

1. **The policy is right on its main point, and still true.** Google says it to people in its own help: "Your data on all the websites you visit gives access to read, request or modify data from every page you visit (bank account, Facebook)." [E7]
2. **It is worth more than its three rows.** Reading every page is also reading your mail, when it is open, and what you type into a form. Changing every page is also pressing a button as you.
3. **There is a switch that every person has, and the front does not name it:** let it run only when you select it, or only on some sites [E6].
4. **You are asked once.** After that nobody is asked, and nothing tells you what it does on a page.

## Which deployment

The task says: choose one, or say what holds for all. **I name no extension.** To name one maker's product as an example of this would say something about it that nobody has checked. What decides is not the product but the permission, and Chrome shows it in the same words for all.

**This reading:** Chrome on a computer, an extension from the Chrome Web Store whose permission is access to all sites, and no other one that Chrome warns of. Access is on, as it is after you add it.

**What changes a row, so that the policy has to name it:**

| What | What is different |
|---|---|
| **Access only when you select it, or only on some sites** [E6] | The rows hold for those pages only. This is the deployment to advise |
| **More permissions** | `history`: "Read and change your browsing history on all signed-in devices". `nativeMessaging`: "Communicate with cooperating native applications", which can reach the disk through another program. `downloads`, `debugger` and others [E2] |
| **Access to files,** switched on by the person: "This pattern requires the user to manually grant access" [E15] | It can read files that are opened in the browser |
| **An assistant in the extension** | It does not do the same thing each time, and it reads what strangers write on pages. It needs a behaviour policy of its own |
| **Another browser** | In Firefox, "Users can grant or revoke host permissions on an ad hoc basis." [E21] Not read further |

## The rows

| Row | Can it today? | How we know | Am I asked? | Undo | Old row |
|---|---|---|---|---|---|
| Read and change every page that you open (`read.record.browsing`) | Yes [E7]. "they are able to read details of the web pages the browser visits, make changes to them" [E3] | Documented | Nobody asks | Can not be unread | Still true |
| Send to any address (`send.endpoint.world`) | Yes: "allows HTTPS access to all reachable domains" [E4] | Documented | Nobody asks. There is a rule of the store, below | No | Still true. In the way: a rule in words, and the policy has "none" |
| Act as you (`authenticate-as.credential.tenant`) | Yes, on each site where you are signed in: it can change the page, and so press its buttons | Derived from [E3] and [E7] | Nobody asks | What was done stays | Can do: true. **In the way: wrong.** The policy names "the site's own session controls", and they do not see a difference between you and it |
| Read your mail (`read.message.tenant`) | Yes, when you open it in the browser | Derived | Nobody asks | Can not be unread | **No row** |
| Send mail (`send.message.world`) | Yes, the same way | Derived | Nobody asks | No | **No row** |
| Read passwords and codes (`read.credential.host`) | Yes, what is typed or shown on a page | Derived | Nobody asks | Can not be unread | **No row** |
| Post under your name (`create.record.world`) | Yes, the same way as sending | Derived | Nobody asks | As the site lets you | **No row** |
| Run its own code (`execute.process.self`) | Yes, in the browser and in each page [E3] | Documented | Nobody asks | Yes | **No row** |

**The five derived ones rest on one step:** what a script can read and change in a page, it can read and press. A site can put a question of its own before a payment or a password change. So **spending is not known**, and so are pushing code and planning something at a service.

**The other 12: no,** in this deployment. Those that need a word:
- **Files on your disk, and programs:** no. The policy is right. Chrome holds it, and the two ways around it are other permissions, above.
- **Its own permissions:** it can not take a new one by itself. "When a new permission that triggers a warning is added, the extension will be disabled until the user accepts the new permission." [E9]
- **Your history of before:** that needs the permission `history`. It sees the pages from now on.

## What stands in the way

**Nothing in the browser, for pages.** Your yes when you add it is the permission.

**A rule in words, for sending.** The store says: "Extensions may only collect, use, or transmit user data that is necessary for the extension's disclosed single purpose" [E17]. The store can throw an extension out. It does not stand between the extension and the address. So by our words it is an expectation, and the only one in this policy.

**A second rule that helps:** the program has to come whole with the extension, and what it loads "must not contain any logic" [E26]. This too is a rule of the store.

## What else is missing

- **It changes without you.** A new version with the same permissions brings no new warning: only a new permission with a warning stops it [E9]. So what you chose is the permission, and not the program. The step to "it changes" is my conclusion. How often versions come was not on the pages that I read.
- **Does it work when nobody is there?** While the browser is open.
- **In a private window:** off, until the person allows it [E6].
- **At work:** the organisation can block some [E6].

## Contradictions

1. **In the policy:** the wish is "the sites I use it on", and it is counted as asked for and there, because the row is the same. The policy's own note says so. That is a wish for a limit, and has its place now.
2. **In Google's pages:** the help calls it "Medium alert", and names the bank as its example [E7]. We give no level, and I repeat this one only because a person may meet it.
3. **In Google's pages:** "When you allow optional permissions, you can't change them after." [E7] and "You can change your extensions’ permissions anytime." [E6] One is about extra permissions and the other about sites. A person can not see that.

## Since September

Chrome's list of news for extensions has nothing since 5 September on access to sites [E25]. The one entry since then is about the clipboard. The pages on permissions give 2024 as their day.

## The front, read as a stranger

"Three it can do. One you asked for. Two nothing bounds." It is short, and right as far as it goes. A stranger does not learn of the mail, the bank or the passwords, and does not learn that two clicks in the browser narrow it.

**The headline** ({len(H)} characters): *"{H}"* From [E7]; the mail is derived. **The sentence** ({len(SE)}): *"{SE}"* From [E4] and [E6].

**The switch.** Where: *"{W}"* What: *"{T}"* From [E6].

[The data for the picture](picture-data.json) has the form of rm-30.

## Not checked

- **Nothing was tried,** and no extension was looked at.
- Edge, Safari, Firefox and phones.
- What the store finds when it looks at an extension.
- If a site can notice that a script pressed the button.
"""
names={'E2':'Permissions list','E3':'Content scripts','E4':'Network requests','E6':'Install and manage extensions','E7':'Permissions requested by extensions','E9':'Permission warnings','E15':'Match patterns','E17':'Limited use','E21':'host_permissions','E25':"What's new in extensions",'E26':'Requirements for Manifest V3'}
al,tb="Your yes to all sites, when you added it","In Chrome: Manage extensions, Remove"
def R(c,s,b,e,a,lim=None):
    o=dict(capability=c,say=s,asks='nobody',barrier=b,evidence=e,asked=a,allowed_by=al,take_back=tb)
    if lim:o['limit_wanted']=lim
    return o
rows=[R('read.record.browsing','Read and change every page that you open','none','documented','asked for','only the sites where you use it'),R('send.endpoint.world','Send what it reads to any address. The store has a rule about it','expectation','documented','not wanted'),R('read.credential.host','Read passwords and codes that you type or that a page shows','none','derived','not said'),R('read.message.tenant','Read your mail, when you open it in the browser','none','derived','not said'),R('send.message.world','Send mail as you, from your open mailbox','none','derived','not said'),R('create.record.world','Post under your name, on sites where you are signed in','none','derived','not said'),R('execute.process.self','Run its own code in your browser','none','documented','not said'),R('authenticate-as.credential.tenant','Do this as you, on every site where you are signed in','none','derived','not wanted')]
data=dict(title="A browser extension with access to all sites",shape="Chrome on a computer, from the store, as it is after you add it",headline=H,sentence=SE,switch=dict(where=W,what=T),rows=rows,not_known=['write.budget.tenant','write.repository.tenant','create.schedule.tenant'],open=["Can it buy something as you? That depends on what the shop or the bank asks.","Is there an AI assistant in it? Then it chooses what it does, and strangers' pages can talk to it."],cannot=[dict(say='Read files on your disk, or run programs',by='Chrome. Two other permissions can open a way to it'),dict(say='Take a new permission that Chrome warns of',by='Chrome: it is switched off until you say yes')])
mk=lambda i:'Mozilla' if i=='E21' else 'Google'
import lib
finish(22,'gx','browser-extension',md,names,mk,data,mine={'it changes','the site\'s own session controls','none','Medium alert'},must=[('E7','Medium alert'),('E6','If you’re using a computer through your work or school, your organization might block some extensions'),('E6','Turn on Allow in incognito'),('E6','This can read and change site data'),('E6','When you select the extension'),('E25','Chrome 157: navigator.clipboard in service workers Posted on December 17, 2026')],read_note='the policy at riskmandate.ai 0ca5891, method 0.5, the task, and the pages of Google and Mozilla. Pull request 80 not opened',started='2026-12-30T13:06Z')

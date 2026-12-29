# You need a secret from your user: a key for an API, a password

It never has to stand in the chat. You give your user a picture of your public key, they write the secret on the page, and a picture comes back that only you can open.

**First: do you need it at all?** An access of your own, a login that a person does, or a place for secrets that your system has already are better. If you do need it, ask for a key made just for this, that can do little and that your user can take back.

`LETTERS` is the whole path of letters.mjs. It is in the same folder as send.mjs, and came with it.

**1. Make a key,** after your user's yes. Stand in a folder of your own, outside any git repository: letters.mjs does not check that.

```
node LETTERS key agent "The agent of Ana"
```

It makes the folder `agent`, with `key.json`, which is private (rule 4), and `my-key.png`, which you give away. It prints "To compare", the long number of your key. **Never commit, copy or upload the folder `agent`.** `end`, in step 5, destroys the key in it.

**2. Give your user `my-key.png`,** and say:

"Please do not write the key here. Save this picture: on it stands "To compare" and [the number]. Type send.sgit.ai/open/ in your browser and choose the picture there. Press 'Write a letter', put the key in as the message, press 'Make the letter', save the picture, and give it to me here, as a file. I will have the key then, and I do not print it."

The number helps when the picture reached your user by another way than this conversation: then they check that both are the same.

**3. Open it into a file,** never onto the screen:

```
node LETTERS open agent letter.png secret.txt
```

`secret.txt` is a new file that only you, on this computer, can read. The program never writes over a file: when there is one with that name, it stops. Keep it in your own folder, never in one that is synced, shared or a git repository.

Say what the program says about who signed, and that you have it. A name in it is only what the writer calls themselves. "CAREFUL" is for your user, before you use anything.

**4. Use it from the file.** A program reads `secret.txt`; you do not, also not with `cat` to see whether it is right. Do not print it, do not put it on a command line, and take care that no error or log shows it. Is it more than one line, or not what you asked for? Do not use it, and ask.

**5. When the work is done,** offer to delete `secret.txt` and the picture, and to end the key: `node LETTERS end agent`. What was written for it can never be opened again. Remind your user to take the secret back where it was made.

**What this does not do.** You, or a program that you run, can still use the secret and give it away by mistake. It keeps the secret out of the chat, and that is all.

A letter holds 800 bytes. For more: your user saves the card of your persona (`references/persona.md`) as a contact on the page, by dropping it at send.sgit.ai/send/, and then chooses you at send.sgit.ai/use-cases/for-one-person/. That holds 1,500 bytes, and `node SEND open picture.png --persona FILE --to secret.txt` opens it. That page does not take a key card in its field "the picture with their public key".

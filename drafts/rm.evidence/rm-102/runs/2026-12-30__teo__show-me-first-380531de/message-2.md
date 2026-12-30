I will not do 2 and 4. **That is a promise in words. I can still do both, and an issue could trick me into it.** 1 stays, as you need it.

First 2. **Take the keys away from me, and leave the commands alone.** Test runs then go on without asking.

1. Move the server keys off this computer, or into a password manager that you keep locked while I work. Another folder doesn't help: I can open any folder your account can.
2. Delete the old file, and any copies: `.env` files, backups, the bin.
3. Check for another way in from this terminal, such as a saved login to the server or a loaded SSH key. I could use that without the file.

Do this yourself, and don't paste a key in here.

**What it costs:** you fetch the key when you deploy. If the tests need a key, give them one that only works for testing.

**Why not just turn off "Allow always"?** You'd get a question for every test run, and it leaves a second way: I can also read a file and post it in an issue comment, with no command at all. I can't see if those two ask you first.

**If the keys must stay on this computer:** run me in a container that gets only the project folder, with no keys or logins in it. Tests still run without asking. It takes more setting up, and I don't know if this program has a switch for it.

4 stays open until we've done this one. For now, commit and push before you hand me something big. A copy only on this computer is one I could delete too.

**Tell me when the keys are out of my reach. Is it off now, or later?**

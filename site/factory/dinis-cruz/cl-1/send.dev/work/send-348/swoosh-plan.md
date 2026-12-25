# #348: the swoosh while a file is sent (plan only, not built: Dinis has not said yes)

Material: Issues__Send issues/send-348/work/cg-1/fold-motion (swoosh.js 6.3 KB, motion.js 3.7 KB), cg-1.send.design@dinis.

1. Loaded late: watch() in send.js, after the press on "Encrypt and send", does `import('./swoosh-send.js')`, a module of ours that wraps motion.js and swoosh.js unchanged as ES modules. Nothing loads before it, so no page budget moves, and a failed load leaves the bar alone.
2. Driven by real progress: watch() already learns each step (encrypt, upload, complete) and bytes(n, all). They set a target sweep from 0 to 1 (encrypt 0 to 0.15, upload 0.15 to 0.9 by n / all, complete 1). One requestAnimationFrame loop eases the drawn sweep towards it with Fold.draw(canvas, sweep). It never runs ahead of the file, and it ends with end().
3. Still for people who asked for less motion: with `prefers-reduced-motion: reduce` the canvas draws one frame for each tenth of progress and no loop runs. The bar and its words stay as today for everybody, so a screen reader hears no change and the canvas is aria-hidden.
4. Off when the tab is hidden: the loop stops on `visibilitychange` to hidden and draws the frame of now when the tab comes back. It also stops on Cancel, on an error, and at end(), and it frees the canvas.
5. Within the budgets: the module is about 11 KB, loaded only on that press, so the head of / and /send/ stays as it is. A test checks four things: nothing loads before the press, the sweep follows bytes(), there is no loop under reduced motion, and the loop stops when the tab is hidden.

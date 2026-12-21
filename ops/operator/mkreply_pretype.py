import os
import sys
# REPLIES FROM THE DOMAIN MAILBOX (the owner, 20 Dec 2026, 14:54 Chicago, option A): his signature stays on the mail he
# writes himself and is removed from every automated reply. Gmail may put the signature into a reply box when it
# opens; send-pass.txt's REPLY IN A THREAD recipe then needs these two steps in the domain mailbox's window only:
#   pretype  run it where the recipe runs its PRE-TYPE guard (after clicking Reply and waiting 5 s): it removes the
#            signature and Gmail's spacer, THROWS unless exactly one reply box is open, nothing of a signature is left
#            outside the quoted mail and the box is otherwise empty, then puts the cursor on a clean first line above
#            any quoted mail. Type only after it returned "REPLY BOX READY".
#   presend  run it right after typing, BEFORE the recipe's post-type guard: Gmail puts an empty spacer line back
#            under the typed text in a mailbox that has a reply signature (live check, 21 Dec 2026, 04:4xZ), so it
#            removes empty lines after the last typed line, then THROWS if any part of a signature is in the box. The
#            recipe's own guard (exact text) runs after it, then ctrl+Return. Quoted mail (.gmail_quote, blockquote) is
#            never touched or counted.
# A thrown error means: do not send that reply, write the error into the Check log and tell Joseph in the day's line.
# usage: python3 ops/operator/mkreply_pretype.py pretype|presend      (prints one JavaScript expression)
which = sys.argv[1] if len(sys.argv) > 1 else ''
if which not in ('pretype', 'presend'):
    raise SystemExit('usage: mkreply_pretype.py pretype|presend')
LIB = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'strip-signature.js'), encoding='utf-8').read()
if which == 'pretype':
    body = ("const b = oneBody('reply'); const n = strip(b, null); const left = leftovers(b);\n"
            "if (left) throw new Error('SIGNATURE NOT REMOVED: ' + left + ' part(s) of it still in the reply box; reply blocked');\n"
            "const rest = outside(b);\n"
            "if (rest) throw new Error('REPLY BOX NOT EMPTY: ' + rest.slice(0, 60) + '; reply blocked');\n"
            "let first = b.firstChild;\n"
            "if (!first || first.nodeType !== 1 || !junk(first)) { first = document.createElement('div'); "
            "first.appendChild(document.createElement('br')); b.insertBefore(first, b.firstChild); }\n"
            # Gmail leaves an empty spacer line (<br clear=all>) after the cursor line; typed text would end in blank
            # lines (seen at the live check, 21 Dec 04:4xZ). Remove empty spacer after the first line, never quoted mail.
            "for (let c = first.nextSibling; c; ) { const nx = c.nextSibling; if (junk(c)) c.remove(); c = nx; }\n"
            "b.focus(); const r = document.createRange(); r.setStart(first, 0); r.collapse(true);\n"
            "const sel = window.getSelection(); sel.removeAllRanges(); sel.addRange(r);\n"
            "if (n) b.dispatchEvent(new InputEvent('input', {bubbles: true}));\n"
            "return 'REPLY BOX READY: ' + (n ? 'signature removed' : 'no signature present');")
else:
    body = ("const b = oneBody('reply'); let spacer = 0;\n"
            "const isQuote = c => c.nodeType === 1 && (c.matches('.gmail_quote, blockquote') || !!c.querySelector('.gmail_quote, blockquote'));\n"
            "const kids = Array.from(b.childNodes);\n"
            "for (let i = kids.length - 1; i >= 0; i--) { const c = kids[i]; if (isQuote(c)) continue; if (junk(c)) { c.remove(); spacer++; } else break; }\n"
            "if (spacer) b.dispatchEvent(new InputEvent('input', {bubbles: true}));\n"
            "const left = leftovers(b);\n"
            "if (left) throw new Error('SIGNATURE PRESENT: ' + left + ' part(s) in the reply box; reply blocked');\n"
            "return 'NO SIGNATURE IN THE REPLY' + (spacer ? ' (' + spacer + ' empty line(s) under the text removed)' : '');")
print("(() => {\n" + LIB + "\n" + body + "\n})()")

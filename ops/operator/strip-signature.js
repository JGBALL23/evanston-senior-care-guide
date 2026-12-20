// SIGNATURE REMOVAL for the guide's domain mailbox (owner's decision of 20 Dec 2026, 14:54 Chicago, option A):
// "Preserve my premium Gmail signature for emails I personally compose. Automatically remove it from automated
// outreach and replies, retaining the existing professional closing, applicable disclosures, credibility rules and
// opt-out placement." "If signature removal fails, block the send and report it."
// Gmail puts the account's signature into every compose window it opens, below the text, so it would stand under the
// P.S. and repeat the name lines. These helpers take it out of the box BEFORE the existing guard runs. Every check
// THROWS, and a thrown error stops the batch before the Send click. Only the sender's own signature is touched:
// anything inside quoted mail (.gmail_quote, blockquote) is left exactly as it is. Wrapped by mkbatch_send.py (domain
// batches only) and mkreply_pretype.py; never run in the Gmail account's window. Tests: test_strip_signature.sh.
const SIG_SEL = '[data-smartmail="gmail_signature"], .gmail_signature';
const PREFIX_SEL = '.gmail_signature_prefix';
const inQuote = e => !!e.closest('.gmail_quote, blockquote');
const own = (b, sel) => Array.from(b.querySelectorAll(sel)).filter(e => !inQuote(e));
const bare = s => (s || '').replace(/[\s\u00a0\u200b\u200c\u200d\ufeff]/g, '');
// Gmail's spacer around a signature: blank lines, empty blocks and the "-- " line. Nothing with text, a link, an
// image, a table or quoted mail counts as spacer.
const junk = n => {
  if (n.nodeType === 8) return true;
  if (n.nodeType === 3) { const t = bare(n.textContent); return t === '' || t === '--'; }
  if (n.nodeType !== 1) return false;
  const hard = 'img, table, a, input, .gmail_quote, blockquote';
  if (n.matches(hard) || n.querySelector(hard)) return false;
  const t = bare(n.textContent);
  return t === '' || t === '--';
};
// what is left of a signature: its marked block, Gmail's "-- " prefix, and any image or table outside quoted mail
const leftovers = b => own(b, SIG_SEL).length + own(b, PREFIX_SEL).length + own(b, 'img, table').length;
// want = the number of characters the box must hold afterwards (a new email: the prepared body), or null (a reply
// box, which must be empty before typing). Spacer is removed only while the box still holds more than "want".
const strip = (b, want) => {
  let removed = 0;
  const over = () => want === null || b.innerText.length > want;
  for (const p of own(b, PREFIX_SEL)) { if (p.isConnected) { p.remove(); removed++; } }
  for (const s of own(b, SIG_SEL)) {
    if (!s.isConnected) continue;
    let top = s;   // Gmail may wrap the signature: climb while the wrapper holds nothing but it and spacer
    while (top.parentNode && top.parentNode !== b &&
           Array.from(top.parentNode.childNodes).every(c => c === top || junk(c))) top = top.parentNode;
    let before = top.previousSibling, after = top.nextSibling;
    top.remove(); removed++;
    while (after && junk(after) && over()) { const n = after.nextSibling; after.remove(); after = n; }
    while (before && junk(before) && over()) { const n = before.previousSibling; before.remove(); before = n; }
  }
  return removed;
};
// the text of a box outside quoted mail, without Gmail's typing hint
const outside = b => {
  const c = b.cloneNode(true);
  c.querySelectorAll('.gmail_quote, blockquote').forEach(e => e.remove());
  return bare(c.textContent).replace('Press/forHelpmewrite', '');
};
const oneBody = what => {
  const bs = Array.from(document.querySelectorAll('div[aria-label="Message Body"]'));
  if (bs.length !== 1) throw new Error('SIGNATURE CHECK FAILED: ' + bs.length + ' message boxes open; ' + what + ' blocked');
  return bs[0];
};

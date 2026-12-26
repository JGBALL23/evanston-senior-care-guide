// A personalized version of a printable sheet, made ONLY when an organisation
// asks for one in writing. The owner, 26 Dec 2026: "Yes to personalized sheets
// when explicitly requested and authorized by the organization. Preserve our
// independence and disclosures, and avoid implying endorsements or
// partnerships that don't exist." (task ACQ-1831)
//
// What a personalized sheet adds, and nothing else:
//   1. a "From" line: the organisation's name and its own line, as it
//      confirmed them in writing;
//   2. the words that the sheet was prepared at its request;
//   3. (the default disclosure stays unchanged and in full: the sheet's own);
//   4. a tag of its own (ps-...) on the sheet's link, so that a family's visit
//      is told from the office's own clicks on the email's tag;
//   5. "Checked on" and "Good through" dates.
// Until the organisation has approved the finished sheet (a second message
// of its own), the sheet prints as a PROOF, not for use.
//
// What it never carries: "partner", "in partnership with", "recommended by",
// "endorsed by", "sponsored", "approved by", "official", a logo, or any
// sentence that speaks for the organisation. requestFrom() refuses a record
// whose name or line contains such words, or an address with "@" (no person's
// address is ever printed or stored here).
//
// The request record (one JSON object; no person is named in it, the request
// itself stays in the mailbox and is identified by a hash):
//   {"organisation": "...", "line": "...", "tag": "ps-<short>",
//    "requested_on": "YYYY-MM-DD", "request_msg_sha256": "<16 hex>",
//    "approved_on": "YYYY-MM-DD" | null, "approval_msg_sha256": "<16 hex>" | null}
// The ledger of requests is ops/operator/personalized_sheets.json on the
// branch ops/operator-state.
//
// A personalized sheet is not published on the site: the generator refuses
// an output path inside _dist/.

import { resolve, relative, sep, isAbsolute } from "node:path";

export const TAG_RE = /^ps-[a-z0-9]+(?:-[a-z0-9]+)*$/;
export const HASH_RE = /^[0-9a-f]{16}$/;
export const DATE_RE = /^\d{4}-\d{2}-\d{2}$/;
// Proposal, the same number as the desk cards' (pull request 559): a sheet is
// good for 90 days after the oldest date its lines were checked.
export const GOOD_DAYS = 90;
export const FORBIDDEN = [
  /partner/i, /recommend/i, /endors/i, /sponsor/i, /approved by/i,
  /\bofficial/i, /certified by/i, /affiliat/i, /on behalf of/i, /@/,
];

const MONTHS = ["January", "February", "March", "April", "May", "June", "July",
  "August", "September", "October", "November", "December"];
export const longDate = (iso) => {
  const [y, m, d] = iso.split("-").map(Number);
  return `${d} ${MONTHS[m - 1]} ${y}`;
};
export const addDays = (iso, n) => {
  const t = new Date(iso + "T12:00:00Z");
  t.setUTCDate(t.getUTCDate() + n);
  return t.toISOString().slice(0, 10);
};
const realDate = (s) => DATE_RE.test(s) && addDays(s, 0) === s;

// Returns {organisation, line, tag, proof, prepared, dates} or throws an Error
// that says what is missing. baseRef is the sheet's own tag; checkedIso the
// oldest date the sheet's lines were checked.
export function requestFrom(rec, { baseRef, checkedIso, today }) {
  const no = (why) => { throw new Error("personalized sheet refused: " + why); };
  if (!rec || typeof rec !== "object") no("no request record");
  for (const k of ["organisation", "line", "tag", "requested_on", "request_msg_sha256"]) {
    if (typeof rec[k] !== "string" || !rec[k].trim()) no(`the record has no ${k}`);
  }
  const organisation = rec.organisation.trim(), line = rec.line.trim();
  if (organisation.length > 90) no("organisation longer than 90 characters");
  if (line.length > 110) no("line longer than 110 characters");
  for (const re of FORBIDDEN) {
    if (re.test(organisation) || re.test(line)) no(`the name or line contains ${re} (never on a personalized sheet)`);
  }
  if (!TAG_RE.test(rec.tag)) no("tag must look like ps-<letters or digits>");
  if (rec.tag === baseRef) no("tag must differ from the sheet's own tag");
  if (!realDate(rec.requested_on)) no("requested_on is not a date");
  if (today && rec.requested_on > today) no("requested_on is in the future");
  if (!HASH_RE.test(rec.request_msg_sha256)) no("request_msg_sha256 must be 16 hex characters");
  const approved = rec.approved_on != null || rec.approval_msg_sha256 != null;
  if (approved) {
    if (!realDate(rec.approved_on || "")) no("approved_on is not a date");
    if (!HASH_RE.test(rec.approval_msg_sha256 || "")) no("approval_msg_sha256 must be 16 hex characters");
    if (rec.approved_on < rec.requested_on) no("approved_on is before requested_on");
  }
  if (!realDate(checkedIso)) no("the sheet has no checked date");
  return {
    organisation, line, tag: rec.tag, proof: !approved,
    prepared: `Prepared by Evanston Senior Care Guide at the request of ${organisation}.`,
    dates: `Checked on ${longDate(checkedIso)}. Good through ${longDate(addDays(checkedIso, GOOD_DAYS))}.`,
  };
}

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

// The block printed under the sheet's title.
export function block(p) {
  const proof = p.proof
    ? `<p class="ps-proof">PROOF for ${esc(p.organisation)} to approve. Not for use until it has approved the finished sheet.</p>\n`
    : "";
  return `${proof}<p class="ps-from"><b>From</b> ${esc(p.organisation)} &middot; ${esc(p.line)}</p>
<p class="ps-req">${esc(p.prepared)} ${esc(p.dates)}</p>
`;
}

// The block takes about three lines; the body is set a little tighter so that
// the sheet stays one US Letter page (the test checks the page count).
export const CSS = `body { font-size: 8.8pt; line-height: 1.22; }
h2 { margin-top: 6pt; }
.ps-from { margin: 0 0 1pt; font-size: 9.8pt; color: #12324a; }
.ps-req { margin: 0 0 5pt; font-size: 8.4pt; color: #44525c; }
.ps-proof { margin: 0 0 4pt; padding: 3pt 5pt; border: 1.5px solid #a33; color: #a33; font-weight: 600; font-size: 8.6pt; }
`;

// The output path of a personalized sheet: never inside _dist/ (never published).
export function checkOut(out, root) {
  const rel = relative(resolve(root, "_dist"), resolve(out));
  if (!(rel === ".." || rel.startsWith(".." + sep) || isAbsolute(rel))) {
    throw new Error("personalized sheet refused: it is never written inside _dist/ (it is not published on the site)");
  }
  return resolve(out);
}

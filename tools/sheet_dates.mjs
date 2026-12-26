// "Checked on" and "Good through" dates for the one-page sheets and their
// desk cards (ESCG worker ACQ-1817, 26 Dec 2026; the owner, 26 Dec 2026:
// "Make the resource genuinely valuable enough that distributing it makes
// their own jobs easier.").
//
// A sheet says the date its contents were last read on their sources
// ("Checked on") and the date by which a desk should fetch a new copy
// ("Good through"), with the line LINK_LINE: the printed link opens the
// page that always carries the current sheet. Good through is the oldest
// check date plus GOOD_DAYS. GOOD_DAYS is a working proposal in the review
// pull request: the owner may set another number here; nothing else moves.

export const GOOD_DAYS = 90;
export const LINK_LINE = "The link opens the guide page, which always carries the current sheet.";
// For a sheet whose printed link opens a guide that does not offer the sheet
// (reader check of 26 Dec 2026, ops/reviews/desk-cards.md): where the current
// copy always is instead.
export const ORGS_LINE = "The current sheet is always at evanstonseniorcareguide.com/for-organizations/.";

const MONTHS = ["January", "February", "March", "April", "May", "June", "July",
  "August", "September", "October", "November", "December"];

// "8 December 2026" -> Date (UTC)
export function parseDay(s) {
  const m = /^(\d{1,2}) ([A-Z][a-z]+) (\d{4})$/.exec(s.trim());
  if (!m || MONTHS.indexOf(m[2]) < 0) throw new Error("not a date like '8 December 2026': " + s);
  return new Date(Date.UTC(+m[3], MONTHS.indexOf(m[2]), +m[1]));
}

export const fmtDay = (d) => `${d.getUTCDate()} ${MONTHS[d.getUTCMonth()]} ${d.getUTCFullYear()}`;

// The good-through date for the oldest of the given check dates.
export function goodThrough(...checked) {
  const oldest = Math.min(...checked.map((s) => parseDay(s).getTime()));
  return fmtDay(new Date(oldest + GOOD_DAYS * 86400000));
}

export const oldestDay = (...checked) =>
  fmtDay(new Date(Math.min(...checked.map((s) => parseDay(s).getTime()))));

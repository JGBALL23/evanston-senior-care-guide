import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import disclosure_check as D

OLD = ("Disclosure: I work at Westminster Place in Evanston. The guide is my own independent project, it includes "
       "an optional way to request a tour there, and I receive no referral fees.")
OLD_FB = ("Disclosure: I work at Westminster Place in Evanston. The guide is my own project, it has an optional way "
          "to request a tour there, and I get no referral fees.")
PS = "P.S. If you would rather I not write again, reply no."
def email(link, closing=OLD, sign="Joseph Gonzales", extra=""):
    return "Hello,\n\nA page." + extra + "\n\n" + link + "\n\n" + closing + "\n\n" + sign + "\n\n" + PS

fails = []
def expect(name, cond):
    print(('ok   ' if cond else 'FAIL ') + name)
    if not cond: fails.append(name)

G = "https://evanstonseniorcareguide.com/guides/illinois-pace-program/?ref=em-x"
# 1 general email: old line out, default in, no employment, signature gets the brand
t, ch = D.fix(email(G)); expect('general: passes after fix', D.check(t) == [])
expect('general: no employment', 'Westminster' not in t)
expect('general: default once', t.count(D.DEFAULT) == 1)
expect('general: ends with opt-out', t.endswith('reply no.'))
expect('general: brand under name', 'Joseph Gonzales\nEvanston Senior Care Guide\n' in t)
expect('general: message untouched', t.startswith("Hello,\n\nA page.\n\n" + G + "\n\n" + D.DEFAULT))
# 2 belongings guide is not a tour path
t, ch = D.fix(email("https://evanstonseniorcareguide.com/guides/parent-belongings-moving-assisted-living-evanston/?ref=em-x"))
expect('belongings guide: no employment', 'Westminster' not in t and D.check(t) == [])
# 3 tour paths keep the sentence with the tour clause
for u in ("https://evanstonseniorcareguide.com/?ref=em-x", "https://evanstonseniorcareguide.com/?ref=em-x#tour",
          "https://evanstonseniorcareguide.com/assisted-living-evanston/?ref=em-x",
          "https://evanstonseniorcareguide.com/guides/licensed-assisted-living-evanston-idph-list/?ref=em-x",
          "https://evanstonseniorcareguide.com/downloads/senior-living-tour-checklist.pdf?ref=em-x",
          "https://evanstonseniorcareguide.com/#assessment", "https://evanstonseniorcareguide.com"):
    t, ch = D.fix(email(u))
    expect('tour path keeps sentence: ' + u[35:], D.EMPLOY_TOUR in t and D.check(t) == [])
# 4 naming Westminster Place keeps the plain sentence
t, ch = D.fix(email(G, extra=" Westminster Place is one of four on the state's list."))
expect('names WP: plain employment sentence', D.EMPLOY in t and D.EMPLOY_TOUR not in t and D.check(t) == [])
# 5 the fix is idempotent and never eats the new sentence
t2, ch2 = D.fix(t); expect('idempotent', t2 == t)
# 6 new-style text with a needless employment sentence loses it
t = email(G, closing=D.DEFAULT + "\n\n" + D.EMPLOY, sign="Joseph Gonzales\nEvanston Senior Care Guide")
expect('needless employment flagged', any('without a reason' in p for p in D.check(t)))
t, ch = D.fix(t); expect('needless employment removed', 'Westminster' not in t and D.check(t) == [])
# 7 new-style text that needs it and lacks it gains it
t = email("https://evanstonseniorcareguide.com/?ref=a#tour", closing=D.DEFAULT, sign="Joseph Gonzales\nEvanston Senior Care Guide")
expect('missing employment flagged', any('required and missing' in p for p in D.check(t)))
t, ch = D.fix(t); expect('missing employment added', D.EMPLOY_TOUR in t and D.check(t) == [])
# 8 Facebook: question post, tag kept on its own line
fb = "A question for families.\n\nI keep a free checklist.\n\n" + OLD_FB + "\n#employed"
t, ch = D.fix(fb, 'fb')
expect('fb: default fb line, no employment', D.DEFAULT_FB in t and 'Westminster' not in t and D.check(t, 'fb') == [])
expect('fb: tag kept', t.endswith('\n#employed') and any('confirm' in c for c in ch))
fb2 = "Text.\n\n#employed " + OLD_FB
t, ch = D.fix(fb2, 'fb'); expect('fb: tag on the same line moved', t.endswith(D.DEFAULT_FB + '\n#employed'))
fb3 = "Here: https://evanstonseniorcareguide.com/?ref=fb-re-1208#tour\n\n" + OLD_FB
t, ch = D.fix(fb3, 'fb'); expect('fb: tour link keeps sentence', D.EMPLOY_TOUR in t and D.check(t, 'fb') == [])
# 9 form message: closes like an email (semicolon variant of the old line)
fm = email("https://evanstonseniorcareguide.com/guides/medicare-home-health-care/?ref=fm-x", closing=OLD.replace('Evanston. The', 'Evanston; the'))
t, ch = D.fix(fm, 'form'); expect('form: fixed', D.DEFAULT in t and 'Westminster' not in t and D.check(t, 'form') == [])
expect('form: closes like an email', t.endswith(D.DEFAULT + "\n\nJoseph Gonzales\nEvanston Senior Care Guide\n\n" + PS))
# 10 the check catches wording that suggests endorsement, and an altered default
bad = email(G, closing=D.DEFAULT + "\n\n" + D.EMPLOY, sign="Joseph Gonzales\nEvanston Senior Care Guide", extra=" We are an official partner of Westminster Place.")
expect('endorsement wording flagged', any('stands behind' in p for p in D.check(bad)))
alt = email(G, closing=D.DEFAULT.replace('currently receives', 'receives'), sign="Joseph Gonzales\nEvanston Senior Care Guide")
expect('altered default flagged', any('default line missing' in p for p in D.check(alt)))
old = email(G); expect('old text fails the check', len(D.check(old)) >= 3)
two = email(G, closing=OLD + "\n\n" + OLD); t, ch = D.fix(two); expect('two old lines: by hand', 'by hand' in ch[0] and t == two)
# 11 owner's adjustment of 7 Dec 2026: a general text does not name Westminster Place, not even to disclaim it
lone = email(G, closing=D.DEFAULT + " It is not a Westminster Place website and does not speak for Westminster Place.", sign="Joseph Gonzales\nEvanston Senior Care Guide")
expect('lone not-a-WP sentence flagged in a general text', any('only to say' in p for p in D.check(lone)))
t, ch = D.fix(lone); expect('lone not-a-WP sentence removed', 'Westminster' not in t and D.check(t) == [] and D.DEFAULT + "\n\nJoseph Gonzales" in t)
withtour = email("https://evanstonseniorcareguide.com/?ref=a#tour", closing=D.DEFAULT + "\n\n" + D.EMPLOY_TOUR, sign="Joseph Gonzales\nEvanston Senior Care Guide")
expect('employment sentence with its not-a-WP words still passes at a tour link', D.check(withtour) == [])
t, ch = D.fix(withtour); expect('and is left alone by fix', t == withtour)
print('FAILS:', fails)
sys.exit(1 if fails else 0)

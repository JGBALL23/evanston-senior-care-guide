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
# 12 the credibility line (owner's instruction of 9 Dec 2026; policy, section 9)
import difflib
import similarity_guard as S
expect('credibility: the guard and the checker hold the same sentences and links',
       S.CREDIBILITY_LINES == D.CREDIBILITY_LINES and S.CREDIBILITY_URLS == D.CREDIBILITY_URLS)
NEW_SIGN = "Joseph Gonzales\nEvanston Senior Care Guide"
plain = email(G, closing=D.DEFAULT, sign=NEW_SIGN)
expect('credibility: a text without the line passes when the line is optional or left out',
       D.check(plain) == [] and D.check(plain, 'email', False) == [])
expect('credibility: required and missing is flagged', any('required and missing' in p for p in D.check(plain, 'email', True)))
withc, ch = D.add_credibility(plain)
expect('credibility: added directly under the signature, link on the next line',
       (NEW_SIGN + "\n" + D.CRED + "\n" + D.CRED_URL + "\n\n" + PS) in withc and withc.count(D.CRED) == 1)
expect('credibility: the text with the line passes', D.check(withc, 'email', True) == [] and D.check(withc) == [])
expect('credibility: disclosure, signature and opt-out are where they were',
       withc.endswith('reply no.') and withc.index(D.DEFAULT) < withc.index("\nJoseph Gonzales") and withc.replace("\n" + D.CRED_BLOCK, "") == plain)
again, ch2 = D.add_credibility(withc)
expect('credibility: never added twice', again == withc and 'by hand' in ch2[0])
expect('credibility: flagged where the rule leaves it out', any('leaves it out' in p for p in D.check(withc, 'email', False)))
back, ch3 = D.remove_credibility(withc)
expect('credibility: removal gives the text back unchanged', back == plain and D.check(back, 'email', False) == [])
bad1 = withc.replace("Publicly cited by", "Endorsed by")
expect('credibility: an altered sentence is flagged', any('not the approved sentence' in p for p in D.check(bad1)))
bad2 = plain.replace("A page.", "A page. " + D.CRED)
expect('credibility: the sentence in the body is flagged', any('not the approved sentence' in p for p in D.check(bad2)))
bad3 = withc.replace("A page.", "A page. Representative Olickal's staff use it.")
expect('credibility: the office named a second time is flagged', any('named outside' in p for p in D.check(bad3)))
bad4 = withc.replace("A page.", "A page recommended by a state representative.")
expect('credibility: endorsement wording next to the line is flagged', any('endorsement by a public office' in p for p in D.check(bad4)))
bad5 = withc.replace(D.CRED_URL, "https://staterepkevinolickal.com/")
expect('credibility: another link is flagged', any('not the approved sentence' in p for p in D.check(bad5)))
bad6 = withc.replace("\n" + D.CRED_URL, "")
expect('credibility: the sentence without its link is flagged', any('not the approved sentence' in p for p in D.check(bad6)))
expect('credibility: never in a form message', any('first-contact emails only' in p for p in D.check(withc, 'form')))
expect('credibility: never in a post', any('first-contact emails only' in p for p in D.check("Text.\n\n" + D.DEFAULT_FB + "\n" + D.CRED, 'fb')))
wp = email("https://evanstonseniorcareguide.com/?ref=a#tour", closing=D.DEFAULT + "\n\n" + D.EMPLOY_TOUR, sign=NEW_SIGN)
wpc, _ = D.add_credibility(wp)
expect('credibility: never beside a tour link or the name Westminster Place', any('tour path' in p for p in D.check(wpc, 'email', True)) and D.check(wp, 'email', False) == [])
# the similarity guard takes the line out and nothing else
other = plain.replace("A page.", "Your pantry opens on Tuesdays; a sheet of public numbers may help the people in line.")
otherc, _ = D.add_credibility(other)
expect('guard: the line does not change what is compared', S.core(withc) == S.core(plain) and S.core(otherc) == S.core(other))
expect('guard: sentence and link on one line are taken out too',
       S.core(plain.replace(NEW_SIGN, NEW_SIGN + "\n" + D.CRED.rstrip(".") + ": " + D.CRED_URL)) == S.core(plain))
r0 = difflib.SequenceMatcher(None, S.core(plain), S.core(other), autojunk=False).ratio()
r1 = difflib.SequenceMatcher(None, S.core(withc), S.core(otherc), autojunk=False).ratio()
expect('guard: two emails are exactly as alike with the line as without it', r0 == r1)
expect('guard: the same body twice is still caught with the line', S.core(withc) == S.core(D.add_credibility(plain)[0]))
expect('guard: a sentence of the body that only resembles the line stays in',
       "cited by the office" in S.core(plain.replace("A page.", "A page that was cited by the office of a local library.")))
# replies (kind 'reply', ACQ-1573, 23 Dec 2026): every email rule except the P.S. opt-out and the credibility line
def reply(link, closing):
    return "Hello,\n\nThank you for writing back.\n\n" + link + "\n\n" + closing + "\n\nJoseph Gonzales\nEvanston Senior Care Guide"
rg = reply("https://evanstonseniorcareguide.com/guides/", D.DEFAULT)
expect('reply: a general reply passes without a P.S.', D.check(rg, 'reply') == [])
expect('reply: the same text as an email still asks for the opt-out', 'opt-out line is not last' in D.check(rg, 'email'))
rh = reply("https://evanstonseniorcareguide.com/", D.DEFAULT)
expect('reply: the home page link needs the employment sentence (the 23 Dec case)',
       any('employment sentence required' in p for p in D.check(rh, 'reply')))
expect('reply: with the tour-clause sentence it passes', D.check(reply("https://evanstonseniorcareguide.com/", D.DEFAULT + "\n\n" + D.EMPLOY_TOUR), 'reply') == [])
expect('reply: a P.S. opt-out is flagged', any('no P.S.' in p for p in D.check(rg + "\n\n" + PS, 'reply')))
expect('reply: the credibility line is flagged', any('first-contact emails only' in p for p in D.check(rg + "\n" + D.CRED + "\n" + D.CRED_URL, 'reply')))
expect('reply: the signature rule still holds', any('signature' in p for p in D.check(rg[:-len("\nEvanston Senior Care Guide")], 'reply')))
fx, _ = D.fix(rg[:-len("\nEvanston Senior Care Guide")], 'reply')
expect('reply: fix adds the guide name under the signature', D.check(fx, 'reply') == [])
print('FAILS:', fails)
sys.exit(1 if fails else 0)

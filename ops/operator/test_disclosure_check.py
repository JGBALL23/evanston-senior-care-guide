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
# 3 THE OWNER'S DIRECTION OF 26 DEC 2026 ("Stop unnecessarily publicizing where I work."). A prepared text is a
#   general text: it does not name his employer, carries no employment sentence and links no tour request.
#   3a the guide's own front door and the tour checklist are general links: the default line alone
for u in ("https://evanstonseniorcareguide.com/?ref=em-x", "https://evanstonseniorcareguide.com/#assessment", "https://evanstonseniorcareguide.com",
          "https://evanstonseniorcareguide.com/downloads/senior-living-tour-checklist.pdf?ref=em-x",
          "https://evanstonseniorcareguide.com/senior-living-evanston/?ref=em-x",
          # 28 Dec 2026: the request for help and the page of printed prices list every place under one rule
          "https://evanstonseniorcareguide.com/help/?ref=em-x", "https://evanstonseniorcareguide.com/senior-living-prices/?ref=em-x"):
    t, ch = D.fix(email(u))
    expect('general link, default line alone: ' + u[35:], 'Westminster' not in t and D.check(t) == [])
#   3b the tour request and the pages that offer the employer's tour: flagged, and NOT repaired by the sentence
for u in ("https://evanstonseniorcareguide.com/?ref=em-x#tour", "https://evanstonseniorcareguide.com/?ref=sheet-wtc&tour=form#plan-visit",
          "https://evanstonseniorcareguide.com/?tour=independent#plan-visit",
          "https://evanstonseniorcareguide.com/assisted-living-evanston/?ref=em-x",
          "https://evanstonseniorcareguide.com/guides/independent-living-evanston/?ref=em-x",
          "https://evanstonseniorcareguide.com/guides/licensed-assisted-living-evanston-idph-list/?ref=em-x"):
    t, ch = D.fix(email(u))
    expect('tour link is flagged in a general text: ' + u[35:], any('links its tour request' in p for p in D.check(t)))
    expect('and fix does not add the sentence: ' + u[35:], 'Westminster' not in t and any(c.startswith('BY HAND') for c in ch))
    expect('adding the sentence does not make it pass: ' + u[35:], D.check(t.replace(D.DEFAULT, D.DEFAULT + "\n\n" + D.EMPLOY_TOUR)) != [])
# 4 naming the employer in a general text is flagged; in a material text (a reply to someone who asks) the plain sentence stands
named = email(G, extra=" Westminster Place is one of four on the state's list.")
t, ch = D.fix(named)
expect('names the employer: flagged in a general text', any("names Westminster Place" in p for p in D.check(t)) and D.EMPLOY not in t)
t, ch = D.fix(named, material=True)
expect('names the employer: a material text carries the plain sentence', D.EMPLOY in t and D.EMPLOY_TOUR not in t and D.check(t, material=True) == [])
# 5 the fix is idempotent and never eats the sentence of a material text
t2, ch2 = D.fix(t, material=True); expect('idempotent', t2 == t)
# 6 an employment sentence in a general text is flagged and taken out
t = email(G, closing=D.DEFAULT + "\n\n" + D.EMPLOY, sign="Joseph Gonzales\nEvanston Senior Care Guide")
expect('employment sentence in a general text flagged', any('employment sentence in a general text' in p for p in D.check(t)))
t, ch = D.fix(t); expect('and removed', 'Westminster' not in t and D.check(t) == [])
# 7 a material text that lacks the sentence gains it; the same text as a general text never does
t0 = email("https://evanstonseniorcareguide.com/?ref=a#tour", closing=D.DEFAULT, sign="Joseph Gonzales\nEvanston Senior Care Guide")
expect('material: missing employment flagged', any('required and missing' in p for p in D.check(t0, material=True)))
t, ch = D.fix(t0, material=True); expect('material: missing employment added', D.EMPLOY_TOUR in t and D.check(t, material=True) == [])
t, ch = D.fix(t0); expect('general: never added', 'Westminster' not in t and D.check(t) != [])
# 8 Facebook: question post, tag kept on its own line
fb = "A question for families.\n\nI keep a free checklist.\n\n" + OLD_FB + "\n#employed"
t, ch = D.fix(fb, 'fb')
expect('fb: default fb line, no employment', D.DEFAULT_FB in t and 'Westminster' not in t)
expect('fb: the tag is left for a person to change, and said so', t.endswith('\n#employed') and any('confirm' in c and '#affiliated' in c for c in ch))
expect('fb: #employed in a general post is flagged', any('#affiliated' in p for p in D.check(t, 'fb')))
expect('fb: with #affiliated it passes', D.check(t.replace('#employed', '#affiliated'), 'fb') == [])
fb2 = "Text.\n\n#employed " + OLD_FB
t, ch = D.fix(fb2, 'fb'); expect('fb: tag on the same line moved', t.endswith(D.DEFAULT_FB + '\n#employed'))
fb3 = "Here: https://evanstonseniorcareguide.com/?ref=fb-re-1208#tour\n\n" + OLD_FB
t, ch = D.fix(fb3, 'fb'); expect('fb: a tour link in a general post is flagged, the sentence not added', 'Westminster' not in t and any('links its tour request' in p for p in D.check(t, 'fb')))
t, ch = D.fix(fb3, 'fb', material=True); expect('fb: a material reply keeps the sentence', D.EMPLOY_TOUR in t and D.check(t, 'fb', None, True) == [])
# a verification request may link the page its line stands on, and only that page
IL = "/guides/independent-living-evanston/"
vr = email("https://evanstonseniorcareguide.com" + IL + "?ref=fm-x", closing=D.DEFAULT, sign="Joseph Gonzales\nEvanston Senior Care Guide")
expect('a general text that links a page with a tour request is flagged', D.check(vr, 'form') != [])
expect('a verification request about a line on that page may link it', D.check(vr, 'form', None, False, IL) == [])
expect('but not the tour request on it', D.check(vr.replace("?ref=fm-x", "?tour=independent#plan-visit"), 'form', None, False, IL) != [])
expect('and not another such page', D.check(vr.replace(IL, "/assisted-living-evanston/"), 'form', None, False, IL) != [])
expect('and a text that names the community is still flagged', D.check(vr.replace("https://", "Westminster Place: https://", 1), 'form', None, False, IL) != [])
fb4 = "A free one-page checklist to print.\n\n#affiliated " + D.DEFAULT_FB + "\n\nhttps://evanstonseniorcareguide.com/downloads/senior-living-tour-checklist.pdf?ref=hol-lf-1227-chk"
expect('fb: a checklist post with the default line and #affiliated passes', D.check(fb4, 'fb') == [])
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
expect('employment sentence with its not-a-WP words passes in a material text', D.check(withtour, material=True) == [])
expect('and the same text fails as a general text', len(D.check(withtour)) >= 2)
t, ch = D.fix(withtour, material=True); expect('and is left alone by fix', t == withtour)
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
expect('credibility: never beside a tour link or the name Westminster Place', any('tour path' in p for p in D.check(wpc, 'email', True, True)) and D.check(wp, 'email', False, True) == [])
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
expect('reply: the home page link is a general link since 26 Dec 2026: the default line alone', D.check(rh, 'reply') == [])
expect('reply: an answer to someone who asks who runs the guide carries the sentence (material)',
       D.check(reply("https://evanstonseniorcareguide.com/", D.DEFAULT + "\n\n" + D.EMPLOY), 'reply', None, True) == []
       and any('required and missing' in p for p in D.check(rh, 'reply', None, True)))
expect('reply: a P.S. opt-out is flagged', any('no P.S.' in p for p in D.check(rg + "\n\n" + PS, 'reply')))
expect('reply: the credibility line is flagged', any('first-contact emails only' in p for p in D.check(rg + "\n" + D.CRED + "\n" + D.CRED_URL, 'reply')))
expect('reply: the signature rule still holds', any('signature' in p for p in D.check(rg[:-len("\nEvanston Senior Care Guide")], 'reply')))
fx, _ = D.fix(rg[:-len("\nEvanston Senior Care Guide")], 'reply')
expect('reply: fix adds the guide name under the signature', D.check(fx, 'reply') == [])
# kind 'page' (31 Dec 2026): a post or caption of the guide's own Facebook Page
pg = "What a month of assisted living costs in Evanston, from the prices each place prints.\n\nhttps://evanstonseniorcareguide.com/senior-living-evanston/?ref=pg-1231\n\n" + D.DEFAULT
expect('page: a caption ending with the standard default line passes', D.check(pg, 'page') == [])
expect('page: without the line it fails', any('default line missing' in p for p in D.check(pg.replace(D.DEFAULT, ''), 'page')))
expect('page: the line twice fails', any('twice' in p for p in D.check(pg + "\n\n" + D.DEFAULT, 'page')))
pt = pg.replace("/senior-living-evanston/?ref=pg-1231", "/?ref=pg-1231#tour")
expect('page: a link to the tour request fails', any('links its tour request' in p for p in D.check(pt, 'page')))
pf = pg.replace(D.DEFAULT, D.DEFAULT_FB)
expect('page: the first-person form fails', any('first-person' in p for p in D.check(pf, 'page')))
expect('page: a signature fails', any('signature' in p for p in D.check(pg + "\n\nJoseph Gonzales", 'page')))
expect('page: a P.S. opt-out fails', any('opt-out' in p for p in D.check(pg + "\n\n" + PS, 'page')))
expect('page: the credibility line fails', any('first-contact emails only' in p for p in D.check(pg + "\n" + D.CRED, 'page')))
expect('page: the same caption as a group post still asks for the first-person form', any('default line missing' in p for p in D.check(pg, 'fb')))
# POINT 11 (31 Dec 2026): an ordinary text does not lead to the disclosure
S = "https://evanstonseniorcareguide.com/sourcing/?ref=an-x"
def reply(body): return "Hello,\n\n" + body + "\n\n" + D.DEFAULT + "\n\nJoseph Gonzales\nEvanston Senior Care Guide"
expect('11: reply linking the sourcing page fails', any('links the sourcing page' in x for x in D.check(reply(S), 'reply')))
expect('11: a #disclosure link fails', any('links the sourcing page' in x for x in D.check(reply("https://evanstonseniorcareguide.com/help/#disclosure"), 'reply')))
expect('11: announcing the disclosure fails', any('points to the disclosure' in x for x in D.check(reply("How it is checked, with the guide's disclosure."), 'reply')))
expect('11: asked how the guides are made, the link passes', D.check(reply(S), 'reply', asked=True) == [])
expect('11: asked who runs the guide, the plain sentence and the link pass', D.check(reply(D.EMPLOY + "\n\n" + S), 'reply', material=True) == [])
expect('11: an ordinary reply passes', D.check(reply("https://evanstonseniorcareguide.com/guides/?ref=an-x"), 'reply') == [])
print('FAILS:', fails)
sys.exit(1 if fails else 0)

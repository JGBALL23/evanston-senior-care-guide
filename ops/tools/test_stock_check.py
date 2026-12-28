#!/usr/bin/env python3
"""Tests of community_problems and held_kind in stock_check.py: what a message to a senior living community must be before
it is ready, and the kinds of recipient on hold.
Run: python3 -I -B ops/tools/test_stock_check.py"""
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


S = load('stock_check', os.path.join(HERE, 'stock_check.py'))
D = load('disclosure_check', os.path.join(ROOT, 'ops', 'operator', 'disclosure_check.py'))
ON = '/guides/licensed-assisted-living-evanston-idph-list/'
TEXT = '\n\n'.join([
    'Hello,', 'One page of a free guide lists what the State\'s record shows for each licensed place in town. For Example House it says:',
    '"1 Example Street. License expires: January 1, 2030."', 'Is that right today?', 'https://evanstonseniorcareguide.com' + ON + '?ref=test',
    D.EMPLOY + '\n' + D.DEFAULT, 'Joseph Gonzales\nEvanston Senior Care Guide', 'P.S. If you would rather I not write again, reply no.'])
ITEM = {'type': 'email_draft', 'version': 'verify', 'credibility_rule': 'resource verification request', 'class': 'senior living community',
        'org': 'Example House', 'send_to': 'info@example.org', 'send_to_page': 'https://example.org/contact', 'line_on': ON, 'material': True, 'released_row': 'recEXAMPLE0000000'}
PLAIN = TEXT.replace(D.EMPLOY + '\n', '')
fails = 0


def t(name, want_ok, item, text):
    global fails
    got = S.community_problems(item, text, D); ok = (not got) == want_ok
    fails += not ok
    print(('ok   ' if ok else 'FAIL ') + name + ('' if ok else ': ' + repr(got)))


t('a released check with the sentence on his work passes', True, ITEM, TEXT)
t('a released check without that sentence passes too', True, dict(ITEM, material=False), PLAIN)
t('nothing goes out before its words are released', False, {k: v for k, v in ITEM.items() if k != 'released_row'}, TEXT)
t('a yes that names no row is not a release', False, dict(ITEM, released_row='yes'), TEXT)
t('any other kind of message stays on hold', False, dict(ITEM, credibility_rule='first contact'), TEXT)
t('a follow-up that is not a verify version stays on hold', False, dict(ITEM, version='D'), TEXT)
t('marked material but without the sentence it fails', False, ITEM, PLAIN)
t('with the sentence but not marked material it fails', False, dict(ITEM, material=False), TEXT)
t('without the page that prints the address it fails', False, {k: v for k, v in ITEM.items() if k != 'send_to_page'}, TEXT)
t('without the page of the line it fails', False, {k: v for k, v in ITEM.items() if k != 'line_on'}, TEXT)
t('a contact form is not a route', False, dict(ITEM, type='form_message'), TEXT)
t('the own workplace is never written to', False, dict(ITEM, org='Westminster Place'), TEXT)
t('a text that was not found fails', False, ITEM, None)
for w in ('We could refer families to you.', 'Is there a referral fee?', 'We would like to partner with you.', 'Do you have a vacancy?',
          'May I book a tour?', 'We charge nothing for leads.'):
    t('commercial words fail: ' + w, False, ITEM, TEXT.replace('Is that right today?', 'Is that right today? ' + w))
KINDS = [{'match': 'hospital|rehab', 'row': 'recEXAMPLE0000000'}]


def k(name, want_held, item):
    global fails
    ok = bool(S.held_kind(item, KINDS)) == want_held; fails += not ok; print(('ok   ' if ok else 'FAIL ') + name)


k('a hospital is held', True, {'org': 'Example Hospital', 'class': 'verify-our-line'})
k('a rehabilitation provider is held by its class', True, {'org': 'Example House', 'class': 'rehabilitation provider'})
k('a library is not', False, {'org': 'Example Public Library', 'class': 'verify-our-line'})
k('an item released by a row goes', False, {'org': 'Example Hospital', 'released_row': 'recEXAMPLE0000000'})
real = json.load(open(os.path.join(ROOT, 'ops', 'growth.json'), encoding='utf-8')).get('held_kinds') or []
ok = all(set(x) == {'match', 'row'} and x['row'].startswith('rec') and re.compile(x['match']) for x in real)
fails += not ok; print(('ok   ' if ok else 'FAIL ') + 'the held kinds in growth.json are well formed (%d)' % len(real))
print('failures:', fails)
sys.exit(1 if fails else 0)

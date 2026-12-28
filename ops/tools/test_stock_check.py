#!/usr/bin/env python3
"""Tests of community_problems in stock_check.py: what a message to a senior living community must be before it is ready.
Run: python3 -I -B ops/tools/test_stock_check.py"""
import importlib.util
import os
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
        'org': 'Example House', 'send_to': 'info@example.org', 'send_to_page': 'https://example.org/contact', 'line_on': ON, 'material': True}
fails = 0


def t(name, want_ok, item, text):
    global fails
    got = S.community_problems(item, text, D); ok = (not got) == want_ok
    fails += not ok
    print(('ok   ' if ok else 'FAIL ') + name + ('' if ok else ': ' + repr(got)))


t('a plain check of a public-record line passes', True, ITEM, TEXT)
t('any other kind of message stays on hold', False, dict(ITEM, credibility_rule='first contact'), TEXT)
t('a follow-up that is not a verify version stays on hold', False, dict(ITEM, version='D'), TEXT)
t('without the disclosure it fails', False, ITEM, TEXT.replace(D.EMPLOY + '\n', ''))
t('without the material mark it fails', False, {k: v for k, v in ITEM.items() if k != 'material'}, TEXT)
t('without the page that prints the address it fails', False, {k: v for k, v in ITEM.items() if k != 'send_to_page'}, TEXT)
t('without the page of the line it fails', False, {k: v for k, v in ITEM.items() if k != 'line_on'}, TEXT)
t('a contact form is not a route', False, dict(ITEM, type='form_message'), TEXT)
t('the own workplace is never written to', False, dict(ITEM, org='Westminster Place'), TEXT)
t('a text that was not found fails', False, ITEM, None)
for w in ('We could refer families to you.', 'Is there a referral fee?', 'We would like to partner with you.', 'Do you have a vacancy?',
          'May I book a tour?', 'We charge nothing for leads.'):
    t('commercial words fail: ' + w, False, ITEM, TEXT.replace('Is that right today?', 'Is that right today? ' + w))
print('failures:', fails)
sys.exit(1 if fails else 0)

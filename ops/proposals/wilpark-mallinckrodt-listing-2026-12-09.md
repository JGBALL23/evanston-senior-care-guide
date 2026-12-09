# Wilmette Park District, Mallinckrodt Center: listing on the lonely-parent guide (ACQ-798)

Prepared 9 Dec 2026 by the ESCG worker (session cse_014eaiSdHjkfsxHCuFdW1G84). Nothing here has been sent or merged.

## Why
The verify email em-1209w07 (sent 9 Dec 15:40Z) asked the park district whether this sentence is right and may be listed. A person at the park district answered at 16:25Z: "Looks good." (reply hashed in ops/cloud.json). The proposal rule was: the sentence goes on the page only after a yes or a fix. This is the yes.

## Source, re-read 9 Dec 2026 (curl, 200)
https://wilmettepark.org/mallinckrodt-center/mallinckrodt-membership/
- "Special membership for age 50 & up! Members enjoy discounts on all Mallinckrodt programs, trips & events; FREE Mallinckrodt library & fitness room access; FREE members-only programs/events; plus FREE drop-in members-only programs"
- "2026 Membership Fee: $51"
- "FREE Drop-In Groups for Mallinckrodt Members: Humanities Discussion Group – Wednesdays, 10 am-Noon (Meets in person and virtually) Canasta Games Group – Wednesdays, 10 am-Noon Mah Jongg Games Group – Fridays, 10 am-Noon"
- Page header: Mallinckrodt Center, 1041A Ridge Rd, Wilmette; "MAIN OFFICE PHONE (847) 256-9623"

## What blocks it (one step for the supervising session)
check-guides.js accepts an organisation's own site only through OWN_SERVICE_SOURCES, which the supervising session opens per guide (as #203 and #219 did). The worker does not edit gates. Needed entry:

    // Wilmette Park District: its own Mallinckrodt Center 50+ membership and
    // drop-in groups (what they are, what they cost, how to reach it), never
    // anything else. Partner said yes to the listing on 9 Dec 2026 (em-1209w07).
    "parent-living-alone-lonely-illinois": ["wilmettepark.org/mallinckrodt-center/"],

## The change, once the host is open (worker task ACQ-798 does it)
build-guides.py, SRC:

    "wilpark_mallinckrodt": ('Wilmette Park District — Mallinckrodt Membership (for 50 & up)',
                             'https://wilmettepark.org/mallinckrodt-center/mallinckrodt-membership/'),

Guide parent-living-alone-lonely-illinois: add "wilpark_mallinckrodt" to its sources and, in "Meals in company, and meals at home", a new paragraph after the first:

    <p>Near Evanston, the Wilmette Park District's Mallinckrodt Center has a
    membership for adults 50 and over ($51 for 2026) that includes free
    drop-in groups: humanities discussion and canasta on Wednesdays, and mah
    jongg on Fridays, each 10 a.m. to noon; the park district says the
    humanities group meets in person and virtually. The center is at 1041A
    Ridge Road in Wilmette; call (847) 256-9623.</p>

The guide's reviewed date stays; "listed" is set if the build would move the library date (LIBRARY DATE rule). Then the build, every suite, quotecheck, and an independent reader before the PR enters a package.

## Reply text for the operator (send only after the page is live)
Subject: Re: Mallinckrodt drop-in groups: may we list them?

Thank you. The drop-in groups are now listed on our page for a parent who lives alone and is lonely:
https://evanstonseniorcareguide.com/guides/parent-living-alone-lonely-illinois/?ref=em-1209w07r

If anything changes in 2027 (the fee or the days), a one-line reply is enough and I will update it.

Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.

Joseph Gonzales
Evanston Senior Care Guide

P.S. If you would rather I not write again, reply no.

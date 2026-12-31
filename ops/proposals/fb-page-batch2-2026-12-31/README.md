# Batch 2 for the guide's Facebook Page (31 Dec 2026)

Prepared by the ESCG worker, session cse_014eaiSdq4R73u4TE7JhcJZg, task ACQ-2089, in the look of ../fb-page-system-2026-12-31/ (its README's rules hold for every card here). NOTHING HERE IS POSTED BY THE WORKER: only the operator posts on the Page, after reading the source pages again on the day.

## What is here

| post | files | caption | source pages (read 31 Dec 2026) |
|---|---|---|---|
| Short video, 15 s, 1080x1920, 30 fps, H.264, no audio track, text on screen only | reel.mp4; frames in video-frames/ | captions/reel.txt (batch 1's reel caption, its first sentence corrected) | /senior-living-prices/ (summary, prices read 28 Dec 2026) |
| Carousel, 6 slides, 1080x1350: what the State licenses, and what is not on that list | png/List-1.png to List-6.png | captions/list.txt | /senior-living-prices/ ("Which places are on this page"), /senior-living-evanston/, /guides/illinois-assisted-living-rate-increase/ ("Who these rules cover"), /help/ |
| Story card: a new care level and a higher rate | png/Story-rate.png | captions/story-rate.txt | /guides/illinois-assisted-living-rate-increase/ |
| Story card: the hospital says your parent is ready, home isn't safe | png/Story-discharge.png | captions/story-discharge.txt | /guides/hospital-discharge-not-safe-to-go-home/ |

The video is batch 1's Reel cards 2 to 5 and a corrected card 1 (see below), 3 s each, with plain moves: each card fades in and out, and the numeral on cards 2 and 3 counts up (1 to 8, 1 to 9, 0.12 s a step) before it holds.

Every caption passes `python3 ops/operator/disclosure_check.py check --kind page`. No community is named; no tour link; nothing is ranked. The story cards tell a situation in the second person; no person, quote or result is invented.

## Make it again

    npm i @fontsource/playfair-display @fontsource/dm-sans playwright
    FBPAGE_FONTS=node_modules/@fontsource FBPAGE_MARK=<favicon-512.png from main> FBPAGE_OUT=out2 python3 gen2.py
    node ../fb-page-system-2026-12-31/render.cjs out2/jobs.json

gen2.py is batch 1's gen.py with the batch 2 cards added after its cards (batch 1's cards are used only for the video frames). render.cjs prints CHECK for the count-up frames: the large numeral's own glyph box, as batch 1's README says; look at the picture. The video, from out2/png:

    mk(){ ffmpeg -y -loop 1 -t 3 -i $1 -vf "fade=t=in:st=0:d=0.3,fade=t=out:st=2.7:d=0.3,format=yuv420p" -r 30 -c:v libx264 -pix_fmt yuv420p -an $2; }
    mk V-Reel-1.png seg1.mp4; mk V-Reel-4.png seg4.mp4; mk V-Reel-5.png seg5.mp4
    # seg2 / seg3: concat list of V-Reel-2-1..8 (V-Reel-3-1..9) at 0.12 s each, the last held to 3 s, fade in 0.2 s, out 0.3 s
    printf "file 'seg%s.mp4'\n" 1 2 3 4 5 > segs.txt; ffmpeg -f concat -safe 0 -i segs.txt -c copy reel.mp4

## For the operator, on the day of posting

Read the price page's summary again (the video's figures) and the two guides behind the story cards. If a figure has changed, do not post that card; the next session makes it again with the new figure.

## A correction that also concerns batch 1

The independent reader (31 Dec 2026) found that "19 places. 17 towns." (batch 1's Reel-1 and its reel caption "19 websites, 17 towns") does not match the live pages: 19 is the number of places with an assisted living line on the price page, and separately of those with a memory care line; /help/ says the list today is 23 places in 10 of the 17 towns. Batch 2's video frame 1 and its caption say "23 licensed places, 10 towns". Batch 1's Reel-1, its reel caption and the footer of Prices-1 ("19 places in 17 towns") carry the old figure: do not post those three as they stand; use this batch's frame and caption instead.

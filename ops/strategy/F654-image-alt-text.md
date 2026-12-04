# F654: images and alt text on live pages (4 Dec 2026)

Read: every built page on main (_dist, 72 HTML files at 8bf3790), every <img> and inline <svg>.

- One image type on the site: the brand logo (/favicon-180.png, 34 px) in the header of 71 pages, with alt="" beside the visible site name. WCAG treats an image next to text that says the same thing as decorative, and an empty alt is the right markup; Google's image guidance does not apply to a 34 px logo nobody searches for.
- 15 inline SVGs: the home page's category icons sit inside spans marked aria-hidden="true"; the rest carry aria-hidden or role="img" themselves.
- 0 images without an alt attribute.

Result: holds. Nothing to fix; no image on the site is content a family needs described. Not re-checked unless a page adds photographs or charts.

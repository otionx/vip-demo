# Tests

Code tests (no browser):

    node tests/parser.test.js

Reads the area parser and the unit conversion straight out of `index.html` and checks joined and split
labels, "SQ" alone, a missing unit, labels that disagree, conversion both ways and repeated imports.

Browser tests (headless Chromium, real text reading in the browser):

    pip install playwright pillow && playwright install chromium
    python3 tests/browser_test.py            # all
    python3 tests/browser_test.py layout     # layout import, review and booking price
    python3 tests/browser_test.py gate       # unverified sizes cannot be held or booked; projects with nothing to book
    python3 tests/browser_test.py legacy17   # unverified plot 17 at 900 sq.yd: Edit details cannot unlock it, Confirm area can
    python3 tests/browser_test.py bell       # bell links to a simulated joining request and a plot block; Reminders layout
    python3 tests/browser_test.py smoke      # every screen still renders

The script serves the repository on a local port, draws three synthetic layout drawings with
`make_layouts.py` (plot 17 printed as "100 SY" in one and "900 SFT" in the other; in the third no size has a unit) and prints one
PASS or FAIL line per check. If the text reader cannot run it says so and the layout checks are not evidence.

Syntax check of the page script:

    python3 -c "s=open('index.html').read();open('/tmp/app.js','w').write(s[s.rindex('<script>')+8:s.rindex('</script>')])" && node --check /tmp/app.js

360° studio (headless Chrome at /usr/bin/google-chrome, needs WebGL, which it provides in software):

    python3 tests/tour_test.py

Opens the studio and checks the viewer, placing and moving items of each kind, X, Y and Z, styles, animations, the guided tour, the plot finder, publishing and the full-window live view, and that the walk-through is still there after the page is reopened.

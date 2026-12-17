# Changelog

Every update to this demo is listed here with its version number.
The current version is also shown at the bottom of every screen.

## Version 7.5 - 17 Dec 2026
Layout drawing: plot sizes and prices
- Fixed: a size printed in square feet on a drawing was saved as if it were square yards (and the other way round), so the plot price and extra charges came out nine times too high or too low. The app now keeps what was printed (the text, the number and the unit) and converts it to the project's unit once, using 1 sq.yd = 9 sq.ft. In a square-yard project, a plot printed as "100 SY" and the same plot printed as "900 SFT" both save as 100 sq.yd.
- Units recognised: SY, SYD, SQ.YD, SQ YD, SQ.YDS, SQ YARDS, S.Y, GAJ for square yards; SFT, SQFT, SQ.FT, SQ FT, SQ FEET, S.F, SF for square feet. The number and unit can be joined ("100SY") or separate ("900 SFT"). "SQ" by itself is not treated as a unit.
- A size with no unit, with "SQ" alone, with two labels that disagree, with no size printed, or that does not fit the drawn size of the plot now waits for a person to confirm the value and the unit. Until then a new plot is not created, priced or bookable, and an existing plot keeps its area and price. The estimated size is shown only as a rough guide in words. It is never filled into the size field, and there is no button that accepts estimates.
- Each plot waiting for review is confirmed on its own: the reviewer selects it, enters the verified size and unit, and presses Confirm. There is no bulk confirm and no "same size for all".
- A plot whose area is not verified cannot be blocked or booked from anywhere: the plot details, the booking form (it is left out of the unit list), the associate app, or a direct booking. Its saved area and price stay as they were. Confirming one plot unlocks only that plot.
- Booking form: a project with nothing that can be booked shows "No bookable plots" with a button to that project's layout review, both when a new booking is opened for it and when the project is switched inside the form. It no longer crashes, keeps a plot from the previous project, or allows the booking to be submitted. The normal form returns as soon as a project with an eligible plot is chosen or a plot is verified.
- Check the reading shows, for each plot, the size on the drawing and the size it was saved as, with the base price and extra charges, a list of the sizes waiting for review, and a table of every size read.
- Blocked, booked, sold, registered and mortgage plots are not changed by a drawing: not the area, the facing or the price.
- Reading the same drawing again gives the same result. It no longer removes and re-creates plots.
- Plots that an older version added from a drawing have no record of the unit. They are marked "Area not verified" in the plot details, their areas, bookings and receipts are not changed, and a new block or booking waits until the area is confirmed with Confirm area.
- Plot layout, plot details: a new Confirm area action is the only place, apart from the layout review, where a plot's area is set or verified. It starts empty, needs both the size and the unit, shows the saved area, base price and extra charges before saving, and unlocks only that plot. It is offered only for an available plot that is not blocked.
- Plot layout, Edit details: now changes Facing and Block only. The area field is removed. Saving it does not change the area, the recorded source, or the not-verified mark, and it does not change the price of a plot that is not verified, blocked, booked, sold, registered or under mortgage. For a verified, available plot the extra charge still follows the facing, as before.

Join VIP: sample only on this public demo
- The joining form shows "Demo only. Use sample information. Nothing is sent to VIP." before starting and on every step.
- "Start sample application" walks through the six steps with details made up by the app and placeholder pictures. The fields and uploads for Aadhaar, PAN, bank, nominee, photo and documents are removed, so nothing personal can be typed or uploaded.
- The end screen reads "Sample application completed. Nothing was sent to VIP." The entry in Joining requests and the WhatsApp log lines for it are labelled Simulated. No message is sent or opened.
- Office app, Joining requests: the reason for sending back or rejecting is chosen from a list instead of typed.
- Saved data: for joining applications the browser now keeps only the application number, which sample it is, and its status, handler and history codes. Joining applications saved by older versions are rebuilt as samples when the app opens: the typed name, mobile, Aadhaar, PAN, bank, nominee, typed reason and the WhatsApp log lines for them are removed, and an associate that was created by approving one is renamed to the sample. Other saved data is not touched.
- Brought up to date with Versions 7.3 and 7.4 (bell panel and Reminders layout, unchanged). A joining request in the bell and in Reminders is labelled as a simulated sample.

Tests
- `tests/` is new: `parser.test.js` (code tests) and `browser_test.py` (browser tests with real text reading on drawings made by `make_layouts.py`). See `tests/README.md`.
## Version 7.4 - 17 Dec 2026
- Office web app, Reminders, To do tab: the two lists now sit side by side in two columns instead of one below the other. "Needs action now" is on the left and "Coming up this week" is on the right, so both are visible without scrolling. Each line shows the detail first and its action buttons underneath.
- On a tablet or phone the two columns stack one below the other.

## Version 7.3 - 17 Dec 2026
(The layout area and Join VIP changes that were being prepared as Version 7.2 are released as Version 7.5.)
- Office web app, bell: clicking the bell no longer jumps to the Reminders screen. It opens a Notifications panel under the bell, listing what needs attention, most urgent first: overdue instalments, cheques to deposit, plot blocks about to end, missed follow-ups, site visits not confirmed, new joining requests, registration deadlines and birthdays.
- Each notification opens the place where it is dealt with: a payment opens that line in Reminders, a block opens the plot in the layout, a joining request opens that request. The red number on the bell now counts only new notifications and clears once they have been seen. "Mark all as read", "Open Reminders" and "Announcements" are in the panel. It closes with a click outside or the Esc key.
- The bell in the top bar is shown only in the Office web app. The associate app keeps its own bell.
- Reminders screen, rearranged: five summary tiles at the top (overdue payments, due in 7 days, cheques to deposit, blocks ending in 24 hours, follow-ups missed), then one tab per kind of reminder instead of six cramped tables side by side: To do, Payments, Cheques, Registrations, Plot blocks, Follow-ups and visits, Birthdays. Each tab shows one full-width table.
- To do tab: one list of everything that needs action, split into "Needs action now" and "Coming up this week", with the action buttons on each line: Collect payment (opens the client receipt with the client, instalment and amount filled in), Send reminder (queues the WhatsApp reminder to the customer and the associate and marks the line "Reminder sent today"), Call, Open plot, Remind the associate, Review, Cleared / Bounced.
- Registrations are sorted by the nearest deadline and show the time left. Follow-ups show missed ones first.

## Version 7.1 - 17 Dec 2026
- Follow-up alarm, 5 minutes before the time: the pop-up now appears over whatever screen of the app is open, checks again every time the app is opened or brought back to the front, rings three times, and flashes the browser tab title until it is answered.
- If the follow-up time passed while the app was in the background, the pop-up appears as soon as the app is opened again ("Follow-up was due at 11:07"), for up to an hour afterwards.
- Screen notification: once the associate allows alerts, the alarm also shows as a notification on the phone or computer screen when the app is in the background. The app asks for this the first time a follow-up is saved, and there is a "Turn on screen alerts" button on the Leads screen. A small helper file (`sw.js`) is added for this.

## Version 7.0 - 17 Dec 2026
- Directors and associates app: a separate round **Social** button beside the bottom menu, with a count of new items. It opens all the social media content posted by the office: Posts, Reels and YouTube videos, with filters and a reels strip at the top.
- Sharing: each item has Share, WhatsApp and Copy buttons. On a phone, Share opens the phone's own share list (WhatsApp chats and groups, WhatsApp Status, Facebook, Instagram and others) with the picture and caption. Where that is not available, a share sheet offers WhatsApp chats and groups, WhatsApp Status, Facebook, Instagram and Copy caption.
- The associate's name and mobile number are added to the end of every shared caption, so enquiries come back to that associate.
- Office web app: Home > Social media, to post a Post, Reel or YouTube video with title, caption, link, picture and project. Posting also sends an update to directors and associates. The list shows how many times each item was shared and by whom.
- Posted content and share counts are saved with the rest of the data.

## Version 6.4 - 17 Dec 2026
- Directors and associates app, Goa bonanza banner: the title, the date line and the plane are no longer part of the picture. They were removed from the artwork (`bonanza-goa-bg.jpg` is the cleaned picture) and redrawn as live, animated elements.
- Title: "Win a Goa trip for two" comes in word by word, and a light sweep passes through the lime words every few seconds.
- Date line: "Book 5 units by 31 Dec 2026 · 17 days left" fades in after the title. It is now live text, so the days left count down by themselves, and that part pulses gently.
- Plane: it flies along a curved path above the title, drawing its dotted trail behind it, then fades and repeats.
- With reduce-motion on, the text and plane are shown still.

## Version 6.3 - 17 Dec 2026
- Directors and associates app, Goa bonanza banner: the wave animation is rebuilt. The whole sea now moves, from the horizon down to the shore and behind the people, instead of only part of it. The water shifts in thin horizontal bands that are out of step with each other (more movement near the shore, less near the horizon), and soft light bands roll in toward the beach. The drawn foam lines are removed.
- A mask picture (`bonanza-goa-sea.png`) marks exactly which part of the banner is water, so the people, island, loungers and text stay still.

## Version 6.2 - 17 Dec 2026
- Directors and associates app, Goa bonanza banner: the sea in the background now moves. The water ripples gently and two thin foam lines drift across the waves. The effect is limited to the sea area, so the people, the island and the text stay still. It switches off when the phone is set to reduce motion.

## Version 6.1 - 17 Dec 2026
- Directors and associates app, bonanza hero: the Year-end Bonanza now uses the supplied Goa banner artwork (`bonanza-goa.jpg`), blended into the top section, with the live progress bar, "0 of 5 done" line and "See my progress" button under it.
- Minimal animations on the banner: a very slow zoom, twinkling string lights, a soft glow on the sunset, an occasional light sweep across the picture, the progress bar filling on load and a gentle pulse on the button. All of them switch off when the phone is set to reduce motion.
- Office web app, Announcements > Bonanza: a banner image can be uploaded when starting a bonanza. Bonanzas without a banner keep the trophy design.

## Version 6.0 - 17 Dec 2026
Directors and associates app, scrolling and transitions rebuilt after the reference video:
- Collapsing top: the name, bell and profile row scrolls away with the page. The search bar and the icon tabs stay pinned at the top.
- Colour transition: the pinned area keeps the hero colour while the hero is behind it, then changes smoothly to the light page colour once the page has scrolled past the hero, with dark icons and a soft shadow.
- Themed tabs: All, Calls, Visits, Payments and New each change the whole top section. The colour shifts smoothly (navy, deep green, blue, indigo, teal) and the hero shows that tab's own headline and button, for example "2 calls to make" with "Start calling".
- Loading shimmer: switching a tab shows placeholder cards for a moment, then the cards fade in.
- "Back to top" button appears after scrolling down.
- Other screens: on Leads the search bar and add button stay pinned; on Projects the project picker stays pinned; on My team, Notifications, Profile and a lead's page a slim white title bar appears when scrolled. The large title scrolls away on all of them.

## Version 5.6 - 17 Dec 2026
- Directors and associates app, home screen: the bar that appears at the top while scrolling is now solid white, with a thin line and a light shadow under it, instead of a see-through shade. Nothing shows through it.

## Version 5.5 - 17 Dec 2026
- Directors and associates app, home screen: the top shade that appears while scrolling is now frosted glass in the page's own colour, instead of a lime or dark blue band. The content behind it is blurred and it fades out at the bottom, so it matches whatever is underneath, in light and dark theme. The name is in the normal text colour, the bell is a white circle and the profile button is lime.

## Version 5.4 - 17 Dec 2026
- Directors and associates app, home screen: the fading shade at the top while scrolling is now dark blue (VIP navy) instead of lime, to match the rest of the app. The name is white, the bell is a translucent circle and the profile button is lime.

## Version 5.3 - 17 Dec 2026
- Directors and associates app, home screen: the green bar that appears while scrolling is no longer a solid band with a hard edge. It is now a soft lime shade that is full at the top and fades away into the page, so the content shows through underneath.

## Version 5.2 - 17 Dec 2026
- Directors and associates app, home screen: the slim bar that appears at the top while scrolling is now the VIP lime green instead of dark blue, with the name in navy, a white bell button and a navy profile button.

## Version 5.1 - 16 Dec 2026
- Directors and associates app, home screen top: Version 5.0 is undone and the Version 4.9 behaviour is restored. The large header scrolls away with the hero, and a slim dark blue bar with the name, bell and profile buttons slides in at the top while scrolling.

## Version 5.0 - 16 Dec 2026
- Directors and associates app, home screen top: it now behaves like the other screens. The title area (small "VIP Associate" label, the name in large bold text, ID and date, bell and profile buttons) stays in place, and when the page is scrolled it fades softly into the content instead of ending in a hard edge. The slim bar from Version 4.9 is removed.

## Version 4.9 - 16 Dec 2026
- Directors and associates app, home screen: the top section no longer disappears completely when scrolling. The large header still scrolls away with the hero, and a slim dark blue bar slides in at the top with the name, bell and profile buttons. It is about half the height of the old fixed header, so it does not block the content. Scrolling back to the top hides it and shows the full header again.

## Version 4.8 - 16 Dec 2026
- Directors and associates app, top section of the inner screens (Projects, Leads, My team, Notifications, Profile): the gradient is now dark blue (VIP navy) instead of lime, fading into the page the same way. The title and summary are white, the small "VIP Associate" label and the profile button are lime.
- On Leads the add button is lime; the "Back" buttons on lead and profile sub-screens are restyled to sit on the dark top.

## Version 4.7 - 16 Dec 2026
- Directors and associates app, home screen: the header no longer stays fixed over the content. It is now part of the hero and scrolls away with the page, so nothing blocks the alerts and projects while scrolling. Scrolling back to the top brings back the name, bell and profile buttons; the bottom menu stays in place.

## Version 4.6 - 16 Dec 2026
- Office web app: the small up and down scroll control at the right end of the menu rows (for example Home / Announcements) is removed on every section. The same is done for the main menu and the tab rows.

## Version 4.5 - 16 Dec 2026
- Directors and associates app, home screen top: the header now has the same title style as the other screens (a small "VIP Associate" label, the name in large bold text, then the ID and date). When the page is scrolled down, the header stays as a rounded dark bar with a lime line and a soft shadow, and the content slides under its rounded corners, instead of a flat block with a hard edge.

## Version 4.4 - 16 Dec 2026
- Mobile apps (directors and associates, customer, joining form): the scroll bar on the right side of the phone screen is removed. The screen still scrolls by swipe, mouse wheel or trackpad.

## Version 4.3 - 16 Dec 2026
- Directors and associates app, top section of the inner screens (Projects, Leads, Team, Notifications, Profile): a soft lime gradient that fades into the page, with a small "VIP Associate" label, a large bold screen title, a one-line summary, and round bell and profile buttons.
- On Leads the white search bar sits inside the gradient with the add button beside it; on Projects the project picker does.

## Version 4.2 - 16 Dec 2026
- Directors and associates app: the dark rounded block at the top of the inner screens (Projects, Leads, Team, Notifications, Profile) is replaced by a clean flat title bar: white, edge to edge, with the screen title, a one-line summary, and the bell and profile icons. Only the home screen keeps the dark hero.
- Leads: the search bar, add button and count tiles are back on the light background under the title bar.

## Version 4.1 - 16 Dec 2026
- Directors and associates app, top of the inner screens: each screen now shows its own title and a short summary (Leads: "5 leads, 1 missed"; Projects; My team; Notifications; Profile) instead of repeating the person's name.
- Leads: the search bar, the add button and the four count tiles (Today, Missed, To call, Visits) now sit inside the dark top area, matching the home screen.
- The dark top has the same rounded bottom edge on every screen, and the phone frame is now a neutral black so the header no longer blends into it.

## Version 4.0 - 16 Dec 2026
- Directors and associates app redesigned around a full dark hero that runs from the very top of the screen: name, bell and profile, a search bar for leads, a row of icon tabs (All, Calls, Visits, Payments, New) and the bonanza in the centre with the prize, days left, progress and a "See my progress" button.
- Colours are now limited to the VIP navy, lime and white. The red, green and blue alert tiles are gone.
- Below the hero: one banner with the number of follow-ups needing attention today, then Today's alerts as a balanced grid of three cards per row (initials, a small status label, name and time), then Projects.
- The icon tabs filter the alert grid. Payment follow-ups are part of the same grid.
- The header is dark on every screen of this app, and the bottom menu is now a white floating bar.

## Version 3.9 - 16 Dec 2026
- Directors and associates app, home screen: the running bonanza is now the hero at the top, showing the prize, the target, days left and the person's own progress (their bookings and their team's). With more than one bonanza the hero swipes sideways.
- Today's alerts are now a row of coloured tiles that swipe sideways: missed follow-ups (red), calls due today (green), site visits to confirm or happening today (blue) and new leads not called yet (navy). Tapping a tile opens that lead.
- Order of the home screen: bonanza, today's alerts, payment follow-ups, project carousel.
- Office web app, Announcements: a "Bonanza for directors and associates" card to start a bonanza (name, prize, bookings needed, last date) and remove one. Starting a bonanza also sends an update to directors and associates.
- Bonanza progress also appears under Profile > Earnings.

## Version 3.8 - 16 Dec 2026
- Directors and associates app, profile: My customers and Earnings are now two options on the profile. Each opens its own screen with a Back to profile button, instead of being shown on the profile itself. Sign out stays at the bottom.

## Version 3.7 - 16 Dec 2026
- Directors and associates app, home screen: commission figures are removed from the front. Reminders come first (calls, missed follow-ups, site visits to confirm, payment follow-ups), with a project carousel at the bottom.
- Header: a notification bell and a profile icon at the top right. The bell opens updates from VIP, bookings and site visits.
- Bottom menu: Home, Projects, Leads, Team. "Customers" is renamed Leads and Earnings is moved into the profile.
- Profile: the associate's details, My customers (the clients who booked through them, with paid and balance amounts and a call button), Earnings, and Sign out at the bottom.
- Leads screen redesigned: four count tiles (Today, Missed, To call, Visits), interest filters that wrap instead of scrolling sideways, leads shown as cards grouped under Missed follow-ups, Today, To call, Site visit fixed, Coming up and Not interested, each with a call button.
- Leads can be uploaded from an Excel or CSV sheet (Name and Mobile columns; Project, Source and Note optional). Repeated and invalid mobile numbers are left out and reported before the leads are added. A sample file can be downloaded.

## Version 3.6 - 16 Dec 2026
- Saved data: everything entered (projects, clients and bookings, associates, receipts, vouchers, office staff, announcements, documents, customer follow-ups) is now saved in the browser and is still there after the page is closed and opened again. Before this, all entries were lost on closing.
- The data is saved on that one browser and device only. It is not shared between people or devices; that needs the live server version. Uploaded layout drawings and photos are not kept.
- Settings > Rules has a "Saved data" card with a "Reset to the sample data" button.
- Master data > Client is now a working screen: every client is listed with project, unit and associate, and the Personal, KYC and bank, and Nominee details can be entered and saved for each client.

## Version 3.5 - 16 Dec 2026
- Directors and associates app, new Customers tab (replaces Leads): each customer has a Call button, a WhatsApp button and a history of every call and note.
- After a call the associate records what happened (Connected, No answer, Busy, Switched off, Wrong number), the customer's interest (Interested, 50-50, Not interested) and the feedback note.
- Interested needs a site visit date and time. 50-50 needs a follow-up date and time. Not interested closes the customer with a reason, and can be reopened later. No answer suggests calling again in 2 hours.
- Follow-up reminders: the home screen lists the day's calls and missed follow-ups, a WhatsApp summary is queued for the associate, and an alarm pops up 5 minutes before each follow-up with Call now, Remind in 5 min and Dismiss.
- Site visit confirmation: one day before the visit the customer gets a WhatsApp message asking to confirm, and the associate marks Customer confirmed, changes the date, or cancels. After the visit the associate marks Visit done and records the feedback.
- Also added: filters (To do today, Interested, 50-50, Site visits, Not interested, All), search by name or mobile, a check that stops the same mobile number being added twice, missed follow-up counts for team leaders in the Team tab, and a follow-up and site visit table for the office under Sales > Reminders.

## Version 3.4 - 16 Dec 2026
- New project, extra charges by facing: for open plots and villas the extra charge per sq.yd (or sq.ft) is set separately for East facing, North facing, North-East corner, other corners and all other plots. Each plot is charged its facing rate multiplied by its own area. Changing a plot's facing or area recalculates its extra charge.
- New project, Excel upload: the plot list can be uploaded as an Excel file (.xlsx, .xls) or CSV with Plot No, Area and Facing columns, and an optional Status column (Available or Mortgage). Any numbering is accepted (1, 2, 3 or A-101 or 45A). Repeated numbers, missing areas and unclear facings are reported before the project is created. A sample file can be downloaded.
- Larger layouts: up to 5,000 plots can be typed in (was 200), and up to 50 per row in the standard drawing.
- Numbering: when typing the count, the first plot number and an optional prefix can be set.
- The plots step now offers three ways: Upload Excel, Read from layout drawing, Type the count.

## Version 3.3 - 16 Dec 2026
- Announcements: "Send to" now allows more than one group at a time, for example Directors and associates together with Customers. Choosing Everyone clears the group choices, and choosing a group switches Everyone off.

## Version 3.2 - 16 Dec 2026
- Announcements: the Project column is removed from the "Sent updates and document alerts" table.

## Version 3.1 - 16 Dec 2026
- Announcements: the Project ID field is removed from the "New update" form. An update goes to everyone in the chosen group.

## Version 3.0 - 16 Dec 2026
- Layout map controls: zoom in, zoom out, fit the whole layout and full screen buttons on the map. Drag to move around; Ctrl and scroll (or pinch on a trackpad) also zooms. Zoom goes up to 12 times for large layouts.
- The map keeps its zoom and position after a plot is blocked, booked or released.
- Large layouts: the drawing is now read at a higher resolution, so layouts with several hundred small plots work.
- Coloured drawings: plot boundaries drawn in red, blue, green or magenta lines are now recognised, not only black lines.
- Faster reading of large layouts, and odd misreads (a number with a stray letter) are dropped and flagged for checking.

## Version 2.9 - 16 Dec 2026
- Automatic layout reading: when a layout image is uploaded, the app now reads it by itself. It finds each plot outline, reads the plot number and size printed on the drawing, and works out the facing from which side meets a road (corner plots get North East, South West and so on).
- Mortgage plots are picked up from the drawing: plots that are hatched, shaded, marked M / MORTGAGE, or listed in a legend such as "Mortgage plots: 27 to 29" are set to Mortgage.
- Plots on the drawing that are not in the project are added automatically. New project has a "Read the plots from the layout drawing" option, so plots no longer have to be typed in first.
- Numbers hidden by hatching are worked out from the plots beside them. Enclosed areas that are not plots (a tank, a park) are left out.
- "Check or correct" replaces manual mapping: the reading is shown on the drawing, and only wrong items need changing (number, facing, area, mortgage, north direction).
- The text reader is bundled in the `ocr` folder and runs in the browser. Nothing is sent to an outside service.

## Version 2.8 - 16 Dec 2026
- Plot layout: the "Upload layout image" and "Try a sample drawing" buttons now sit above the layout map, so they are seen without scrolling.

## Version 2.7 - 16 Dec 2026
- Real layout drawings: upload a project's own layout as an image (JPG or PNG) on the Plot layout screen. Plot outlines are detected from the boundary lines on the drawing.
- Detected outlines are numbered left to right, top to bottom. "Map plot numbers" lets you correct a number, remove an outline that is not a plot (a park, a tank) and add a plot that was missed by clicking inside it.
- The real drawing shows every plot in its live status colour. Select a plot on it to block, release, book, mark sold or cancel, exactly as before. The colour changes on the drawing at once.
- Associates see the same real layout in their app. Switch between "Real layout" and "Standard drawing" at any time.
- "Try a sample drawing" shows the feature without a file.

## Version 2.6 - 16 Dec 2026
- Fixed: profiles created in Master data were not saved. Associates, office staff, travellers, landlords, investors and middlemen are now saved with an ID and listed under the form.
- Master data forms keep what you typed when you move between tabs.
- Debit and credit vouchers: Employee, Traveller, Landlord, Investor and Middleman are now search fields (by ID, name or mobile) instead of typed text. The office staff voucher fills in the designation.

## Version 2.5 - 16 Dec 2026
- Apartments: floor-rise charge per sq.ft for each floor from a chosen floor upward, shown in every flat's rate and total.
- Apartments: car parking sold separately per slot, chosen at booking and listed on the cost summary and client ledger. Parking earns no commission.
- Apartments: a floor can mix flat types and sizes (for example 2 BHK and 3 BHK), set flat by flat in the New project form.

## Version 2.4 - 16 Dec 2026
- New project now works: create open plots, villas or apartment projects with price, extra charges, units and commission.
- Apartments are set up by blocks, floors and flats per floor, numbered by floor (101, 201) with the block letter when there is more than one block (B-304).
- The layout is drawn for any project size; apartments show each block floor by floor.
- A new project is ready at once for blocking, bookings, receipts, commission, documents and the mobile apps.

## Version 2.3 - 16 Dec 2026
- Announcements: the Managing Director can send an update to everyone, to directors and associates, to customers or to office staff, for all projects or one project. It shows in their app login and can also go on WhatsApp.
- Uploading a project document notifies the directors, associates, office staff and customers of that project who are allowed to see it. Customers also see the document in their app.
- Dashboard: "Send an update" button and an updates list for office staff.

## Version 2.2 - 16 Dec 2026
- Dashboard quick actions: Create client, Add associate, Client receipt, Associate voucher, Associate to traveller voucher, Block a plot.

## Version 2.1 - 16 Dec 2026
- The version number is shown at the bottom of every screen.
- Added this changelog.

## Version 2.0 - 16 Dec 2026
- Project ID is a dropdown everywhere.
- Associate ID and Client ID are search fields: find by ID, name, mobile number or plot number.
- Payment mode list on every receipt, voucher and booking: Cash, UPI, Cheque, Post-dated cheque, Bank transfer, Demand draft, Card.
- Every date field opens a calendar.
- Client receipt: Project ID first, then Client ID; payment particulars list only the unpaid EMIs, plus registration charges, late fee and other.
- Printing for client receipts and all vouchers, with the receiver's signature line on vouchers.
- Print button on every transaction row and on every report.
- Gender dropdowns: Male, Female, Rather not say.

## Version 1.0 - 15 Dec 2026
- First demo upload.

# Changelog

Every update to this demo is listed here with its version number.
The current version is also shown at the bottom of every screen.

## Version 10.4 - 22 Dec 2026
AI layout reading (optional)
- Rules and open points, new card "AI layout reading": choose Claude (Anthropic API) or ChatGPT (OpenAI API), paste an API key, pick the model, switch it on. "Check connection" lists the models the key can use.
- With it on, an uploaded layout is read by the AI instead of the built-in reader. The app still draws the plot outlines; it then sends the drawing to the AI in parts, with a small numbered tag on every outline, and the AI reports for each tag whether it is a plot, the plot number and the printed size.
- Areas the AI says are not plots (park, road, amenity) are left out. Plot numbers the AI can see that have no outline are listed under "Seen by AI but not outlined".
- The size rules are unchanged: a size is used only when it is printed with its unit; anything else waits for Confirm area and cannot be booked.
- The summary shows who read the drawing, the model, and the tokens used. If the AI cannot be reached or the key is refused, the built-in reader is used and the reason is shown.
- The key is kept only in this browser, under its own storage key. It is not part of the saved data or the backup file.
- Not yet tested against the real Claude or OpenAI service: this build was tested with simulated replies in both formats (tests/ai_reader_test.py). The first real run needs a key with credits.

## Version 10.3 - 22 Dec 2026
Layout reading
- Fault fixed: on a coloured layout where the plots are filled with a colour (yellow, pastel shades) and outlined in dark lines, the reader found none of the plots. It treated the coloured fill as ink, so whole blocks merged into one area.
- The reader now looks for plots in two ways, dark lines on a light sheet and any sharp change of colour, and uses whichever finds more plot-shaped areas. Black and white drawings are read as before.
- Test results on drawings of 132 plots: yellow plots with black lines 0 found before, 132 now; mixed pastel plots (JPG) 0 before, 132 now; a tilted, soft, unevenly lit photograph of the yellow layout 132 found.
- tests/make_color_layouts.py draws the coloured test layouts.

## Version 10.2 - 21 Dec 2026
- New booking, Cost summary: the interest line now states the rate it was worked out from, for example "Interest over the tenure, at 12% per year on the reducing balance". With 0% it reads "Interest: None (0%)", so it is clear at a glance whether a rate is set.

## Version 10.1 - 21 Dec 2026
- Fault fixed: when the heading of one box ran to two lines, that box sat lower than the box beside it (New booking, Late fee and Grace period). Boxes in the same row now line up on every form.
- Date boxes sat 4 px higher than the box beside them. Fixed.
- The same fault is fixed wherever it occurred, including Cheque date beside Reference / cheque no. on the receipt and voucher forms.

## Version 10.0 - 21 Dec 2026
Printing of ledgers and reports
- Fault fixed: on a report longer than one page the Total line was printed at the foot of every page. It is now printed once, after the last row on the last page.
- Fault fixed: wide reports were cut off at the right edge of the sheet (in the plots position report the Balance column was clipped and Registration and Note were lost). Wide tables now print in smaller type so every column fits on A4 landscape.
- A row is no longer split across two pages.

Plots position report
- The square yards are shown beside each count: Available, Blocked, Booked, Registered and Mortgage, on screen and in the print.
- When a status is chosen, the table and its Total line cover only those plots, and the heading shows the number and square yards of that status.

## Version 9.9 - 21 Dec 2026
- Associate to traveller voucher: Mode of payment, Cheque date and Reference / cheque no. are removed from the form and from the print. The print is headed "Travel voucher" and shows "Trip amount".
- Closing ledger: Associate to traveller vouchers are no longer included, so they do not change the credits, debits or balances. This applies to the ones already saved as well.
- These vouchers still appear in the associate payment ledger (Travel) and the traveller ledger.
- Recent vouchers shows them as "Recorded" instead of "Paid".
- The voucher is refused when the ending reading is not more than the starting reading. Before, it was saved as a trip of 0 km at the minimum charge.
- Fault fixed: the tariff note on this voucher kept saying "Choose the Traveller ID to see the tariff" after a traveller was chosen. It now shows that traveller's tariff at once, and changes with the vehicle type.

## Version 9.8 - 21 Dec 2026
- Associate payment ledger: the vouchers are now grouped by category instead of listed by date. The order is Commission, Travel, Incentives, Bonanza. Inside each group the vouchers are in date order, and each group ends with its own total line (number of vouchers, total paid, TDS, collected). The grand total is at the bottom.
- The same grouping is in the print view and the PDF.

## Version 9.7 - 21 Dec 2026
Cheque date
- Every receipt and voucher form now shows a "Cheque date" box as soon as Mode of payment is Cheque or Post-dated cheque: all 3 credit types and all 11 debit types, and the booking form. Before, it appeared only on the client receipt for a post-dated cheque.
- For Cheque the box starts on the voucher date and can be changed. For Post-dated cheque it must be filled and cannot be before the voucher date.
- The cheque date is printed on the voucher and shown under the mode of payment in the investor ledger.

Investor payment and investor ledger
- Investor payment: new "Payment particulars" list with Hand loan refund and Monthly interest.
- Investor ledger: the Investor name column is removed when one investor is chosen. It stays when all investors are shown together.
- The ledger is in two sections. 1: Hand loans and refunds, oldest first, with the loan outstanding after each line. 2: Monthly interest payments.
- The top of the ledger shows Hand loan received, Hand loan refunded, Loan outstanding and Interest paid.
- Investor payments saved before this version have no particulars: one whose remarks mention interest goes to section 2, the others to section 1.

Closing ledger
- Daily, Monthly, Quarterly and Annual now work, each with a list to choose the day, month, quarter or financial year. The year runs April to March.
- Opening balance, Total credits, Total debits and Closing balance are shown for the chosen period.
- Credits and debits are in separate tables, each with its total, and a third table lists every period with its opening and closing balance.
- The ledger now includes every receipt and every voucher type. Before, it showed only client receipts and associate payments, and only the latest 14.

## Version 9.6 - 21 Dec 2026
- Accounts, Debits, Recent vouchers: new "Cancel" button on every voucher, for the administrator only, pressed twice. It is for a voucher entered by mistake.
- The voucher is not deleted. Its number stays in the list marked Cancelled with the original amount struck through, its amounts become zero, and it comes out of every ledger and total. A cancelled associate or traveller voucher also comes out of that associate's commission paid, TDS and travel figures.
- Accounts, Credits: the same Cancel button on acknowledgements (investor receipt, associate refund).
- A cancelled voucher cannot be printed.

## Version 9.5 - 21 Dec 2026
Fault fixed: the tariff typed when creating a traveller was not saved, and every traveller voucher used the standard figures (4 seater Rs 2,100 for 80 km and Rs 9 per km; 7 seater Rs 2,700 and Rs 15).
- Traveller creation, Tariff tab: the six figures are now saved with the traveller. The standard figure is shown inside each empty box instead of in the heading, and is used only where a box is left empty.
- Associate to traveller voucher: the fare is calculated from the tariff of the chosen traveller, and the tariff in use is shown on the form.
- Master data, Traveller: new table "Tariff of each traveller" where the figures of any traveller can be changed. Travellers created before this version start on the standard figures and need their tariff entered here once.
- Vouchers already saved keep the amount they were saved with.

## Version 9.4 - 21 Dec 2026
- Client ledger: new "Cancel receipt" button on each receipt, for the administrator only, pressed twice. It is for a receipt entered by mistake. The receipt is not deleted: it stays in the ledger marked Cancelled, with a reversal line under it, and its amount comes back out of the totals. A pending cheque on that receipt leaves the cheque list.
- Client ledger: a receipt with the same amount, date and particulars as an earlier one is flagged "Looks like a repeat of R-...".
- Client receipt: saving a receipt identical to one already saved for that client now stops with a warning first. Pressing Save again saves it, for a real second payment.

## Version 9.3 - 21 Dec 2026
- Client ledger: the details at the top are now in three columns, on screen, in the print view and in the PDF.
  - Left: Project, Plot and area, Plot facing, Rate per sq.yd.
  - Middle: Booking date, Client ID, Client name, Mobile no.
  - Right: Plot cost, Extra charges, Discount, Net plot cost.
- Plot facing is new on the client ledger.
- Paid and Balance are on one line under the three columns. Car parking, and interest on EMIs with the total payable, are added to the right column only when the booking has them.

## Version 9.2 - 21 Dec 2026
Why a fully paid client still showed a balance: the last payment had been saved with Payment particulars set to "Other". "Other", "Registration charges" and "Late fee" are separate charges and are not counted towards the plot cost, so the balance did not come down.
- Client ledger: a receipt saved as "Other" now has a "Count in plot balance" button. Pressing it twice moves that receipt into the plot balance. The receipt number, date and amount stay the same. It is refused if the receipt is more than the balance.
- Client receipt, Payment particulars: new "Full balance" choice that fills in the whole remaining amount and is saved as "Full and final payment".
- "Other" now reads "Other charges, not part of the plot cost", the group is headed "Other payments (these do not reduce the plot balance)", and a note appears under the form when one of them is chosen.
- Client ledger: a separate charge is marked "not counted in the balance" on its line, the total row now shows the total towards the plot, and separate charges are totalled below the table.

## Version 9.1 - 21 Dec 2026
- Credits, Recent receipts: the list is now in serial number order with the newest number at the top and the earlier ones below it (R-0018, R-0017, R-0016 and so on), whatever date each receipt carries. The receipt number is the first column.
- Debits, Recent vouchers: the same, by voucher number (V-0009, V-0008 and so on), for every voucher type.
- Acknowledgements for investor receipts and associate refunds have their own A- numbers. They are also newest first, and appear among the receipts by date.
- Both lists show the latest 15 instead of 10.

## Version 9.0 - 21 Dec 2026
- Receipts and vouchers now print on an A4 sheet and take up only the top half of it (210 × 148.5 mm). A dashed cut line is printed at the middle, so the sheet can be cut or the other half kept blank. Before this version the page was set to A5, and on an A4 printer the receipt ran past the middle of the sheet.
- The layout is rearranged to fit the half sheet: the details are printed in two columns, the amount box and the lines are tighter, and the signatures sit at the bottom of the half.
- The same half-sheet layout is used on screen in the print preview, in the printed copy and in the saved PDF. It applies to client receipts, investor receipts, associate refunds, every voucher type and the acknowledgements.
- The print window should be left at Paper size A4, Scale 100% and Margins Default or None. This is stated under the Print button.
- Reports and ledgers are unchanged: A4 landscape.

## Version 8.9 - 20 Dec 2026
- Every date field can now be filled in two ways: type the date, or press the calendar button at the right of the field and choose it.
- Typing: the day, month and year, as 20-12-2026. It also accepts 20/12/2026, 20.12.26, 20122026 (the dashes are added for you), 5-1-2027 and 20 Dec 2026. The date is always shown back as dd-mm-yyyy.
- A date that does not exist (31-02-2027) or is outside what the field allows (a cheque date before the receipt date) is marked in red with a short message, and the earlier value is kept.
- This covers all date fields in the office app, the booking form, receipts and vouchers, master data, announcements and the joining form. The follow-up date-and-time field in the associate app is unchanged.

## Version 8.8 - 19 Dec 2026
360° studio (Projects, 360° view). The earlier 360° page, a flat picture with a few markers, is replaced by a full studio on a true 360° viewer. Nothing else in the app is changed, and everything already entered is kept.
- Real 360° view: a 2:1 panorama photo is wrapped on a sphere. Drag to look around in every direction; scroll, pinch with two fingers or use + and − to zoom.
- Ten kinds of item: boundary, plot tag, 3D text, logo / image, road arrow (straight, left, right, U-turn), location pin, amenity icon, info card, scene jump and measure line. Pick a tool on the left, then click in the view to place it.
- Layout: scenes with thumbnails on top, tools on the left, the view in the middle, and a panel on the right in tabs. With nothing selected: Layers, Scene, Tour, Guide. With an item selected: Content, Style, Position, Animate. A small bar on the view has the everyday actions for the selected item.
- Position: arrow pad and arrow keys, step size, turn and tilt, size, and 3D placement (face the viewer, on the ground, upright) with X, Y and Z rotation and depth.
- Style: font, size, weight, spacing, colours, background opacity, uppercase and shadow; line and fill for a boundary.
- Animation: looping effects (pulse, heartbeat, bounce, float, swing, blink, glow, spin, flow for road arrows) at three speeds, and an opening animation when the scene opens (fade in, zoom in, drop in, rise up; a boundary can draw itself on) with a wait time. Animations stop for people who have asked their device to reduce motion.
- Guided tour: turn the view and add it as a stop with a caption and a stay time; Play moves the camera from stop to stop across scenes.
- Visitor view: find a plot, show plots by status, compass, full screen and a help card. A plot tag shows the plot's live status; its card shows size, facing and price, and Start booking for a plot that can be booked.
- Publish: keeps a copy of the walk-through and opens the live view full screen with the logo and no editing tools. Later edits are marked "Unpublished changes" until Publish is pressed again. The link of the live view ends in `#tour`.
- Also: undo and redo, lock, hide from visitors, duplicate, bring to front and send to back, colour grading, slow auto-rotate and a fly-in when the walk-through opens.
- The walk-through is saved in this browser with the rest of the data and is in the backup file. An uploaded 360° photo is not kept after the page is closed, like other uploads. The published copy is kept in this browser, so the live link opens on this device only until the live server version.
- The two sample scenes use a drawn layout as a stand-in until real 360° photos are uploaded.
- New files: `vendor/three-tour.min.js` (three.js, MIT licence, loaded only when the studio is opened), `tour/sample-360.jpg`, and `tests/tour_test.py`.
- Tests: the 84 studio checks pass; the existing 44 parser tests and 128 browser tests still pass.

## Version 8.7 - 19 Dec 2026
Layout drawing: plot sizes and prices (the fix that was waiting in the draft pull request)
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
- Join VIP is not changed: it still takes the full joining details, and nothing that was entered is removed. The sample-only joining form that was prepared in the pull request is left out.
- Tests: `tests/` holds the parser tests and the browser tests for this fix. See `tests/README.md`.

## Version 8.6 - 19 Dec 2026
Found and fixed while testing every option:
- Office app, Joining requests: the section titles and the "Verified" tick boxes were hidden, so a joining request could not be approved. They are visible again and approval works.
- Master data, Expense heads: the form had fields but no way to save. It now has "Add category" for site, general and office expenses. A new category is offered at once in that voucher's Category list and is kept after the page is reopened.
- Settings, Reset to the sample data: a backup file is now downloaded first, so a reset can be undone with Restore backup.
- An old home screen that was not linked from anywhere, and failed if opened, now opens the dashboard.

Tested in this version (headless browser):
- Every button and option on every screen of the office app, associate app, customer app and joining form was pressed, two levels deep: 6,600+ presses with no errors.
- Entries created through the screens: projects of all three types and from Excel; plot block, edit and booking from the layout; bookings on all three payment plans; all 3 receipt types; all 11 voucher types; all 7 master data types; announcement, bonanza, social post and document upload; the joining form with photos and its approval; a lead with a call note, follow-up and Excel upload.
- All 13 ledgers on screen, in print view and as PDF; receipt, voucher and bookings list in print view and as PDF; reading a real layout drawing.
- Everything entered was still there after the page was reopened, and data saved by Version 7.4 opens complete.

## Version 8.5 - 19 Dec 2026
- Settings, Rules, Saved data: new Download backup button saves everything entered (projects, plots, clients, associates, receipts, vouchers, cheques, leads, staff, announcements) to one file named VIP-backup with the date and time.
- New Restore backup button loads such a file, on this device or another one. It first shows what the file holds and what will be replaced, and restores only after "Replace and restore" is pressed.
- The Saved data card shows how much is in this browser now and when the last backup was downloaded.
- The backup file holds every client and associate detail that was entered, so it should be kept private. Uploaded layout drawings and photos are not in it, as before.

## Version 8.4 - 19 Dec 2026
- Traveller ledger is now live. It lists every Associate to traveller voucher and Traveller payment voucher with the traveller, the associate, vehicle type, starting and closing reading, total, minimum and extra km, the amounts, toll and other charges, and a Print button. Before this version the ledger showed only its headings, so a saved voucher did not appear.
- Traveller ledger: a search box finds one traveller by ID, name or mobile; "Show all" goes back to everyone.
- Associate to traveller voucher: new optional Vehicle no. field, shown in the ledger and on the voucher.
- The other ledgers that showed only headings are live too: Investor (search), Landlord (search), Middleman (search), Office staff (search), Site expenses, Office expenses and General expenses. Each lists its saved vouchers with a total and a Print button, and prints with the number of entries and the total.
- Plots position report: a Project box. "All projects" keeps the summary. Choosing a project gives a plot-by-plot report: number, area, facing, status, rate, cost, extra charges, client ID, name and mobile, associate, booking date, discount, total payable, paid, balance, registration, and a note for a block or a main road. A Status box narrows it, tiles count each status, and the printed copy carries the project totals.
- Checked: data saved in Version 7.4 (a project, an associate, a client, receipts and vouchers) opens complete in this version.

## Version 8.3 - 19 Dec 2026
- Associate payment ledger: the screen, the printed copy and the PDF now show these totals at the top: total eligibility commission, commission paid (before TDS), TDS deducted at 5%, Travels, Incentive, Bonanza and remaining commission payable. Remaining commission payable matches the eligibility ledger: eligibility less commission paid and travel.

## Version 8.2 - 19 Dec 2026
- Associate eligibility ledger, printed copy and PDF: the totals are now printed at the top: total eligibility commission, commission paid (before TDS), TDS deducted at 5%, and remaining commission payable.
- Associate to traveller vouchers now count for the associate. The amount is shown as "Travel paid for the associate" in the eligibility ledger and is taken out of the remaining commission payable. Traveller vouchers saved before this version are picked up when the app opens.
- Associate payment ledger: Associate to traveller vouchers are now listed, as "Travel · paid to" with the traveller's name, with no TDS, and can be printed from there. The printed ledger has totals at the top for commission, TDS, incentives and bonanza, and travel.
- The eligibility ledger now says under the totals what counts: "Commission paid" is associate payment vouchers in the Commission category only. Incentives and bonanza are extra payments, are not taken out of the commission, and appear in the associate payment ledger.
- Closing ledger: associate payouts are shown at the amount actually paid (TDS only on commission).

## Version 8.1 - 19 Dec 2026
- Associate payment voucher: 5% TDS is now deducted only when the category is Commission. Incentives and Bonanza are paid in full, and the voucher then shows "Amount paid" with no TDS line. The associate payment ledger, the eligibility ledger tiles and the associate app follow the same rule. Vouchers saved earlier keep the TDS that was recorded on them.
- Associate payment voucher: the Travel category is removed. Travel is paid through "Associate to traveller" and "Traveller payment". Older vouchers saved under Travel stay in the ledgers.
- Typed text: every single-line text field now turns what is typed into capital first letters with the rest small, as it is typed, however it was entered. JASHWANTH REDDY and jashwanth reddy both become Jashwanth Reddy. Names already saved (clients, associates, staff, leads, travellers, landlords, investors, middlemen, projects and voucher parties) are put into the same form when the app opens.
- Left as typed: reference, cheque, UTR, PAN, IFSC, Aadhaar, GSTIN, e-mail, ID, prefix and vehicle number fields, search boxes, links, and any word with a digit, a slash or a dot in it (A-101, S/o, sq.yd). Common short forms stay in capitals (VIP, HMDA, DTCP, RERA, UPI, BHK, bank names) and so do numerals such as Phase II. Long message boxes (announcement text, notes) are not changed.

## Version 8.0 - 19 Dec 2026
- Client receipt: when the mode of payment is Post-dated cheque, a "Cheque date" field appears for the date written on the cheque. It is required and cannot be before the receipt date. The receipt prints the cheque date and "Subject to realisation of the cheque".
- New booking: the same Cheque date field appears when the booking amount is paid by post-dated cheque, and a cheque number is required for any cheque.
- Every cheque taken in a client receipt or as a booking amount now goes on the cheque clearance list (Sales, Reminders, Cheques tab) with its cheque date. Before this version only the sample cheques were listed there. An ordinary cheque uses the receipt date.
- Reminders: a pending cheque appears in To do and under the bell from 7 days before its date. On the cheque date it reads "deposit today", and after that "deposit was due". The Cheques tab lists pending cheques first with a "When" column.
- New "Remind" button on each pending cheque queues a "Cheque deposit reminder" on WhatsApp to the customer and the associate (new template in Settings, WhatsApp).
- Cleared marks the cheque as cleared. Bounced takes the amount back out of the client ledger with a reversal line, so the balance and the instalment go back to due, and alerts the customer, the associate and management.
- Client ledger: a cheque payment shows its cheque date and whether it is awaiting clearance, cleared or bounced.
- Not changed: a cheque is still counted as paid from the day the receipt is saved, until it is marked Bounced.

## Version 7.9 - 19 Dec 2026
- Client ledger, printed copy and saved PDF: the header now also lists the rate per sq.yd (per sq.ft for villas and flats), the unit cost, the extra charges, the discount given and the net cost, before Total payable, Paid and Balance. Car parking and interest on EMIs are listed when the booking has them. The associate's name is still not printed.

## Version 7.8 - 19 Dec 2026
- New booking (creating a client): a new "Direct booking associate" panel sits under Pricing and updates as you type. It shows the associate and ID, their commission eligibility in that project, what the commission is worked out on, the commission on this booking, the discount given to the client and where it is deducted from, the commission earned, and the amount eligible now with the booking amount paid.
- Pricing: new "Discount deducted from" choice with two options.
  - Company account (as before): the sale value drops by the discount. In a percentage project the commission is worked out on the amount after discount, so the whole team earns a little less; in a per-sq.yd project the commission does not change.
  - Direct associate's commission: the client still pays less by the discount, the commission is worked out on the full unit cost, and the discount is taken out of the direct associate's commission. The company and the upper line are not affected. The discount cannot be more than that associate's commission on the booking.
- The choice is saved with the booking and shown in the cost summary, the commission split and the client ledger. Bookings made before this version are treated as "Company account", which is how they were calculated.

## Version 7.7 - 19 Dec 2026
- New project, Upload Excel: the plot list now follows the company format with these columns: S.No., Plot Number, Square Yards, Plot Facing, North, East, South, West, Status. The North, East, South and West columns say what lies on each side of the plot (a road with its width, a plot number, neighbours' land), so the boundaries and the facing are clear.
- "Download Excel format" gives a real Excel workbook (.xlsx) with these columns and twelve example rows, ready to fill in. Older sheets with only Plot No, Area, Facing and Status still upload.
- Plot Facing accepts a direction (East), a corner (North East Corner) or a road (100' Road). When it names a road and exactly one boundary has that road, the direction is taken from that boundary. Status accepts Available and Mortgage Plots. A total row at the bottom is ignored.
- After the upload the preview shows each plot's four boundaries and its road charge, and says how many plots are on a road of 60 ft or wider.
- New project, Price: new "Extra charges for road-facing plots" with two rates per sq.yd (per sq.ft for villas): 100 ft road and 60 ft road. The road is read from Plot Facing and from the four boundary columns. A road of 100 ft or wider pays the 100 ft rate, 60 ft up to 99 ft pays the 60 ft rate, and narrower roads pay nothing extra. The road charge is added on top of the facing charge and is collected in the booking as part of extra charges.
- Plot layout, plot details: a Boundaries section shows North, East, South and West for a plot that has them, and a "Road facing" line shows the road width and its rate. Projects, project details: the extra charges line lists the road rates.
- Existing projects and their prices are not changed.

## Version 7.6 - 19 Dec 2026
- Client receipt: the associate's name is removed from the printed receipt and from the saved PDF. When the receipt is opened by the administrator in the office web app, the associate is shown in a separate box below the receipt, marked "Shown to the administrator only", and that box is not printed. A customer opening a receipt in the customer app does not see the associate on it.
- Client ledger: the printed ledger and its PDF do not carry the associate's name. On screen, the administrator sees an "Associate" line in the ledger details.
- Print size: client receipts, associate vouchers and all other vouchers and acknowledgements now print on A5 (half the size of A4), portrait, both from the Print button and as the saved PDF. Reports and ledgers stay on A4 landscape because of their wide tables. The paper size is stated under the Print button.

## Version 7.4 - 17 Dec 2026
- Office web app, Reminders, To do tab: the two lists now sit side by side in two columns instead of one below the other. "Needs action now" is on the left and "Coming up this week" is on the right, so both are visible without scrolling. Each line shows the detail first and its action buttons underneath.
- On a tablet or phone the two columns stack one below the other.

## Version 7.3 - 17 Dec 2026
(The layout area change that was being prepared as Version 7.2 is released as Version 8.7.)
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

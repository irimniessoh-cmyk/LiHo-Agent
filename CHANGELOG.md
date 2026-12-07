# Liho — changes prepared for GitHub

## Latest update
- Removed image export/share/download/ZIP actions and the extra confirmation prompt. The generated report image is shown directly with Persian instructions to press and hold the image, then choose “Save Image”; page navigation remains for multi-page reports. Cache bumped to v171.
- Reused the clipped Persian-digit time-picker shell for transaction, transfer, crypto-trade, and SMS forms; centered all Jalali date labels, vertically aligned calendar icons, and hid redundant chevrons. Cache bumped to v136.
- Simplified native account-picker option labels to “account name · balance” (shortened very long names, omitted redundant local currency words, retained digital-asset codes) and added a small legend under affected selectors. Cache bumped to v135.
- Replaced the task modal's overflowing native time-input visual with a clipped full-width shell; the transparent native picker remains interactive and its value is mirrored in Persian digits. Vertically centered the calendar icon. Cache bumped to v134.
- Fixed task date/time sizing across viewport widths by placing both fields in the same single-column grid and constraining the native time input to its parent. Date text is absolutely centered with reserved space for the calendar icon. Cache bumped to v133.
- Aligned the task time input to exactly fill the same parent width as the date control and centered the date label; also hides any stale date chevron. Cache bumped to v132.
- Matched the task time field's width to the full-width date field (instead of the prior compact width); cache bumped to v131.
- Centered the task time picker in a compact 260px field on mobile; fixed the task date renderer/reset helper so the removed chevron is not reinserted when choosing or clearing a date. Cache bumped to v130.
- Fixed the task form's mobile time input sizing so it stays inside the content card, and removed the chevron beside its date field. Cache bumped to v129.
- Corrected the reverse choice direction: cheque/debt/crypto toggles have green-first on the right and red-second on the left, with the indicator and white active label now bound to the selected option. Cache bumped to v128.
- Standardized all green/red financial choice toggles to use the same animated sliding indicator and white active label: cheques, debt direction, and crypto buy/sell, alongside the existing expense/income toggle. Cache bumped to v127.
- Fixed the income selector state: the income button now has its expected `.in` class, so when selected its label turns white over the green active background. Cache bumped to v126.
- Form-page headers now scroll away with form content instead of staying sticky. Closing a modal with its back button (or tapping the backdrop) restores the underlying page's prior scroll position, including safe nested-modal behavior. Cache bumped to v125.
- Standardized every form modal to the PDF/photo report page frame: compact centered title toolbar, small return button, and a separate centered form card below it. Normalizes older standalone return buttons instead of skipping them; keeps PDF/photo-specific toolbars intact. Updated full-page spacing and cache version to v124.
- Replaced bullet-dot separators with dashes across installment cards, installment history, schedule details, and installment report rows for clearer reading.
- Centered the PIN-setup keypad and styled savings accounts as a digital vault: no account-holder field on the card, “پس‌انداز” at the lower right, and LIHO branding at the lower left.
- Added an on-screen numeric keypad to the PIN setup modal, matching the PIN unlock keypad; digits appear as four progress dots and can be removed with backspace.
- Set the PIN keypad grid to left-to-right order so the top row reads 1, 2, 3 from left to right.
- Removed the “داده نمونه” action from Settings.
- Updated JSON backup labels and instructions for the iPhone Safari flow.
- Backup exports use the browser save picker when available and attempt the iOS file-sharing flow so the user can choose “Save to Files”. iOS Safari does not provide a direct web save-location picker; it requires the share-sheet route.
- Kept encrypted JSON backup and restore support.
- Updated the service-worker cache version to v24 so deployed clients can refresh the app shell.

## Earlier accumulated app changes
- Added editing for category names and emoji in the transaction category picker and category-management screen, including overrides for built-in categories.
- Fixed Jalali month lengths and installment date progression, including clamping installment dates in shorter months.
- Added swipe-left payment for due installments, removed the detail-page payment button, and refined the tear animation.
- Changed transaction and monthly-obligation detail separators from dots to dashes.

## Validation
- JavaScript syntax checks passed for `index.html`, `preview.html`, and `sw.js`.
- Duplicate HTML IDs check passed.
- ZIP archive integrity test passed.

## Publishing status
These files are prepared for upload. No GitHub commit or push has been made from this workspace.

## 2026-11-23 — transaction date/time and foreign-wallet handling
- Added direct Jalali date entry plus time fields to transactions, transfers, and SMS imports. SMS dates/times are extracted when present; otherwise the editable fields remain available.
- Added USD and USDT wallet currencies with decimal amounts and separately labeled balances.
- Kept foreign-wallet balances out of the toman/rial total, reports, budgets, and charts; transfers are allowed only between accounts using the same currency.
- Updated service-worker cache version to v29.
- Validation: JavaScript syntax checks and package integrity checks passed. No GitHub commit or push has been made.
- Standardized foreign-asset number formatting to exchange style: Latin digits, comma thousands separators, and a dot decimal separator. USD displays 2 decimal places; USDT supports up to 8 and trims trailing zeroes. Inputs enforce the same precision.

## 2026-11-23 — next-month obligation totals
- Added a total for all upcoming-month items directly across from the “اقساط و سررسیدهای ماه آینده” heading.
- Added the same upcoming-month total as a second line in the top countdown ticker while it displays an installment reminder.

## 2026-11-23 — separate red installment totals
- Moved the next-month total out of the heading and into its own summary strip below the listed items.
- Highlighted the total amount in red in both the overview card and the top countdown ticker.

## 2026-11-23 — separate monthly ticker summary and centered swipe prompt
- Removed the monthly total from beneath each installment countdown; the top ticker now rotates through each installment reminder and a separate “جمع کل بدهی‌های این ماه” item.
- The ticker monthly total remains red; the complete “رها کن تا پرداخت ثبت شود” swipe prompt is centered in the green revealed card.
- Expanded preview fixtures with current-month installments totaling 5,000,000 toman, sample open debts due next month, and the existing USD/USDT wallets and transactions.

## 2026-11-23 — ticker ordering and swipe prompt alignment
- The header now cycles through individual installment countdowns, then shows a separate red current-month total; monthly totals are no longer appended underneath installment reminders.
- Centered the full swipe-to-pay instruction in the green reveal area.
- Updated the demo schedule so two current-month sample installments total 5,000,000 toman, alongside sample USD/USDT wallets and open debts.

## 2026-11-23 — align ticker summary with the monthly card
- The standalone total ticker now uses the exact same next-month rows, title, amount, and currency as the lower “جمع کل سررسیدها” strip, so the two totals stay identical.

## 2026-11-23 — transaction currency picker and balance-card flip
- Removed the duplicate typed numeric date from income/expense forms; the Jalali date picker and time input remain.
- Added an explicit Toman/Rial, USD, and USDT selector beside the income/expense amount. Choosing USD/USDT automatically selects a matching digital wallet; amounts cannot be posted into a wallet in a different currency.
- Removed foreign balances from the Toman/Rial total card. Added a swipeable 3D card reverse with separate USD and USDT balances in a crypto-inspired design, plus buttons to flip back and forth.

## 2026-11-23 — crypto card logo cleanup
- Removed the Bitcoin mark and inset glass-square outline from the digital-wallet card reverse; the header now uses a single Tether mark.

## 2026-11-23 — per-change backup prompts
- Added an opt-in JSON backup prompt after each data save. It is disabled by default. On iPhone it opens the system share sheet so the user can confirm “Save to Files”; on browsers with the File System Access API it opens a save picker.
- Kept Liho's local storage save immediate and independent; canceling the file prompt does not lose data in Liho. Each external backup is a separate timestamped, unencrypted JSON file. Added a Settings toggle to disable the prompts.

## 2026-11-23 — SMS transaction labels and installment amount wording
- SMS transaction history now shows the purpose and the source/destination account instead of the generic “تراکنش پیامکی” label.
- Renamed the installment-card amount to “مبلغ هر قسط” in both installment registration and installment details.
- Confirmed the income/expense transaction form contains one date control (the Jalali picker) and no separate manually typed date field.

## 2026-11-23 — cryptocurrency wallets
- Added a practical cryptocurrency catalog for the commonly used assets found across Nobitex, Wallex, Bitpin, and Ramzinex; the list is intentionally not represented as a complete or live exchange feed.
- Added name/ticker search, custom ticker entry, and editing/persistence for non-listed wallet currencies.
- Extended foreign-asset precision and formatting to crypto amounts (Latin digits, comma grouping, dot decimals, up to 8 fractional digits, trailing zeroes trimmed). Existing USD handling remains two decimal places.
- Kept every non-local wallet balance and transaction separate from toman/rial totals, budgets, reports, and charts. Cross-currency transfers remain blocked.
- Updated the preview with fictional BTC and ETH wallet/transaction examples and bumped the service-worker cache to v40.
- Validation: JavaScript syntax checks, duplicate-ID checks, and ZIP integrity passed. No GitHub commit or push has been made.

## 2026-11-23 — centered crypto logos
- Replaced text/emoji coin marks with self-contained vector logo artwork for USD, USDT, BTC, ETH, BNB, SOL, XRP, ADA, DOGE, TRX, TON, and USDC; unknown tickers use a neutral mark instead of a misleading coin logo.
- Centered each logo with fixed flex alignment and SVG sizing inside the circular coin badge, and reused the currency mark for digital-wallet account tiles.
- Bumped service-worker cache to v41.

## 2026-11-23 — SMS transaction date control
- Removed the extra numeric/manual date input from the SMS transaction form, leaving one Persian-calendar date picker. The SMS parser still uses a date found in the message; when none is found, users choose one in the same picker.
- Kept manual time entry when the SMS text has no time and updated the form hints.
- Bumped service-worker cache to v42.

## 2026-11-23 — SMS clipboard paste and larger coin marks
- Enhanced the SMS paste action to read clipboard text through `readText()` and the `text/plain` Clipboard API fallback, then populate the message box and immediately parse it. If the browser/preview blocks clipboard permission, a clear manual-paste fallback remains.
- Increased SVG coin-logo size to 82% of its circular badge while preserving exact flex centering, including wallet-account icons.
- Bumped service-worker cache to v43.

## 2026-11-23 — clearer clipboard fallback in embedded preview
- Clipboard-read failures now distinguish the sandboxed preview iframe from a normal Safari page and explain that the preview cannot grant clipboard access; manual long-press paste remains available.

## 2026-11-23 — simple swipe-out and success message
- Replaced the trash/crumple effect with a simple left swipe: the installment card follows the finger, then slides out of the row and fades when released past the threshold.
- Restored the lightweight encouraging on-screen success card after payment (title, amount, and supportive message).
- Kept reduced-motion support and bumped the service-worker cache to v55.

## 2026-11-23 — prize-style installment success card
- Restyled the post-payment message as a small achievement/reward card with a gold trophy, “آفرین، تو بردی!”, installment details, amount, and an encouraging note. The swipe animation remains simple.
- Bumped the service-worker cache to v56.

## 2026-11-23 — persistent prize celebration
- The achievement card now stays on screen until the user taps it (or presses Enter/Escape), with a clear “tap anywhere to continue” hint.
- Upgraded the reward presentation with a full-screen gold spotlight, trophy medal, foil sweep, and celebratory confetti; the swipe itself stays simple.
- Bumped the service-worker cache to v57.

## 2026-11-23 — congratulatory card with falling ribbons
- Reworked the payment celebration to feel like a polished congratulations moment, without calling it a prize or award. Colorful ribbon streamers fall down both sides around the card.
- The message remains until tapped, as requested; the installment swipe stays a simple leftward slide and fade.
- Bumped the service-worker cache to v58.

## 2026-11-23 — reuse a stable autosave backup filename
- Automatic backup files now always use `liho-autosave.json` instead of a unique timestamped filename, so the browser/Files app can replace the previous copy. Safari still requires the user to confirm replacement.
- Clarified that ordinary app saves already update local browser storage; the optional file backup is separate. Bumped the service-worker cache to v59.

## 2026-11-23 — use one filename for all plain backups
- Manual JSON backup and automatic JSON backup now both use the stable filename `liho-backup.json`, instead of date/time-based names. In Safari, choose Replace when Files asks.
- Bumped the service-worker cache to v60.

## 2026-11-23 — improve bank SMS amount/date/time extraction
- Exclude standalone sender IDs and date/time digits from amount candidates; heavily down-rank balances labelled «مانده» or «موجودی».
- Prefer grouped transaction amounts and interpret a trailing/leading minus as an expense and plus as income. This covers the supplied multi-line bank SMS sample while keeping the date and time extraction.
- Updated the same parser in the main app and full preview, and bumped the service-worker cache to v61.

## 2026-11-23 — focused currency cards and searchable USDT trades
- Dashboard forex tiles now show only USDT, USD, EUR, and IRR. Added EUR to the searchable wallet/transaction currency catalog; other digital assets remain searchable.
- Added searchable asset/USDT buy-sell entry. Each trade is one editable/deletable history record and atomically debits one digital wallet and credits the other with quantity and USDT value. User-entered price; no live quote/API.
- Bumped the service-worker cache to v62.

- Added an example EUR wallet to the preview and made pair search select the first filtered result when the current pair is outside the query. Cache version is v63.

## 2026-11-23 — refine currency tiles and trade search
- Updated the card subtitle to list the four fixed currencies; pair search now filters cleanly to matching results. The preview includes a sample EUR wallet, while its sample installments remain unpaid.

## 2026-11-23 — remove the duplicate IRR tile
- Removed the IRR tile from the currency-card reverse side because local balances already have the toman/rial switch. Dashboard foreign currency tiles are now USDT, USD, and EUR only.
- Bumped the service-worker cache to v64.

## 2026-11-23 — long-press editing transition
- On touch devices, editable rows/cards no longer show pencil/trash controls. A ~470 ms press starts a short originating ripple, subtle screen shake/blur, and item fade/exit before the existing edit form opens. Desktop controls remain available.
- For editable items, delete is moved into the edit form; added deletion for budgets to support the same flow. Installments can be long-pressed directly from their card.
- Uses a brief CSS transform/opacity animation and respects reduced-motion. Bumped the service-worker cache to v65.

- Removed the old pencil/trash controls from editable records on both touch and pointer interfaces; press-and-hold remains the edit gesture. Bumped the cache to v66.

- Removed the empty action gutters left by the hidden controls on editable rows/cards. Cache version v67.

## 2026-11-23 — replace hold gesture with per-item menu
- Removed the long-press/shake/exit transition after the user found it awkward. Each editable item now has a three-dot button; tapping it opens a polished two-action sheet for Edit and Delete.
- Delete action invokes the existing confirmation and handling. Reduced-motion support remains. Bumped the service-worker cache to v68.

- Added the same three-dot menu to deletable rows, so the trash icon is removed throughout; when a record has no edit form yet, Edit is shown disabled and Delete remains available. Cache version v69.

## 2026-11-23 — make frequent shortcuts title/category only
- Frequent shortcuts now save only their title, transaction type, and category; saving no longer requires a filled amount or account.
- Selecting a shortcut fills its title and category only, leaving the amount and account untouched. Bumped the service-worker cache to v70.

## 2026-11-23 — expand quick actions upward from the home button
- Replaced the quick-action modal with an inline vertical speed dial that opens above the purple home button, connected by a subtle upward rail.
- Expense, income, transfer, SMS, and crypto-trade choices open their forms directly; tap the button again, outside the menu, or press Escape to close. Bumped cache to v71.

- Refined the home quick-action reveal with a softer spring and bottom-to-top cascade. Account-card swipes now use a clean, steady horizontal handoff without the previous heavy blur/fade/tilt, with smoother snap-back and reduced-motion support. Cache v72.

## 2026-11-23 — prevent account-card overlap during switching
- Reworked account switching to animate the current card out first, then render the next account as the sole card and slide it in. Removed the overlapping/drag-preview card layer that could leave the previous account visible underneath.
- Swipe gestures now track a single card and snap it back when released before the threshold; arrow and dot navigation use the same sequential handoff. Cache v73.

## 2026-11-23 — make account switching match the dashboard currency-card flip
- Replaced horizontal account-card exits with the same Y-axis 3D flip, timing curve, and duration as the toman/foreign-currency dashboard card. The next account is rendered on the reverse face, so it appears as one intentional flip instead of overlapping or lingering cards.
- Swipe gestures can track the flip and snap back below threshold; arrows and dots use the same effect. Cache v74.

## 2026-11-23 — align account flip direction and indicators
- Reversed the Y-axis rotation mapping so a swipe rotates in the direction of the finger. The selected account number, dots, and edit label now update at the point the reverse face becomes visible, rather than after the flip completes.
- Cache v75.

- Fixed the live-drag rotation sign to match the released flip animation, removing the brief reversal at the end of a swipe. Cache v76.

- Account counter and active dot now switch on the same frame that the 3D flip starts, eliminating any delayed indicator change. Cache v77.

## 2026-11-23 — password modes, PDF reports, and settings refresh
- App lock setup now offers a four-digit keypad or a native keyboard password with letters and digits; lock editing and confirmed removal are available. Existing four-digit locks remain compatible.
- Added a print-ready PDF report with financial summary, account balances, and all transaction types for the selected reporting period; available from Settings and Statistics (browser print sheet can save as PDF).
- Reorganized Settings into polished sections for personalization, security, reports/backups, and destructive actions. Cache v78.

- Simplified PDF report launching to a standalone HTML Blob tab (no document.write into the app window), preventing the report flow from disturbing the main app view. Cache v79.

- Escaped literal HTML tag openers inside the PDF builder's JavaScript source so embedded preview parsers cannot mistake report-template strings for page markup. Cache v80.

## 2026-11-23 — show PDF report in-app, refresh Tools layout
- Replaced popup PDF generation with an in-app printable report, so the preview's popup restrictions no longer block the action. The report remains visible and offers a print/save-to-PDF control.
- Reorganized Tools into grouped, polished tiles for finance, planning, and personalization. Cache v81.


## 2026-11-23 — Persian category icon suggestions and selectable color themes
- Added an offline Persian keyword-to-emoji catalog in category creation/editing; typing category names recommends relevant icons, and the searchable emoji bank lets users choose another.
- Added six saved palettes in Settings: classic lilac, pastel rose, blossom, mint, sky, and peach. Theme choice works with dark mode and migrates existing profiles safely.
- Updated the service-worker shell cache to v137.


## 2026-11-23 — add a real offline SVG category icon library
- Expanded category icons from emoji-only suggestions to a 73-item built-in line-icon library, rendered as inline SVGs with Persian search terms and name-based recommendations (including café, restaurant, groceries, transport, health, home, shopping, and more).
- Kept emoji as a separate optional picker tab. Stored vector icon IDs render throughout transaction rows, category tiles, category management, budgets, and reports; old emoji categories remain compatible.
- Updated the preview with sample café/restaurant categories and bumped the app-shell cache to v138.


## 2026-11-23 — make color themes harmonized and multi-tone
- Expanded the rose, blossom, mint, sky, and peach themes beyond a single accent: each now coordinates the page canvas, translucent header, cards, balance card, navigation, form controls, and buttons using complementary pastel hues.
- Added matching dark-mode palettes and multi-color swatches so theme previews show their coordinated palette. Cache v139.


- Increased the visual distinction of the coordinated palettes after review: stronger, still-pastel canvas and card colors with more visible complementary gradients; dark mode stays readable. Cache v140.


- Raised contrast for the dashboard balance hero and its white labels while keeping the surrounding theme vivid and pastel; mobile theme colors now follow the stronger canvas shades. Cache v141.


- Corrected the theme cascade by moving palette rules after all component styles; made the rose palette unmistakably pink/lilac/blue, strengthened all palette surfaces, and improved contrast for white dashboard labels. Cache v142.


## 2026-11-23 — editable custom colors and celebratory installment payment success
- Added a saved manual palette mode with native color controls for the page background, primary accent, and complementary color. It generates coordinated pastel surfaces and darker high-contrast hero colors; presets remain available and custom settings survive profile loading.
- Rebuilt the installment payment celebration with vivid confetti, a colorful success badge, paid amount, progress toward full settlement, upbeat completion copy, a continue button, and stronger haptics; final installments get a special payoff message.
- Bumped the service-worker app shell to v143.


- Set the preview profile to the factory-default classic lilac palette and fixed inline category SVGs without a context class to use a compact icon size (prevents chart legends from expanding to the browser's default 300×150 SVG box). Cache v144.


- Show every expense category in the on-screen donut legend, PDF charts, and exported report images; removed the image-report top-six-plus-“other” aggregation and expanded report chart colors to 20 distinct swatches. Cache v145.

## 2026-11-23
- Added an always-available global search button in the app header (also opened with Ctrl/⌘+K), with normalized Persian/Arabic digits, transaction and amount search, and results across accounts, categories, installments, debts/contacts, cheques, reminders, tasks/notes, and recurring transactions.
- Expanded transaction-page search to match account, category, date, amount, asset, and note/description fields.
- Added each category's total spending amount alongside its percentage in the dashboard/statistics donut legends and the PDF/image report category chart. Mixed-currency report percentages remain count-based and the legend shows amounts per currency rather than adding unlike currencies.
- Bumped the service-worker app shell cache to v146.

## 2026-11-23 — Theme Studio
- Expanded theme settings with five editable color roles (background, primary, complementary, card surface, text), live application preview, hex entry, and eight coordinated multi-color pastel palettes.
- Added adjustable background-gradient strength, named custom-theme saving/applying/deletion, JSON theme export/import, and WCAG-style text/button contrast feedback with one-tap contrast correction.
- Replaced the binary light/dark control with light, dark, and system-following modes; system mode tracks device appearance changes.
- Added persistent theme preferences and bumped the service-worker shell cache to v147.
- Added complementary, analogous, and triadic palette generation from the chosen primary color; named-theme saving and export/import are available alongside every built-in theme.

## 2026-11-23 — Reminder time
- Added an optional time picker to the new-reminder form, saved the time on reminder records, and displayed it in reminder cards and global-search results.
- Bumped the service-worker shell cache to v148.

## 2026-11-23 — Report chart spacing
- Reworked PDF and image-report expense legends so category amount, label, and percentage have dedicated columns beside (not over) the donut; resized/repositioned the image donut and vertically centered its legend rows to prevent collisions.
- Bumped the service-worker shell cache to v149.

## 2026-11-23 — PDF export reliability
- Reworked the PDF category chart to stack its donut above a full-width, aligned legend so amount labels cannot overlap chart lines or slices on narrow screens.
- Replaced the iOS print-only PDF button with a prebuilt multi-page A4 PDF file and a direct Files/share/download save flow; the button stays disabled until generation finishes and reports progress/errors.
- Bumped the service-worker shell cache to v150.

## 2026-11-23 — Statistics export toolbar
- Moved Excel, PDF, and image export controls into the same top row as the Back button on the statistics view.
- Removed the permanent purple highlight from Excel; all export actions now use the same neutral style, with feedback only while pressed.
- Export controls are exposed only while the statistics view is active; bumped the service-worker shell cache to v151.

## 2026-11-23 — Excel range picker parity
- Excel export now opens the same date-range selection page as PDF/image export, and the generated workbook includes only transactions inside the chosen dates.
- The settings export row explicitly resets Excel to the same neutral appearance as PDF and image, including after focus/selection.
- Bumped the service-worker shell cache to v152.

## 2026-11-23 — Text/vector PDF output
- Replaced the raster-image PDF download with the browser's native print-to-PDF flow, so report text remains selectable/searchable and SVG charts stay vector-based.
- The print layout uses the same HTML report and print stylesheet as the on-screen report preview; iPhone guidance now explains saving the print preview to Files.
- Bumped the service-worker shell cache to v153.

## 2026-11-23 — Report chart axis labels
- Shortened trend-chart ticks to compact Persian units (million `م`, thousand `ه`) and aligned the labels just before the gridline start so they cannot sit underneath the green bars.
- Applied the same axis treatment to both the vector/HTML PDF chart and the high-resolution image report.
- Bumped the service-worker shell cache to v154.

## 2026-11-23 — iOS standalone PDF fallback
- Detects when Liho is launched from the iPhone Home Screen; avoids entering the print-only full-screen CSS state when iOS suppresses the print dialog.
- Shows a clear Safari handoff and copy-link action in standalone mode; normal Safari keeps the native text/vector print-to-PDF path.
- Bumped the service-worker shell cache to v155.

## 2026-11-23 — Stable PDF filename
- Native print-to-PDF now sets the document title to the fixed `LiHo-Report` name for every report and restores the app title afterward.
- Added guidance to replace the existing `Liho-Report.pdf` in Files; iOS Safari does not expose a writable file picker, so the browser cannot silently overwrite a Files document.
- Bumped the service-worker shell cache to v156.

## 2026-11-23 — Rolling settings backup and Safari handoff
- Automatic settings backup now writes one rolling `latest` snapshot into IndexedDB (with localStorage fallback) instead of prompting Files/Share or creating another external file after every change.
- Manual JSON backup keeps the stable `liho-backup.json` name and the settings text explains replacement; iOS still requires explicit user replacement because Safari does not offer writable file handles.
- The PDF help modal now offers a direct iOS `x-safari-https` handoff attempt plus a copy-link fallback.
- Bumped the service-worker shell cache to v157.

## 2026-11-23 — One rolling automatic backup
- Replaced repeated automatic file exports with one `latest` backup record in IndexedDB, overwritten on each save (localStorage fallback); no duplicate Files documents are made by automatic backup.
- Added a restore action for the last internal snapshot; manual JSON export remains available for moving data to another device.
- Added a Safari handoff button with copy-link fallback for PDF export from Home Screen mode.
- Bumped the service-worker shell cache to v158.

## 2026-11-23 — Stable manual backup names
- Encrypted JSON backups now use `liho-encrypted-backup.json` instead of a date-stamped name; manual backup confirmations explain replacement/deletion of the prior Files copy.
- Bumped the service-worker shell cache to v159.

## 2026-11-23 — Selected-range chart caption
- Replaced the misleading fixed “last three months” trend caption with wording that reflects the selected range; when a report spans more than three calendar months it explicitly says the final three months of that selected range.
- Bumped the service-worker shell cache to v160.

## 2026-11-23 — Multi-month report picker
- Replaced date-range fields with a Persian calendar month checklist and year selector (11 recent Jalali years); users can select any set of months, including across years.
- PDF, image, and Excel reports now include only checked Jalali months; gaps between selected months are excluded. The selected month names are shown in the report header and chart buckets align to Jalali months.
- Bumped the service-worker shell cache to v161.

## 2026-11-23 — Phone-sized report image pages
- Replaced the PDF export control with a single multi-page report-image action; each PNG uses a phone portrait canvas (1170×2532) and a `page n of total` footer.
- Redesigned the first image page for readable phone layout: summary cards, trend chart, cost-category donut/legend, and transactions; continuation pages fit full-width transaction cards.
- The existing batch share flow prepares every page and sends all PNGs together to the iOS share sheet so Photos can save them in one action; the confirmation shows page count before sharing.
- Bumped the service-worker shell cache to v162.

## 2026-11-23 — آماده‌سازی پیشاپیش گزارش تصویری

- همهٔ صفحات PNG گزارش بلافاصله پس از ساخت گزارش در پس‌زمینه آماده می‌شوند؛ شمارندهٔ پیشرفت، غیرفعال‌بودن کنترل‌ها تا پایان و پیام خطای روشن افزوده شد.
- ذخیرهٔ همه، فایل‌های آماده‌شده را در یک فراخوانی Web Share می‌فرستد؛ پیام لغو/عدم پشتیبانی نیز مسیر جایگزین را روشن می‌کند.
- PNGها نام ترتیبیِ دارای شمارهٔ صفحه می‌گیرند و Canvas پس از تبدیل آزاد می‌شود؛ cache shell به v163 ارتقا یافت.

## 2026-11-23 — هماهنگ‌سازی قالب گزارش تصویری با PDF

- اصلاح برداشت قبلی: تصویرها اکنون همان قالب تأییدشدهٔ PDF را دنبال می‌کنند، نه طراحی مستقل قبلی. سربرگ سبز و طلایی، کارت‌های خلاصه، نمودار روند، دونات دسته‌ها، جدول موجودی حساب‌ها، کارت‌های تراکنش و پاورقی از همان زبان بصری PDF بازآفرینی شده‌اند.
- صفحه‌بندی برای بوم عمودی ۱۱۷۰×۲۵۳۲ انجام می‌شود؛ بخش‌های نمودار در صفحهٔ نخست و ادامهٔ تراکنش‌ها در صفحه‌های بعد می‌آیند؛ شمارهٔ صفحه حفظ شده است.
- نسخهٔ cache برنامه به v164 ارتقا یافت.

## 2026-11-23 — برش‌های هم‌اندازهٔ صفحه از خود گزارش

- خروجی تصویر از طراحی جداگانه به برش‌های پیوستهٔ DOM همان گزارش تأییدشدهٔ PDF تغییر کرد؛ تصویرها در عرض CSS گوشی رندر و با مقیاس مناسب به ۱۱۷۰×۲۵۳۲ تبدیل می‌شوند، بنابراین متنِ یک گزارش بلند کوچک‌نمایی نمی‌شود.
- برش‌ها تا حد امکان بین اجزای گزارش/کارت‌های تراکنش قرار می‌گیرند؛ هر تصویر پایین‌نویس شمارهٔ صفحه دارد. در حالت گزارش تصویری نیز خود گزارش PDF روی صفحه برای تطبیق بصری دیده می‌شود.
- cache shell به v165 ارتقا یافت.

## 2026-11-23 — سازگاری رندر تصویر و تلاش مجدد

- برای مرورگر/قاب‌هایی که Blob SVG را نمی‌خوانند، منبع SVG با data URL نیز امتحان می‌شود؛ اگر برش DOM باز هم در دسترس نباشد، مسیر Canvas سازگار به‌عنوان fallback اجرا می‌شود.
- دکمهٔ «تلاش دوباره» در خطای ساخت، اکنون واقعاً آماده‌سازی گزارش را از نو شروع می‌کند؛ شمار صفحه‌ها در صورت استفاده از fallback نیز هماهنگ می‌شود.
- cache shell به v166 ارتقا یافت.

## 2026-11-23 — مقیاس واقعیِ صفحهٔ گوشی برای هر تصویر

- علت ریزشدن متن مشخص شد: مسیر ناسازگارِ SVG به رندر Canvas فشرده برمی‌گشت. آن مسیر حذف شد.
- تصویرها اکنون در دستگاه مختصات CSS گوشی (عرض ۳۹۰ و مقیاس خروجی ۳ برابر) رندر و از گزارش به برش‌های عمودیِ پیوسته تقسیم می‌شوند؛ دیگر کل گزارش در یک تصویر جا داده یا کوچک‌نمایی نمی‌شود. هر برش ۱۱۷۰×۲۵۳۲ پیکسل است و پایین آن شماره دارد.
- پیش‌نمایش گزارش PDF در حالت خروجی تصویر همچنان دیده می‌شود؛ cache shell به v167 ارتقا یافت.

## 2026-11-23 — مسیرهای جایگزین ذخیرهٔ تصویر

- دکمهٔ «انتخاب صفحه» اکنون واقعاً پیش‌نمایش همان عکس را باز و به آن اسکرول می‌کند؛ لمس طولانی در پیش‌نمایش غیرفعال نشده است.
- پس از شکست/نبود Web Share، گزارش به صفحهٔ اول برمی‌گردد و سه مسیر روشن دارد: بازکردن PNG در صفحهٔ جدا برای Save to Photos، دانلود PNG منفرد، یا دانلود ZIP شامل همهٔ صفحه‌ها برای استخراج در Files.
- خطای لغو یا عدم پشتیبانی اشتراک‌گذاری دیگر عکس‌ها را بی‌دسترسی نمی‌گذارد؛ دکمه‌های جایگزین در حالت آماده‌سازی نیز درست غیرفعال/فعال می‌شوند.
- ZIP باینری تصاویر با CRC و ورودی‌های PNG smoke-test شد؛ cache shell به v168 ارتقا یافت.

## 2026-11-23 — یکسان‌سازی ظاهر دکمهٔ ZIP

- تأکید رنگی از انتخابگر عمومیِ آخرین دکمه به دکمهٔ ارسال همه منتقل شد؛ «دانلود همه در ZIP» اکنون قاب و ظاهر عادیِ هم‌ردیف‌هایش را دارد.
- cache shell به v169 ارتقا یافت.

## 2026-11-23 — بازخورد فشاری دکمه‌ها

- دکمهٔ «ارسال همه به گالری» دیگر بنفشِ ثابت نیست؛ همهٔ دکمه‌های ابزار تصویر در حالت عادی هم‌ظاهرند و هنگام لمس فقط برای لحظه‌ای بنفش می‌شوند، سپس به حالت عادی بازمی‌گردند.
- همین بازخورد فشاری در تم تیره نیز اعمال شد؛ cache shell به v170 ارتقا یافت.

# Liho — changes prepared for GitHub

## Latest update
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

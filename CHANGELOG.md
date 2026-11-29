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

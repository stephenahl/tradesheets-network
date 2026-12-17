# Sheets-native automation Pro tier (Apps Script) — scouting brief
Researcher, 2026-12-17 (Thursday scouting). Idea from 2026-12-15 n8n brief: sell a "Pro" Google Sheets version of each manager with built-in Apps Script buttons (email invoice as PDF, weekly summary, overdue reminders).

**Score: 17/25, parked (below 18).** Etsy pages opened: 4 (one at a time). $0 spent.

## Demand signals (paying buyers)
- **Best proof found:** Etsy 1548726872 "Google Sheets Automatic Invoice Template (PDF Creation)", SpreadsheetWise (UK): Apps Script builds the invoice, emails it as a PDF, logs it to a statement sheet. $13.89, **25 reviews, 4.8**, 218 favorites, shop ~3k sales / 3 years. Sheets only, "NOT COMPATIBLE with Microsoft EXCEL". Visible reviews (5 of 25) praise clear instructions; none mention permission warnings. (Stored page copy dated 2026-09-30.)
- Etsy 1793831975 invoice generator (ZenAndSensibility, shop 1.8k sales) $12, emails PDF invoices, **0 listing reviews**; does not say it uses a script.
- Etsy search "script google sheet" (8 cards, 5,000+ with ads): Apps Script items at $119.99 (B2B inventory reorder mini-app), $12.99 (automated roadmap), $29 (10 Apps Script templates); **none show review counts**.
- Etsy search "google apps script": only script item is a GAD-7 form at $5.99 with 9 reviews (medical, auto-kill category). The big sellers on that page (Life Planner 11.2k, ADHD Planner 3.3k counts) are formula-only Sheets planners, not scripts.
- Gumroad "Automated Google Sheets Template" (sheetsautomation) $14.99: no ratings or sales shown. Product Hunt "Auto-Invoice Generator for Google Sheets" (Gumroad): 3 upvotes, no reviews.
- Fiverr/Upwork: dozens of "I will automate your Google Sheets with Apps Script" gigs; buyers pay for custom setup (service = Stephen's time, auto-kill, same as n8n).

## Competition and price
$12-$15 for a single scripted template; $29 for script packs; $120 for a niche B2B mini-app with no visible sales. Formula-only templates at $4-$8 get far more reviews.

## Buyer friction (the main risk)
- A copied sheet with a bound script makes every buyer click through Google's **"This app isn't verified"** warning (Google Developers forum, 2026-10-29: a template seller stopped for exactly this reason; no answer given; the official fix is an Editor add-on with OAuth verification and Marketplace listing, which is a much bigger project). Expect refunds/1-star reviews from non-technical trades buyers.
- Sheets only: our managers sell as Excel + Sheets; the Pro tier would not work for Excel buyers.
- Testing needs a real Google account to run and authorize the script. Builder/QA in the cloud cannot do that; Stephen would have to test each one (his time).

## Score (VENTURES.md rubric)
| Factor | Score | Why |
|---|---|---|
| Proof of paying buyers | 2 | One scripted listing with 25 reviews; others 0 visible |
| Margin | 5 | Digital, ~87% |
| AI can do the work | 3 | Claude writes the script; authorization/testing needs a human Google account |
| Reuses what we have | 4 | Existing managers and listings; but Etsy channel is stopped |
| Fast, cheap test | 3 | $0, but needs Stephen to test and Etsy restart |
| **Total** | **17** | Parked |

## Recommendation
Park (confidence: medium). Proof is thin and the unverified-app warning is a real conversion and review risk for trade buyers. If Etsy restarts and a manager sells, a cheaper test is one **script-free** "invoice tab" (formula invoice + File > Download PDF) inside the existing manager, which avoids the warning entirely.

## New idea found
- **Dark-mode / ADHD life planner in Google Sheets** (budget + habits + to-do). Etsy cards: 11.2k and 3.3k counts at $7-$8 (likely shop or listing review counts, not checked). Proven high-volume, outside trades, same spreadsheet skill; very crowded and still the Etsy channel. Unscored.

## Sources
- https://www.etsy.com/listing/1548726872/google-sheets-automatic-invoice-template
- https://www.etsy.com/listing/1793831975
- https://www.etsy.com/market/script_google_sheet
- https://www.etsy.com/market/google_apps_script
- https://sheetsautomation.gumroad.com/l/bcjmc
- https://www.producthunt.com/products/auto-invoice-generator-for-google-sheets/reviews
- https://discuss.google.dev/t/secure-distribution-of-google-sheets-templates-with-apps-script-oauth-verification/409342
- https://developers.google.com/apps-script/guides/client-verification
- https://fiverr.com/leveluplabpro/automate-your-google-sheets-with-apps-script

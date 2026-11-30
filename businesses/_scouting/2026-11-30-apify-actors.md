# Scouting brief: paid "Actors" on the Apify Store

Strategist, 2026-11-30 (new-channel check after the Etsy hard check). Cost $0. Pages read by web fetch; nothing signed up, nothing published.

## The idea
Claude writes small data tools ("Actors") that run on Apify's marketplace and charge per result. Apify brings the buyers and handles billing.

## Facts from Apify's own pages
- Developer gets 80% of user fees minus platform usage costs. https://docs.apify.com/actors/monetize
- Payout needs identity, address and tax verification first; minimum $20 (PayPal/Wise), $100 other methods. https://docs.apify.com/legal/store-publishing-terms-and-conditions and https://docs.apify.com/actors/monetize/monthly-payouts.md
- Upkeep: an Actor faulty for 30 days can be deprecated; issues need action within 14 days (publishing terms, same link).
- The publisher indemnifies Apify against third-party claims from published Actors. https://docs.apify.com/legal/general-terms-and-conditions
- No ban on AI-written code found in the pages read. Accounts must be created by a human (general terms).
- Creator plan: $500 of test usage for 6 months. Plan price and free-plan limits: not read (pricing page fetch not permitted).

## Earnings evidence (third party, not verified)
- One new developer, 24 Actors, Aug 19 to Nov 13: $622 "profit" by his table (may be before Apify's 20%). The top 2 (ad-library scrapers) made 91% through Oct 21; 12 of the other 20 made $0 in Sep-Oct. https://dev.to/fade97/three-months-of-selling-scrapers-on-the-apify-store-with-the-real-numbers-5fd0
- A crawl of the top 900 Actors estimates a $14/month median among earners (estimate, not payouts). https://dev.to/nikita_iakovlev_415524c19/i-measured-900-apify-actors-and-got-the-price-wrong-by-100x-heres-the-corrected-data-3418
- Competition: 100,000+ Actors (Apify press release as relayed 11-14). https://news.sulat.com/2026/11/14/apify-marketplace-breach/ . The same article reports a 11-09/10 account breach.

## The low-legal-risk version (official government open data only)
Six building-permit and contractor-license Actors read 11-30: **1 to 8 total users each, 0 to 2 monthly users, 0 reviews**, priced about $1-5 per 1,000 records.
- https://apify.com/alpine-data/us-building-permits
- https://apify.com/spriggs-data/us-contractor-license-lookup
- https://apify.com/transparent_meteorite/contractor-license-lookup
- https://apify.com/scrapesage/us-building-permits-scraper
- https://apify.com/cblu/us-building-permits-scraper
- https://apify.com/larkmoor/us-building-permits

## Score (low-risk version)
| Factor | Score | Why |
|---|---|---|
| Proof of paying buyers | 2 | Public-data listings show almost no users; money seen is in commercial-site scrapers |
| Margin | 4 | 80% minus compute |
| AI can do the work | 4 | Code and fixes; needs an Apify token from Stephen |
| Reuses what we have | 1 | Only the agents |
| Fast, cheap test | 4 | No publishing fee seen; free-plan limits unread |
| **Total** | **15/25** | **Below 18: do not launch** |

The higher-earning version (scraping ad libraries, job boards, social sites) was not scored: it carries site-terms and legal risk plus the indemnity above, which the VENTURES auto-kill covers.

## Recommendation
Park it (confidence: medium; only 6 public-data listings sampled, two niches). Revisit only with evidence of a public-data Actor with real monthly users.

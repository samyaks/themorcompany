# How accounting and tax firms get found on Google and AI assistants in 2026


Most small businesses still find their accountant through a referral, but nearly half vet firms online first and look for proof of industry specialization, which is exactly what AI assistants surface when someone asks for "a CPA for restaurants near me". A firm that publishes niche pages, shows verifiable credentials, keeps its Google profile and directory listings consistent, and builds a compliant review program will be on the shortlist.

## The short answer

- **Referrals start, online vetting decides.** 52% of accounting buyers name referrals as their first source, 48% start with online vetting, and 58% look online for evidence of industry specialization ([ClearlyRated 2025](https://go.clearlyrated.com/hubfs/Accounting/2025_Accounting_Assets/2025-Accounting-Buyer-Insights-Report.pdf), 497 accounting clients).
- **The shortlist is set early.** 63% of buyers begin with a "day-one list" of firms, and 96% of those pick from it (same report).
- **Reputation and niche win.** Buyers' top selection factors were reputation (54%), industry expertise (46%) and range of services (44%) ([ClearlyRated 2026](https://go.clearlyrated.com/hubfs/Accounting/2026%20Accounting%20Buyer%20Insights%20Report/2026%20Accounting%20Buyer%20Insights%20Report%20062026.pdf)).
- **Low ratings mean invisibility in AI.** In SOCi's 2026 index, brands with average ratings around 3.4 stars and review response rates under 5% were "effectively invisible" in AI recommendations ([Search Engine Land](https://searchengineland.com/ai-local-visibility-report-2026-468085)).

## How small businesses choose an accountant now

57% of small and mid-size businesses found their current accountant through a peer referral, and only 3% through advertising ([CPA Practice Advisor, Aug 2025](https://www.cpapracticeadvisor.com/2025/08/19/survey-of-smbs-shows-how-they-choose-and-evaluate-their-accounting-firm/167532/), a survey commissioned by TaxDome). But a referral is now checked online, and an AI assistant is increasingly part of that check: 45% of US consumers use ChatGPT or other AI tools for local recommendations ([BrightLocal, Feb 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)).

The market is large and professional. In the 2025 filing season, tax professionals e-filed 87.9 million returns, compared with 67.1 million self-prepared ([IRS](https://www.irs.gov/newsroom/filing-season-statistics-for-week-ending-dec-26-2025)).

## Where AI assistants get answers about accountants

AI tools read your website, your Google Business Profile and listings. Google's AI Mode and AI Overviews lean heavily on Google profiles, while ChatGPT barely uses them and relies on websites and directories ([BrightLocal, Sep 2026](https://www.brightlocal.com/research/local-ai-visibility-study/)). Accountants also have official directories that let people verify credentials:

- **IRS Directory of Federal Tax Return Preparers** lists preparers with IRS-recognized credentials or an Annual Filing Season Program record ([IRS](https://www.irs.gov/tax-professionals/choosing-a-tax-professional)).
- **CPAverify** carries CPA licensing data sent by state boards ([CPAverify](https://cpaverify.org/)).

Because buyers look for specialization, a page that says "we do bookkeeping and tax for dental practices in \[city\]" gives both people and AI a clear reason to name you.

## The checklist

### This week

- [ ] Claim and verify your Google Business Profile with the most specific primary category (Certified public accountant, Accountant, Tax preparation service, Bookkeeping service).
- [ ] Check that every CPA and EA at the firm appears correctly in CPAverify and the IRS directory.
- [ ] Set seasonal hours on Google for tax season and holidays.
- [ ] Claim Bing Places and Apple Business with identical name, address and phone.

### This month

- [ ] Build one page per niche you serve (for example contractors, restaurants, dental practices, real estate investors) and per main service (tax prep, bookkeeping, payroll, advisory, entity setup).
- [ ] Publish fees or fee ranges where you can; Circular 230 allows fee schedules if you honor them for a set period (see Rules).
- [ ] Add a bio for each professional with credentials, licenses and the industries they serve.
- [ ] Add AccountingService structured data with hasCredential (example below).

### Ongoing

- [ ] Ask every client for a review after a filing or a closed project, with a direct link. Ask everyone, offer nothing for it.
- [ ] Reply to reviews without revealing client details.
- [ ] Refresh niche pages with each year's tax changes that affect that industry.

## Structured data to add

Use AccountingService, which sits under FinancialService and LocalBusiness ([schema.org](https://schema.org/AccountingService)). hasCredential can describe CPA or EA credentials for the firm or each person ([schema.org](https://schema.org/hasCredential)). Google requires only name and address and recommends geo, openingHoursSpecification, priceRange, telephone and url ([Google](https://developers.google.com/search/docs/appearance/structured-data/local-business)).

```json
{
  "@context": "https://schema.org",
  "@type": "AccountingService",
  "name": "Example Tax & Advisory",
  "url": "https://www.example.com",
  "telephone": "+1-555-555-0100",
  "address": {"@type": "PostalAddress", "streetAddress": "900 Main St", "addressLocality": "Springfield", "addressRegion": "CA", "postalCode": "90000"},
  "knowsAbout": ["Small business tax", "Bookkeeping for restaurants", "S corporation elections"],
  "hasCredential": {"@type": "EducationalOccupationalCredential", "credentialCategory": "Certified Public Accountant"}
}
```

## AI crawler access and llms.txt

Make sure robots.txt doesn't block OAI-SearchBot (ChatGPT search) ([OpenAI](https://developers.openai.com/api/docs/bots)), PerplexityBot ([Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md)) or Claude-SearchBot ([Anthropic](https://support.claude.com/en/articles/8896518)).

An llms.txt file is optional. Google says its search ignores it and that no special markup is needed for AI features ([Google](https://developers.google.com/search/docs/appearance/ai-features)).

## Rules to follow

- **Circular 230 governs tax practitioners' advertising.** It bans false, fraudulent, coercive, misleading or deceptive statements; bars enrolled agents and others from using the word "certified"; allows fee schedules if you honor the rates for a minimum period; and requires keeping copies of ads and recipient lists for 36 months ([IRS Circular 230, §10.30](https://www.irs.gov/pub/irs-pdf/pcir230.pdf)).
- **State boards regulate CPA advertising.** For example, Kansas bars false, misleading or deceptive CPA advertising and applies the AICPA Code to decide violations ([K.A.R. 74-5-403](https://www.law.cornell.edu/regulations/kansas/K-A-R-74-5-403)). Check your own state board.
- **No fake or bought reviews.** The FTC bans fake reviews and incentives tied to positive reviews ([FTC](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)), and Google bans any incentive for a review ([Google](https://support.google.com/contributionpolicy/answer/7400114?hl=en)).
- **Client confidentiality.** Never confirm or discuss a client's affairs in a review reply.

## Example (illustrative)

A four-person firm serves mostly restaurants and contractors, but its website says only "tax and accounting for individuals and businesses". It has 9 Google reviews, and one partner's CPAverify record lists an old firm name.

The firm writes pages for restaurant and contractor accounting, posts a starting fee for business returns, fixes the CPAverify record, adds AccountingService markup with credentials, and asks every client for a review after the spring deadline. A restaurant owner who asks an AI assistant for "an accountant who knows restaurants" now has a clear match.

## FAQ

**How do I get my accounting firm recommended by AI assistants?** Publish pages for the industries and services you specialize in, keep your Google profile and listings consistent, make sure AI search crawlers can read your site, and build steady reviews. 58% of buyers look for evidence of industry specialization online ([ClearlyRated](https://go.clearlyrated.com/hubfs/Accounting/2025_Accounting_Assets/2025-Accounting-Buyer-Insights-Report.pdf)).

**Can an enrolled agent advertise as "certified"?** No. Circular 230 bars enrolled agents and others from describing themselves as "certified" ([IRS](https://www.irs.gov/pub/irs-pdf/pcir230.pdf)).

**Should accountants post their fees?** It helps buyers compare. Circular 230 allows published fee schedules if you honor the rates for a minimum period.

**Do clients really check reviews for accountants?** Yes. Reputation is the top selection factor for 54% of buyers ([ClearlyRated 2026](https://go.clearlyrated.com/hubfs/Accounting/2026%20Accounting%20Buyer%20Insights%20Report/2026%20Accounting%20Buyer%20Insights%20Report%20062026.pdf)).

**What schema should an accounting firm use?** AccountingService, with hasCredential for CPA or EA credentials ([schema.org](https://schema.org/AccountingService)).

**Where can clients verify my credentials?** CPAverify for CPAs and the IRS Directory of Federal Tax Return Preparers for credentialed preparers. Make sure your records there are current.

## Sources

All pages read November 2026. Commissioned and vendor studies are marked in the text and are directional.

- [ClearlyRated 2025 Accounting Buyer Insights](https://go.clearlyrated.com/hubfs/Accounting/2025_Accounting_Assets/2025-Accounting-Buyer-Insights-Report.pdf)
- [ClearlyRated 2026 Accounting Buyer Insights](https://go.clearlyrated.com/hubfs/Accounting/2026%20Accounting%20Buyer%20Insights%20Report/2026%20Accounting%20Buyer%20Insights%20Report%20062026.pdf)
- [CPA Practice Advisor: how SMBs choose an accounting firm](https://www.cpapracticeadvisor.com/2025/08/19/survey-of-smbs-shows-how-they-choose-and-evaluate-their-accounting-firm/167532/)
- [IRS filing season statistics](https://www.irs.gov/newsroom/filing-season-statistics-for-week-ending-dec-26-2025)
- [IRS: choosing a tax professional](https://www.irs.gov/tax-professionals/choosing-a-tax-professional)
- [CPAverify](https://cpaverify.org/)
- [Search Engine Land: SOCi 2026 local AI visibility](https://searchengineland.com/ai-local-visibility-report-2026-468085)
- [BrightLocal Local Consumer Review Survey 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)
- [BrightLocal local AI visibility study](https://www.brightlocal.com/research/local-ai-visibility-study/)
- [IRS Circular 230](https://www.irs.gov/pub/irs-pdf/pcir230.pdf)
- [Kansas K.A.R. 74-5-403](https://www.law.cornell.edu/regulations/kansas/K-A-R-74-5-403)
- [schema.org AccountingService](https://schema.org/AccountingService)
- [FTC final rule on fake reviews](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)

# How small law firms get found on Google and AI search in 2026


People still find lawyers through referrals and Google, but a fast-growing share asks ChatGPT, and AI answers about lawyers lean heavily on legal directories such as Justia, Super Lawyers, Avvo and Lawyers.com. A small firm that keeps those directory profiles complete, publishes practice-area pages that answer real client questions, and calls back fast will show up and get hired, as long as its reviews and claims follow its state's advertising rules.

## The short answer

- **ChatGPT use for finding lawyers has tripled.** In a survey of 1,052 people, 28.1% would use ChatGPT to research a lawyer, up from 9% in 2023; 86.7% would use Google, and 94% of ChatGPT users would also use Google ([Attorney at Work, 2025](https://attorneyatwork.com/how-clients-find-lawyers-in-2025-and-what-it-means-for-your-firm)).
- **Directories dominate AI answers.** In 18,900 Perplexity citations about law firms, a directory was the first-cited source in 77.8% of answers, and Justia appeared in 66% of answers ([InterCore, Jul 2026](https://intercore.net/research/state-of-ai-search-visibility-for-law-firms-2026), a vendor study).
- **AI tools disagree with each other.** Across 38,173 answers, ChatGPT and Perplexity named overlapping firms only about 6% of the time ([Forward Push, Jun 2026](https://forwardpush.com/insights/google-ranks-ai-recommends-law-firm-search-study/), a vendor study). Being present in many sources matters more than ranking first in one.
- **Speed still wins.** 72% of people won't wait more than 24 hours for a callback, and over half won't choose a firm rated under 4 stars ([Scorpion via Localogy, Oct 2025](https://www.localogy.com/2025/10/scorpion-uncovers-how-consumers-find-lawyers-in-2025/), a vendor survey of 3,000).

## How clients choose a lawyer now

Referrals start many searches, but people check online before they call. 74% research a firm online after getting a personal recommendation, and 57% rank online reviews above word of mouth as the top deciding factor ([Scorpion via Localogy](https://www.localogy.com/2025/10/scorpion-uncovers-how-consumers-find-lawyers-in-2025/)). After Google and ChatGPT, people also use Facebook (24.7%), Yelp (24.3%), YouTube (20.4%) and Reddit (20.1%) to research lawyers ([Attorney at Work](https://attorneyatwork.com/how-clients-find-lawyers-in-2025-and-what-it-means-for-your-firm)).

## Where AI assistants get answers about lawyers

| Source | Share of Perplexity citations about law firms ([InterCore](https://intercore.net/research/state-of-ai-search-visibility-for-law-firms-2026)) |
| --- | --- |
| Justia | 9.7% |
| Super Lawyers | 8.1% |
| Firm websites | 7.5% (a floor) |
| Avvo | 5.7% |
| Lawyers.com | 5.7% |
| FindLaw | 2.2% |

In the Forward Push study, 96% of Perplexity answers cited a directory and 68% cited a firm's own website, while Gemini named specific firms in only about 12% of answers ([Forward Push](https://forwardpush.com/insights/google-ranks-ai-recommends-law-firm-search-study/)). Google's AI Mode and AI Overviews also draw on Google Business Profiles ([BrightLocal, Sep 2026](https://www.brightlocal.com/research/local-ai-visibility-study/)). The pattern: directories decide which firms are named; your website explains why.

## The checklist

### This week

- [ ] Claim and verify your Google Business Profile with the most specific primary category (for example Family law attorney, Personal injury attorney, Estate planning attorney).
- [ ] Claim and complete your profiles on Justia, Avvo, Lawyers.com, FindLaw, Super Lawyers (if selected) and your state bar directory, with identical firm name, address, phone and practice areas.
- [ ] Claim Bing Places and Apple Business so ChatGPT's search, Copilot and Siri see the same details.
- [ ] Set a callback promise you can keep, under 24 hours, and route after-hours calls to an answering service or intake form.

### This month

- [ ] Build one page per practice area and, if you serve several counties, per county. Answer the questions clients actually ask: cost and fee structure, timelines, what to bring to a first consultation, what happens next.
- [ ] Add a bio page for each lawyer with bar admissions, education and any certifications.
- [ ] Add LegalService structured data (example below).
- [ ] Start a steady review program: ask every client whose matter has closed, in a way your state's rules allow.

### Ongoing

- [ ] Reply to reviews without revealing confidential client information.
- [ ] Keep directory profiles current when a lawyer joins or leaves.
- [ ] Answer questions on Avvo or Justia if your bar permits it; those answers are pages AI tools can read.
- [ ] Consider Google Local Services Ads, which for lawyers include state bar license checks for each lawyer ([Google](https://support.google.com/localservices/answer/12174778?hl=en&co=GENIE.CountryCode%3DUS)).

## Structured data to add

Use LegalService, which sits under LocalBusiness. The older Attorney type is deprecated because "LegalService is more inclusive and less ambiguous" ([schema.org](https://schema.org/Attorney)). Google requires only name and address and recommends geo, openingHoursSpecification, priceRange, telephone and url ([Google](https://developers.google.com/search/docs/appearance/structured-data/local-business)).

```json
{
  "@context": "https://schema.org",
  "@type": "LegalService",
  "name": "Example Family Law Group",
  "url": "https://www.example.com",
  "telephone": "+1-555-555-0100",
  "address": {"@type": "PostalAddress", "streetAddress": "400 Main St", "addressLocality": "Springfield", "addressRegion": "CA", "postalCode": "90000"},
  "geo": {"@type": "GeoCoordinates", "latitude": 37.12345, "longitude": -122.12345},
  "areaServed": ["Springfield County", "Shelby County"],
  "knowsAbout": ["Divorce", "Child custody", "Spousal support"],
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "09:00", "closes": "17:30"}]
}
```

## AI crawler access and llms.txt

Check that robots.txt doesn't block OAI-SearchBot (ChatGPT search) ([OpenAI](https://developers.openai.com/api/docs/bots)), PerplexityBot ([Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md)) or Claude-SearchBot ([Anthropic](https://support.claude.com/en/articles/8896518)). Training crawlers like GPTBot and ClaudeBot are a separate decision.

An llms.txt file is optional. Google says its search ignores it ([Google](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)) and that no special markup is needed for AI Overviews or AI Mode ([Google](https://developers.google.com/search/docs/appearance/ai-features)).

## Rules to follow

Lawyer advertising is regulated state by state. Check your own state's rules before you publish reviews, results or the word "specialist". Florida's rules are a useful example of how strict they can be ([Florida Bar handbook, Dec 2025](https://www-media.floridabar.org/uploads/2025/12/Handbook-2025-Approved-by-SCA-12-10-25.pdf)):

- **Testimonials** need the client's informed consent; the lawyer can't write them or pay for them; and claims about results need a disclaimer.
- **Specialist claims** are limited: only individual lawyers, not firms, may claim board certification, and other expertise claims must be objectively verifiable.
- **Past results** must be factually verifiable.
- **Filing:** many ads must be filed with the bar before use, though websites are exempt.

Two federal rules also apply to every firm. The FTC bans fake reviews and incentives tied to positive reviews ([FTC](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)), and Google bans incentives for any review and asking only happy clients ([Google](https://support.google.com/contributionpolicy/answer/7400114?hl=en)). Never reveal client confidences in a review reply.

## Example (illustrative)

A three-lawyer estate planning firm ranks well on Google but never appears when people ask ChatGPT for an estate planning lawyer in its county. Its Justia profile is unclaimed, Avvo lists a lawyer who retired, and its website has one "Practice Areas" page.

The firm claims Justia and Lawyers.com, fixes Avvo, adds bar directory links, and writes pages on wills, trusts, probate and what a first consultation costs. Every source AI tools lean on now describes the firm the same way.

## FAQ

**How do I get my law firm to show up in ChatGPT?** Complete and keep consistent your profiles on Justia, Avvo, Super Lawyers, Lawyers.com, FindLaw and your state bar directory, list your firm on Bing Places, and publish practice-area pages that answer common client questions. Directories were the first source in 77.8% of Perplexity's law firm answers in one study ([InterCore](https://intercore.net/research/state-of-ai-search-visibility-for-law-firms-2026)).

**Which legal directories matter most for AI search?** In 2026 studies, Justia, Super Lawyers, Avvo and Lawyers.com were cited most often, with FindLaw behind them.

**Can a law firm ask clients for Google reviews?** Yes, if you ask all clients without incentives and follow your state's testimonial rules. Some states add conditions, such as requiring the client's informed consent.

**Can I call my firm "specialists" or "experts"?** Only within your state's rules. In Florida, only individual board-certified lawyers can claim certification, and other expertise claims must be objectively verifiable.

**What schema should a law firm website use?** LegalService, with name, address, phone, hours, geo coordinates and areaServed. The Attorney type is deprecated ([schema.org](https://schema.org/Attorney)).

**How fast should a law firm return calls?** Within 24 hours at most; 72% of people won't wait longer ([Scorpion via Localogy](https://www.localogy.com/2025/10/scorpion-uncovers-how-consumers-find-lawyers-in-2025/)).

## Sources

All pages read November 2026. Vendor studies are marked in the text and are directional. This paper is not legal advice about advertising rules.

- [Attorney at Work: how clients find lawyers in 2025](https://attorneyatwork.com/how-clients-find-lawyers-in-2025-and-what-it-means-for-your-firm)
- [Scorpion survey via Localogy](https://www.localogy.com/2025/10/scorpion-uncovers-how-consumers-find-lawyers-in-2025/)
- [InterCore: AI search visibility for law firms 2026](https://intercore.net/research/state-of-ai-search-visibility-for-law-firms-2026)
- [Forward Push: Google ranks, AI recommends](https://forwardpush.com/insights/google-ranks-ai-recommends-law-firm-search-study/)
- [BrightLocal local AI visibility study](https://www.brightlocal.com/research/local-ai-visibility-study/)
- [Florida Bar lawyer advertising handbook, Dec 2025](https://www-media.floridabar.org/uploads/2025/12/Handbook-2025-Approved-by-SCA-12-10-25.pdf)
- [schema.org Attorney (deprecated)](https://schema.org/Attorney)
- [Google: LocalBusiness structured data](https://developers.google.com/search/docs/appearance/structured-data/local-business)
- [Google: AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- [Google Local Services Ads checks by category](https://support.google.com/localservices/answer/12174778?hl=en&co=GENIE.CountryCode%3DUS)
- [FTC final rule on fake reviews](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)
- [Google Maps review policy](https://support.google.com/contributionpolicy/answer/7400114?hl=en)

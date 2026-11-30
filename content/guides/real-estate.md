# How real estate agents get found online and in AI answers in 2026


Most buyers and sellers still hire an agent, and online research now shapes how many of those relationships begin, with AI assistants quoting Zillow, U.S. News and Reddit when people ask who to hire. Agents who keep complete portal profiles with closed-sale reviews, publish neighborhood pages only a local expert could write, and keep every ad compliant with license and fair-housing rules will be the names that come up.

## The short answer

- **Agents still win most deals.** 88% of buyers and 91% of sellers used an agent in transactions from July 2024 to June 2025, and for-sale-by-owner fell to a record low of 5% ([NAR, Nov 2025](https://www.nar.realtor/news/economists-outlook/top-10-takeaways-from-nars-2025-profile-of-home-buyers-and-sellers)).
- **Online research decides who gets the call.** 36% of sellers now find agents through online channels, up from 15% in 2018, and 47% of buyers and 59% of sellers hired the first agent they spoke with ([Zillow, Dec 2025](https://zillow.mediaroom.com/2025-12-30-Zillow-report-Online-research-now-shapes-how-most-agent-relationships-begin)).
- **AI quotes portals, not agent sites.** In a test of Perplexity's real estate answers in 10 metros, the most-cited sites were Zillow, U.S. News real estate and Reddit, and portals and brokerages supplied 66 of 174 citations ([Avante, Jul 2026](https://avantevisibility.com/research/ai-visibility-index), a vendor study).
- **AI use for local recommendations is mainstream.** 45% of US consumers now use ChatGPT or other AI tools for local recommendations, up from 6% a year earlier ([BrightLocal, Feb 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)).

## How buyers and sellers choose an agent now

Referrals still matter most, but a referral now gets checked online. 33% of buyers say online research was key in choosing an agent ([Zillow](https://zillow.mediaroom.com/2025-12-30-Zillow-report-Online-research-now-shapes-how-most-agent-relationships-begin)). Because so many people hire the first agent they talk to, the agent whose name shows up first, looks credible and answers fast usually gets the business.

First-time buyers were 21% of buyers in the 2025 profile, with a median age of 40 ([NAR](https://www.nar.realtor/news/economists-outlook/top-10-takeaways-from-nars-2025-profile-of-home-buyers-and-sellers)). These buyers research heavily before they talk to anyone.

## Where AI assistants get answers about agents

Portals dominate. Zillow and Realtor.com agent profiles, brokerage pages, U.S. News and Reddit threads are the pages AI tools cite ([Avante](https://avantevisibility.com/research/ai-visibility-index)). In the same test, 92% of listed agents did not appear in the first five recommendations, which shows how concentrated AI answers are. For review sources, Facebook and Yelp were the most common for real estate agents on Bing Places, which ChatGPT's search reportedly relies on ([Whitespark, Aug 2025](https://whitespark.ca/blog/want-to-rank-in-chatgpt-focus-on-these-review-sites-new-research/); [Search Engine Land](https://searchengineland.com/how-does-chatgpt-conduct-local-searches-454894)).

Google's AI Mode and AI Overviews also draw on Google Business Profiles ([BrightLocal, Sep 2026](https://www.brightlocal.com/research/local-ai-visibility-study/)), so agents with a verified profile and recent reviews have an edge there.

## The checklist

### This week

- [ ] Claim and complete your Zillow and Realtor.com agent profiles with photo, bio, service areas, license number and recent closed sales.
- [ ] Ask your last ten closed clients for a review on Zillow or Google.
- [ ] Claim and verify your Google Business Profile (Real estate agent) if you have an office or can verify as a service-area business.
- [ ] Make your name, brokerage, phone and service areas identical across Zillow, Realtor.com, Homes.com, Google, Facebook and your website.

### This month

- [ ] Write one page per neighborhood or town you serve: recent sales trends in your own words, schools, commute, what buyers ask you most. Cite the data you use.
- [ ] Publish a "How I work with sellers" and a "How I work with buyers" page that explains fees, timelines and what to expect.
- [ ] Add RealEstateAgent structured data (example below).
- [ ] Answer local questions honestly on Reddit or Nextdoor under your real name where the community allows it.

### Ongoing

- [ ] Ask every client for a review at closing.
- [ ] Update neighborhood pages each quarter.
- [ ] Reply to every review.
- [ ] Audit every ad and social post for license and brokerage disclosures and fair-housing wording (see Rules).

## Structured data to add

Use RealEstateAgent, a LocalBusiness subtype ([schema.org](https://schema.org/RealEstateAgent)). Google requires only name and address and recommends geo, openingHoursSpecification, priceRange, telephone and url ([Google](https://developers.google.com/search/docs/appearance/structured-data/local-business)).

```json
{
  "@context": "https://schema.org",
  "@type": "RealEstateAgent",
  "name": "Jordan Example, Example Realty",
  "url": "https://www.example.com",
  "telephone": "+1-555-555-0100",
  "address": {"@type": "PostalAddress", "streetAddress": "800 Main St", "addressLocality": "Springfield", "addressRegion": "CA", "postalCode": "90000"},
  "areaServed": ["Springfield", "Shelbyville", "Capital City"],
  "knowsAbout": ["First-time buyers", "Condos", "Relocation"]
}
```

## AI crawler access and llms.txt

Make sure robots.txt doesn't block OAI-SearchBot (ChatGPT search) ([OpenAI](https://developers.openai.com/api/docs/bots)), PerplexityBot ([Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md)) or Claude-SearchBot ([Anthropic](https://support.claude.com/en/articles/8896518)). Some brokerage-provided sites block bots broadly; ask your provider.

An llms.txt file is optional. Google says its search ignores it ([Google](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)).

## Rules to follow

- **Fair housing applies to every ad.** Federal rules bar any ad indicating a preference, limitation or discrimination based on race, color, religion, sex, handicap, familial status or national origin, including choosing media to keep housing information from certain groups ([24 CFR 100.75](https://www.govinfo.gov/content/pkg/CFR-2019-title24-vol1/pdf/CFR-2019-title24-vol1-sec100-75.pdf)). Describe the home, not who should live there.
- **Show your brokerage.** NAR's Standard of Practice 12-5 requires the firm name to appear in a reasonable and readily apparent way, and a team name alone isn't enough ([NAR](https://www.nar.realtor/magazine/real-estate-news/law-and-ethics/advertising-no-team-is-an-island)).
- **Show your license where your state requires it.** California requires the license number and responsible broker's name on first-point-of-contact materials, including websites and electronic ads ([10 CCR 2773](https://regulations.justia.com/states/california/title-10/chapter-6/article-9/section-2773)).
- **No fake or bought reviews.** The FTC bans fake reviews and incentives tied to positive reviews ([FTC](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)).

## Example (illustrative)

An agent with 40 closings a year gets most business from referrals, but their Zillow profile shows six reviews and no recent sales, and their website has a single IDX search page.

The agent asks every client from the past two years for a Zillow review, fills in recent sales, writes pages on the three neighborhoods where they sell most, and adds RealEstateAgent markup. When a referred seller looks the agent up, or asks an AI assistant who sells homes in that neighborhood, the portals AI quotes now show that track record.

## FAQ

**How do I show up when people ask ChatGPT for a real estate agent?** Keep complete, reviewed profiles on Zillow and Realtor.com, which AI tools cite most, and publish neighborhood pages on your own site that AI search crawlers can read.

**Do online reviews matter for real estate agents?** Yes. Online research now shapes how most agent relationships begin, and 47% of buyers and 59% of sellers hire the first agent they talk to ([Zillow](https://zillow.mediaroom.com/2025-12-30-Zillow-report-Online-research-now-shapes-how-most-agent-relationships-begin)).

**Should a real estate agent have a Google Business Profile?** Yes, if you can verify one. Google's AI Mode and AI Overviews draw heavily on Google profiles.

**What schema should an agent's website use?** RealEstateAgent, with name, address, phone and the areas you serve ([schema.org](https://schema.org/RealEstateAgent)).

**What can't I say in a listing or ad?** Anything that signals a preference for or against people based on race, color, religion, sex, disability, familial status or national origin. Describe the property and its features instead.

**Do I need my license number on my website?** In many states, yes. California requires it on websites and electronic ads, along with the responsible broker's name.

## Sources

All pages read November 2026. Vendor studies are marked in the text and are directional.

- [NAR: top takeaways from the 2025 Profile of Home Buyers and Sellers](https://www.nar.realtor/news/economists-outlook/top-10-takeaways-from-nars-2025-profile-of-home-buyers-and-sellers)
- [Zillow Consumer Housing Trends Report for Agents](https://zillow.mediaroom.com/2025-12-30-Zillow-report-Online-research-now-shapes-how-most-agent-relationships-begin)
- [Avante AI Visibility Index](https://avantevisibility.com/research/ai-visibility-index)
- [BrightLocal Local Consumer Review Survey 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)
- [BrightLocal local AI visibility study](https://www.brightlocal.com/research/local-ai-visibility-study/)
- [Whitespark: review sites behind Bing and ChatGPT](https://whitespark.ca/blog/want-to-rank-in-chatgpt-focus-on-these-review-sites-new-research/)
- [Search Engine Land: how ChatGPT runs local searches](https://searchengineland.com/how-does-chatgpt-conduct-local-searches-454894)
- [24 CFR 100.75 discriminatory advertising](https://www.govinfo.gov/content/pkg/CFR-2019-title24-vol1/pdf/CFR-2019-title24-vol1-sec100-75.pdf)
- [NAR: advertising and teams](https://www.nar.realtor/magazine/real-estate-news/law-and-ethics/advertising-no-team-is-an-island)
- [California 10 CCR 2773](https://regulations.justia.com/states/california/title-10/chapter-6/article-9/section-2773)
- [schema.org RealEstateAgent](https://schema.org/RealEstateAgent)
- [FTC final rule on fake reviews](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)

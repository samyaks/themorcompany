# How independent auto repair shops get found on Google and AI search in 2026


More drivers are leaving the dealer for independent shops, and they pick one by comparing prices and reviews online, increasingly with Google's AI, which can now phone shops on a driver's behalf to ask about price and availability. The shops that win make pricing clear, earn reviews that mention honesty, keep Google, Yelp and Bing listings identical, and answer the phone, including when the caller is Google.

## The short answer

- **The dealer's grip is loosening.** Only 54% of owners of cars two years old or newer went back to the selling dealer for service in 2025, down from 72% in 2023, and 55% say comparing service costs online is very important ([Cox Automotive, Nov 2025](https://www.coxautoinc.com/wp-content/uploads/2025/11/Press-Release_CAI-Service-Study-Nov-2025_FINAL.pdf)).
- **Money is the top complaint.** In an analysis of 12,884 one- and two-star Google reviews of auto shops, 48.9% raised a money complaint such as unclear pricing or unapproved work ([Way.com via KIRO 7, Oct 2026](https://www.kiro7.com/news/auto-repair-shop/NYB6OJLC6Y7SLKTN4Q2ZSLNP6M/?outputType=amp), secondary report).
- **Google's AI calls shops.** AI Mode can call businesses for you about appointments such as auto repair, plus pricing, when details aren't online ([Google](https://support.google.com/websearch/answer/17104441)).
- **Yelp matters for auto.** Yelp was the most common review source for auto repair shops on Bing Places in Whitespark's study, which matters because ChatGPT's search reportedly runs on Bing ([Whitespark, Aug 2025](https://whitespark.ca/blog/want-to-rank-in-chatgpt-focus-on-these-review-sites-new-research/); [Search Engine Land](https://searchengineland.com/how-does-chatgpt-conduct-local-searches-454894)).

## How drivers choose a shop now

Drivers search, compare and call. Across local businesses, 52% of consumers started their latest local search on Google Search and 9% on Google Maps, and 73% searched on a phone ([BrightLocal, Jul 2026](https://www.brightlocal.com/research/consumer-search-behavior-channels/)). 68% will only use a business rated 4 stars or higher, and 74% only care about reviews from the last three months ([BrightLocal, Feb 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)).

Price transparency is the opening. The average repair cost was $261 at a dealer and $275 at a general repair shop in Cox's study ([Cox Automotive](https://www.coxautoinc.com/wp-content/uploads/2025/11/Press-Release_CAI-Service-Study-Nov-2025_FINAL.pdf)), so an independent shop wins on trust and clarity, not on price alone.

## Where AI assistants get answers about repair shops

Google's AI Mode and AI Overviews draw heavily on Google Business Profiles; ChatGPT barely uses them and leans on websites and directories ([BrightLocal, Sep 2026](https://www.brightlocal.com/research/local-ai-visibility-study/)). Auto shops also have trust badges AI tools and drivers recognize:

- **RepairPal Certified** scores shops on service, tools, training and specialties and requires a 12-month, 12,000-mile warranty ([RepairPal](https://repairpal.com/about-certification)).
- **AAA Approved Auto Repair** requires trained technicians, high customer satisfaction and a minimum warranty, recertified each year (check your regional AAA club for terms).
- **CARFAX** shows service-center ratings from its Car Care app.

## The checklist

### This week

- [ ] Claim and verify your Google Business Profile with the right primary category (Auto repair shop, Brake shop, Transmission shop, Auto body shop) and add additional categories you truly offer.
- [ ] List your services and makes you specialize in on the profile.
- [ ] Decide how to handle Google's automated calls. You can opt out in Business Profile settings under Advanced settings ([Google](https://support.google.com/business/answer/16190256)); if you stay in, make sure whoever answers can quote a price range or book a slot.
- [ ] Claim Bing Places, Yelp and Apple Business with identical name, address, phone and hours.

### This month

- [ ] Publish a "How we price" page: diagnostic fee, labor rate, sample price ranges for common jobs, and your policy that no work is done without approval.
- [ ] Build pages for your main services and the makes you specialize in.
- [ ] Add AutoRepair structured data (example below).
- [ ] Apply for RepairPal Certified or AAA Approved if you meet the standards.

### Ongoing

- [ ] Ask every customer for a review at pickup or by text the next day, with a direct link.
- [ ] Reply to every review, especially money complaints, with the facts and an offer to talk.
- [ ] Send customers a written estimate and get approval before extra work; that's what reviews reward.

## Structured data to add

Use AutoRepair, one of the AutomotiveBusiness types alongside AutoBodyShop and TireShop ([schema.org](https://schema.org/AutomotiveBusiness)). Google requires only name and address and recommends geo, openingHoursSpecification, priceRange, telephone and url ([Google](https://developers.google.com/search/docs/appearance/structured-data/local-business)).

```json
{
  "@context": "https://schema.org",
  "@type": "AutoRepair",
  "name": "Example Auto Care",
  "url": "https://www.example.com",
  "telephone": "+1-555-555-0100",
  "address": {"@type": "PostalAddress", "streetAddress": "700 Main St", "addressLocality": "Springfield", "addressRegion": "CA", "postalCode": "90000"},
  "geo": {"@type": "GeoCoordinates", "latitude": 37.12345, "longitude": -122.12345},
  "priceRange": "$$",
  "knowsAbout": ["Brake repair", "Check engine diagnostics", "Toyota", "Honda"],
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "07:30", "closes": "18:00"}]
}
```

## AI crawler access and llms.txt

Make sure robots.txt doesn't block OAI-SearchBot (ChatGPT search) ([OpenAI](https://developers.openai.com/api/docs/bots)), PerplexityBot ([Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md)) or Claude-SearchBot ([Anthropic](https://support.claude.com/en/articles/8896518)).

An llms.txt file is optional. Google says its search ignores it and needs no special markup for AI features ([Google](https://developers.google.com/search/docs/appearance/ai-features)). A clear pricing page does more.

## Rules to follow

- **California shops: show your registration online.** Since October 1, 2025, California's Bureau of Automotive Repair requires internet advertising to clearly show the shop's registered name, its ARD registration number and the phone number on file with the bureau ([BAR rule text](https://www.bar.ca.gov/pdf/regulatory-actions/mobile-referral-ard-2025/approved-text.pdf); [CollisionWeek](https://collisionweek.com/2025/09/24/new-california-online-advertising-requirements-licensed-auto-repair-facilities-take-effect-october-1/)). Check your own state's rules too.
- **No fake or bought reviews.** The FTC bans fake reviews and incentives tied to positive reviews ([FTC](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)), and Google bans any incentive for a review, including a discount on the next oil change ([Google](https://support.google.com/contributionpolicy/answer/7400114?hl=en)).

## Example (illustrative)

A family-owned shop has a 4.6 rating but its last three bad reviews all say the bill was higher than expected. Its website has no prices, its Yelp listing is unclaimed, and nobody answers the phone during lunch.

The owner publishes a pricing page with the diagnostic fee and sample ranges, adds a written-approval policy, claims Yelp and Bing Places, and forwards lunch-hour calls to a cell phone. When Google's AI calls about a brake job, someone answers with a price range.

## FAQ

**How do I get my auto repair shop recommended by AI assistants?** Complete your Google, Bing Places and Yelp listings with identical details, publish a pricing page and service pages, keep reviews coming, and make sure AI search crawlers can read your site.

**What is Google calling my shop about?** Google's AI Mode can call businesses on a user's behalf to ask about appointments, pricing and availability when the details aren't online ([Google](https://support.google.com/websearch/answer/17104441)). Owners can opt out in Business Profile settings ([Google](https://support.google.com/business/answer/16190256)).

**Should I post prices online?** Yes, at least a diagnostic fee and sample ranges. 55% of drivers say comparing service costs online is very important ([Cox Automotive](https://www.coxautoinc.com/wp-content/uploads/2025/11/Press-Release_CAI-Service-Study-Nov-2025_FINAL.pdf)), and money is the top complaint in negative reviews.

**Is RepairPal or AAA certification worth it?** They are trust signals drivers recognize, and each has standards such as a 12-month, 12,000-mile warranty. Apply if you already meet them.

**What schema should an auto shop use?** AutoRepair, with name, address, phone, hours and geo coordinates ([schema.org](https://schema.org/AutoRepair)).

**Do California shops need their ARD number on Google?** The rule covers internet-based advertising. The rule text doesn't define listings, so the safe choice is to show it on your website, Google profile and ads.

## Sources

All pages read November 2026. Secondary and vendor sources are marked in the text and are directional.

- [Cox Automotive Service Industry Study, Nov 2025](https://www.coxautoinc.com/wp-content/uploads/2025/11/Press-Release_CAI-Service-Study-Nov-2025_FINAL.pdf)
- [Way.com analysis via KIRO 7](https://www.kiro7.com/news/auto-repair-shop/NYB6OJLC6Y7SLKTN4Q2ZSLNP6M/?outputType=amp)
- [BrightLocal Consumer Search Behavior 2026](https://www.brightlocal.com/research/consumer-search-behavior-channels/)
- [BrightLocal Local Consumer Review Survey 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)
- [BrightLocal local AI visibility study](https://www.brightlocal.com/research/local-ai-visibility-study/)
- [Whitespark: review sites behind Bing and ChatGPT](https://whitespark.ca/blog/want-to-rank-in-chatgpt-focus-on-these-review-sites-new-research/)
- [Search Engine Land: how ChatGPT runs local searches](https://searchengineland.com/how-does-chatgpt-conduct-local-searches-454894)
- [Google: AI Mode calls businesses](https://support.google.com/websearch/answer/17104441)
- [Google Business Profile: automated calls](https://support.google.com/business/answer/16190256)
- [RepairPal certification](https://repairpal.com/about-certification)
- [California BAR approved rule text](https://www.bar.ca.gov/pdf/regulatory-actions/mobile-referral-ard-2025/approved-text.pdf)
- [schema.org AutomotiveBusiness](https://schema.org/AutomotiveBusiness)
- [FTC final rule on fake reviews](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)

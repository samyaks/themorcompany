# How restaurants and cafes get found on Google Maps, AI assistants and AI booking in 2026


Diners still find restaurants mostly through Google, word of mouth and social media, but AI assistants now answer "where should we eat" by quoting Reddit, Tripadvisor, Yelp and local food writers, and Google's AI Mode can now book a table for the diner. A restaurant that keeps a structured menu and booking link on its Google profile, stays active on the review sites AI quotes, and earns mentions in local "best of" lists will show up in both.

## The short answer

- **Google is still the biggest research tool.** 56% of diners use Google Search to research restaurants, 26% TikTok or Instagram, 24% Yelp and 20% AI tools like ChatGPT ([Reputation and Nielsen, Oct 2025](https://www.businesswire.com/news/home/20251021574270/en), a vendor survey of 763 US consumers).
- **AI rarely quotes your own website.** In a study of 551 AI answers about where to eat in 12 US cities, Reddit was cited in 58% of answers, Tripadvisor in 33%, The Infatuation in 27%, Time Out in 24% and OpenTable in 20%; restaurant websites were "rarely" the page quoted ([Pluspoint, Aug 2026](https://www.pluspoint.io/blog/what-ai-recommends-when-diners-ask-where-to-eat), a vendor study).
- **AI now books tables.** Google's AI Mode restaurant booking rolled out to all US users in November 2025, working through partners such as OpenTable, Resy and Tock ([Google](https://blog.google/products-and-platforms/products/search/agentic-plans-booking-travel-canvas-ai-mode/)).
- **Your own site still converts.** 65% of diners go straight to the restaurant's website to book ([Toast, Jul 2025](https://pos.toasttab.com/blog/data/restaurant-wait-times-and-reservations-data)).

## How diners pick a restaurant now

Discovery happens in many places. In a Toast survey of about 1,466 adults, 38% found new restaurants by word of mouth, 30% by walking or driving past, 27% on Facebook, 18% through map apps, 16% through search engines and 14% on TikTok, rising to 38% for Gen Z ([Toast, Feb 2026](https://pos.toasttab.com/blog/data/how-guests-discover-new-restaurants)). Half said social media played some role.

Once they have a name, diners check it. 55% search Google when looking for a place to book, and 45% are more likely to dine where there is an online waitlist ([Toast](https://pos.toasttab.com/blog/data/restaurant-wait-times-and-reservations-data)). Across local businesses, 74% only care about reviews from the last three months and 89% expect owners to reply ([BrightLocal, Feb 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)).

## Where AI assistants get restaurant answers

Restaurants are the most review-driven category in AI answers. Food service had the highest share of AI citations from reviews and social sites, 13.3%, in Yext's study of 6.8 million citations ([Yext, Oct 2025](https://www.businesswire.com/news/home/20251009106549/en/Yext-Research-86-of-AI-Citations-Come-from-Brand-Managed-Sources-Clarifying-How-Marketers-Can-Compete-in-the-AI-Search-Era), a vendor study).

| Assistant | What it tends to quote for restaurants |
| --- | --- |
| ChatGPT | Yelp for structured restaurant data in about 3 of 4 answers in one study, plus editorial lists ([Pluspoint](https://www.pluspoint.io/blog/what-ai-recommends-when-diners-ask-where-to-eat)) |
| Perplexity | Tripadvisor, used in 86% of its restaurant answers in that study |
| Gemini | Reddit, cited in about three-quarters of its answers in that study |
| Google AI Mode and AI Overviews | Your Google Business Profile, its menu, photos and reviews ([BrightLocal, Sep 2026](https://www.brightlocal.com/research/local-ai-visibility-study/)) |

The lesson is that a restaurant can't control AI answers from its own website alone. It has to be present, current and well reviewed on Google, Yelp, Tripadvisor and a booking platform, and it has to be talked about by local writers and on Reddit.

## The checklist

### This week

- [ ] Claim and verify your Google Business Profile. Pick the most specific primary category (for example Pizza restaurant, Ramen restaurant, Coffee shop).
- [ ] Build your menu inside Google Business Profile with sections, dish names and prices. Google lets restaurants add a structured menu, take orders through a preferred ordering provider, and manage bookings and waitlists ([Google](https://support.google.com/business/answer/14189260?hl=en)).
- [ ] Set kitchen hours and holiday hours. A restaurant shown as closed drops out of "open now" searches.
- [ ] Connect a booking partner. Resy, SevenRooms, Toast and Tock are Google booking partners for food and beverage in the US ([Google](https://support.google.com/google-ads/answer/15400753?hl=en-GB)), and OpenTable, Resy and Tock power AI Mode booking.
- [ ] Claim Apple Business, where you can add an action button such as a reservation link to your Apple Maps place card ([Apple](https://business.apple.com/docs/onboarding-guide/place-card)).

### This month

- [ ] Claim and complete Yelp and Tripadvisor listings with the same name, address, phone, hours and menu link.
- [ ] Put your menu on your website as real text, not a PDF or image, with dish names, short descriptions, dietary tags and prices.
- [ ] Add Restaurant structured data with servesCuisine, menu and acceptsReservations (example below).
- [ ] Pitch your local food writers and city guides. The Infatuation, Time Out, Eater and city magazines are among the sources AI quotes most.
- [ ] Upload fresh photos of dishes, the room and the outside so diners can recognize you.

### Ongoing

- [ ] Reply to every review on Google, Yelp and Tripadvisor in your own voice. 50% of consumers are put off by templated replies ([BrightLocal](https://www.brightlocal.com/research/local-consumer-review-survey/)).
- [ ] Update the menu and prices on Google whenever they change.
- [ ] Watch Reddit threads about your city's food scene. Join honestly as the owner if you take part; never post as a fake customer.
- [ ] Decide whether to allow Google's automated calls about wait times and bookings. Owners can opt out in Business Profile settings ([Google](https://support.google.com/business/answer/16190256)).

## Structured data to add

Use Restaurant (or a more specific type such as CafeOrCoffeeShop or Bakery) with servesCuisine and menu. acceptsReservations takes true, false, or a booking URL ([schema.org](https://schema.org/acceptsReservations)). Menus can nest as Menu, MenuSection and MenuItem. Google requires only name and address and recommends geo, openingHoursSpecification, priceRange, telephone and url ([Google](https://developers.google.com/search/docs/appearance/structured-data/local-business)).

```json
{
  "@context": "https://schema.org",
  "@type": "Restaurant",
  "name": "Example Trattoria",
  "url": "https://www.example.com",
  "telephone": "+1-555-555-0100",
  "address": {"@type": "PostalAddress", "streetAddress": "200 Main St", "addressLocality": "Springfield", "addressRegion": "CA", "postalCode": "90000"},
  "geo": {"@type": "GeoCoordinates", "latitude": 37.12345, "longitude": -122.12345},
  "servesCuisine": ["Italian", "Pizza"],
  "priceRange": "$$",
  "menu": "https://www.example.com/menu",
  "acceptsReservations": "https://www.example.com/reserve",
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"], "opens": "17:00", "closes": "22:00"}]
}
```

Don't mark up your own reviews as star ratings. Google says businesses that control the reviews about themselves aren't eligible for review stars ([Google](https://developers.google.com/search/docs/appearance/structured-data/review-snippet)).

## AI crawler access and llms.txt

Make sure your robots.txt doesn't block OAI-SearchBot (ChatGPT search) ([OpenAI](https://developers.openai.com/api/docs/bots)), PerplexityBot ([Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md)) or Claude-SearchBot ([Anthropic](https://support.claude.com/en/articles/8896518)). Some website builders block them by default.

You don't need an llms.txt file. Google says its search ignores it and that no special markup is needed for AI features ([Google](https://developers.google.com/search/docs/appearance/ai-features)). A readable text menu on your site does far more.

## Rules to follow

- **No fake or bought reviews.** The FTC bans fake reviews and incentives tied to positive reviews ([FTC](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)). Its warning letters cite penalties of up to $53,088 per violation ([FTC, Dec 2025](https://www.ftc.gov/news-events/news/press-releases/2025/12/ftc-warns-10-companies-about-possible-violations-agencys-new-consumer-review-rule)).
- **No free dessert for a review on Google.** Google bans incentives for any review and bans asking only happy guests ([Google](https://support.google.com/contributionpolicy/answer/7400114?hl=en)).
- **Don't hide from bad reviews.** Suppressing reviews through threats is banned under the FTC rule. A calm, specific reply is your best answer.

## Example (illustrative)

A neighborhood ramen shop has a strong Instagram following but its Google profile shows a photo of a PDF menu, no prices, and "Restaurant" as the category. It isn't on Tripadvisor and has never been in a local guide.

The owner sets the category to Ramen restaurant, builds the menu in Google Business Profile with prices and vegetarian tags, connects Resy for bookings, claims Tripadvisor and Apple Business, and emails a local food writer about a new seasonal bowl. Now AI Mode can book a seat, and assistants that quote Tripadvisor, Yelp and city guides have something to quote.

## FAQ

**How do I get my restaurant recommended by ChatGPT?** Be well reviewed and current on Yelp and Tripadvisor, get mentioned in local food guides and Reddit threads, and keep your website's menu in plain text. In one study ChatGPT pulled restaurant details from Yelp in about three of four answers ([Pluspoint](https://www.pluspoint.io/blog/what-ai-recommends-when-diners-ask-where-to-eat)).

**Can Google's AI book a table at my restaurant?** Yes, if you use a supported booking partner. Google's AI Mode restaurant booking is available to all US users through partners such as OpenTable, Resy and Tock ([Google](https://blog.google/products-and-platforms/products/search/agentic-plans-booking-travel-canvas-ai-mode/)).

**Should my menu be a PDF?** No. Publish it as text on your site and as a structured menu in Google Business Profile, with dish names and prices, so search engines and AI tools can read it.

**Which review sites matter most for restaurants?** Google first, then Yelp and Tripadvisor, which AI assistants quote heavily for restaurants. Also watch OpenTable or Resy reviews if you take bookings there.

**Does replying to reviews help?** Yes. 89% of consumers expect owners to reply and 80% are more likely to use a business that replies to all reviews ([BrightLocal](https://www.brightlocal.com/research/local-consumer-review-survey/)).

**What about Apple Maps?** Use is rising: 27% of consumers now use Apple Maps for reviews, up from 14% ([BrightLocal](https://www.brightlocal.com/research/local-consumer-review-survey/)). Claim your place card in Apple Business and add your reservation link.

## Sources

All pages read November 2026. Vendor studies are marked in the text and are directional.

- [Reputation and Nielsen diner survey, Oct 2025](https://www.businesswire.com/news/home/20251021574270/en)
- [Toast: how guests discover new restaurants](https://pos.toasttab.com/blog/data/how-guests-discover-new-restaurants)
- [Toast: wait times and reservations data](https://pos.toasttab.com/blog/data/restaurant-wait-times-and-reservations-data)
- [Pluspoint: what AI recommends when diners ask where to eat](https://www.pluspoint.io/blog/what-ai-recommends-when-diners-ask-where-to-eat)
- [Yext AI citation research, Oct 2025](https://www.businesswire.com/news/home/20251009106549/en/Yext-Research-86-of-AI-Citations-Come-from-Brand-Managed-Sources-Clarifying-How-Marketers-Can-Compete-in-the-AI-Search-Era)
- [BrightLocal Local Consumer Review Survey 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)
- [BrightLocal local AI visibility study](https://www.brightlocal.com/research/local-ai-visibility-study/)
- [Google: AI Mode agentic booking](https://blog.google/products-and-platforms/products/search/agentic-plans-booking-travel-canvas-ai-mode/)
- [Google Business Profile: menus, orders and bookings](https://support.google.com/business/answer/14189260?hl=en)
- [Google: booking partners](https://support.google.com/google-ads/answer/15400753?hl=en-GB)
- [Google Business Profile: automated calls](https://support.google.com/business/answer/16190256)
- [Apple Business place card guide](https://business.apple.com/docs/onboarding-guide/place-card)
- [schema.org acceptsReservations](https://schema.org/acceptsReservations)
- [FTC final rule on fake reviews](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)

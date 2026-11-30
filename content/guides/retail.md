# How independent retail stores get found on Google, Maps and AI shopping in 2026


Shoppers now check whether you have it before they leave the house. Nearly three quarters of US adults (73.5%) at least sometimes check prices or inventory online before visiting a store ([Locala and EMARKETER](https://www.emarketer.com/content/shoppers-do-their-homework-before-heading-stores), survey of 2,850 adults, May 2025). The store that shows its stock wins that visit, on Google, on Maps and in AI assistants.

## The short answer

- **Show what's on your shelves.** Connect your point of sale to Google's free Local Inventory app or Merchant Center so your products appear on your Business Profile, Maps and the Shopping tab. Google says retailers showing local inventory get on average 16% more impressions on organic shopping offers ([Google](https://support.google.com/merchants/answer/15310605)).
- **Get the Business Profile right.** The most specific primary category, accurate hours (holiday hours too), photos and a steady flow of reviews you reply to.
- **Be listed where AI looks.** Bing Places, Apple Business and Yelp, plus your own site with clear product, brand and store information.
- **Let AI search crawlers in.** Allow OAI-SearchBot, PerplexityBot and Claude-SearchBot in robots.txt if you want to be cited in ChatGPT, Perplexity and Claude answers.
- **Decide about Google's calls.** Google may phone your store to ask about stock. Sharing inventory through Merchant Center stops those inventory calls.

## How shoppers choose a local store now

The trip starts with a check. A shopper wants a specific item today and asks Google, Maps or an assistant who has it nearby, what it costs and whether the store is open. Stores that answer those three questions on the results page get the visit. Stores that make the shopper call or guess usually don't.

AI changes who gets named. SOCi's 2026 Local Visibility Index found that in retail, only 45% of the top 20 brands in local search were also the top 20 in AI recommendations ([Search Engine Land](https://searchengineland.com/ai-local-visibility-report-2026-468085)). Ranking well in the local pack no longer guarantees that an assistant names you.

## Where AI gets its answers about stores

- **Google AI Overviews and AI Mode** draw on Google's own index, Business Profiles and the Shopping Graph, which includes local inventory from Merchant Center and the Local Inventory app. Google says no special AI files or schema are needed to appear there, and that Google Search ignores llms.txt.
- **Let Google Call.** In the US, for product searches "near me" in categories like toys, health and beauty, and electronics, Google can call nearby stores to ask about stock, price and promotions, then send the shopper a summary ([Google, Nov 13 2025](https://blog.google/products/shopping/agentic-checkout-holiday-ai-shopping/)).
- **ChatGPT** uses its own search crawler, OAI-SearchBot, and reportedly leans on Bing for local results (Search Engine Land), so Bing Places matters. OpenAI's Business Hub beta lets you claim your listing, though OpenAI says claiming doesn't affect ranking.
- **Perplexity and Claude** cite web pages they can crawl, so your site and the directories that list you need to say the same thing.
- **Siri and Apple Maps** use Apple Business (formerly Business Connect).

## Your checklist

### This week

- [ ] Claim and verify your Google Business Profile. Set the most specific primary category (for example Shoe store, Hardware store or Book store, not just Store).
- [ ] Check regular and holiday hours, phone, address and website link.
- [ ] Turn on in-store products. If your POS is Clover, Square, Lightspeed or another supported system, connect the free Local Inventory app (formerly Pointy). Otherwise add your top sellers by hand in the Product Editor.
- [ ] Claim Bing Places and Apple Business, with the same name, address and phone as Google.
- [ ] Open robots.txt and make sure it doesn't block OAI-SearchBot, PerplexityBot, Claude-SearchBot, Googlebot or Bingbot.

### This month

- [ ] Set up Merchant Center with free local listings so your full catalog and stock show on Google. Eligible accounts are told by email and enrolled after 14 days unless they opt out.
- [ ] Add 10 or more recent photos: storefront, aisles, best sellers and staff.
- [ ] Ask every happy customer for a review at checkout, with a link or QR code. Reply to every review, good and bad.
- [ ] Add LocalBusiness structured data (the most specific Store subtype) to your homepage, and Product data with availability to your product pages.
- [ ] Write a short "brands we carry" page and an FAQ page that answers what shoppers ask: returns, parking, special orders, gift cards, same-day pickup.
- [ ] In Business Profile settings, decide which Google automated calls you want on or off.

### Ongoing

- [ ] Keep stock in sync daily so Google never shows an item you've sold out of.
- [ ] Post weekly on your Business Profile: new arrivals, events, seasonal picks.
- [ ] Update holiday hours before each holiday.
- [ ] Every quarter, ask ChatGPT, Perplexity and Google AI Mode "where can I buy [your top product] near [your town]" and note whether you're named.

## Structured data for a store

Use the most specific type schema.org offers, such as ShoeStore, HardwareStore, BookStore, ClothingStore, PetStore or SportingGoodsStore. Google's LocalBusiness rules require a name and address and recommend hours, phone, URL, geo coordinates and price range. On product pages, give each Offer an availability (InStock, OutOfStock, InStoreOnly and so on) and, for in-store stock, availableAtOrFrom pointing to the store.

```json
{
  "@context": "https://schema.org",
  "@type": "ShoeStore",
  "@id": "https://www.example-shoes.com/#store",
  "name": "Example Shoe Co.",
  "url": "https://www.example-shoes.com/",
  "telephone": "+1-555-010-0100",
  "priceRange": "$$",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "123 Main St",
    "addressLocality": "Springfield",
    "addressRegion": "IL",
    "postalCode": "62701",
    "addressCountry": "US"
  },
  "geo": { "@type": "GeoCoordinates", "latitude": 39.7990, "longitude": -89.6440 },
  "openingHoursSpecification": [{
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],
    "opens": "10:00",
    "closes": "19:00"
  }]
}
```

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Trail Runner 4, men's",
  "brand": { "@type": "Brand", "name": "ExampleBrand" },
  "gtin13": "0012345678905",
  "offers": {
    "@type": "Offer",
    "price": "129.00",
    "priceCurrency": "USD",
    "availability": "https://schema.org/InStock",
    "availableAtOrFrom": { "@id": "https://www.example-shoes.com/#store" }
  }
}
```

Don't mark up your own reviews as star ratings on your site. Google doesn't show self-serving review stars for local businesses.

## AI crawler access and llms.txt

Search crawlers and training crawlers are separate choices. Allowing OAI-SearchBot, PerplexityBot and Claude-SearchBot lets those assistants find and cite your pages. Blocking GPTBot or ClaudeBot only stops training use. An llms.txt file is optional. It can help some assistants read your site, but Google Search ignores it, so do it after everything above.

## Rules to follow

- **No review gating.** Asking only happy customers for reviews breaks Google's policy. Fake or bought reviews break the FTC's 2024 reviews rule, with penalties up to $53,088 per violation ([FTC](https://www.ftc.gov/news-events/news/press-releases/2025/12/ftc-warns-10-companies-about-possible-violations-agencys-new-consumer-review-rule)).
- **Keep stock and prices accurate.** Showing items you don't have, or prices you won't honor, costs trust and can get listings pulled.
- **Restricted categories don't show.** Google won't display products like tobacco or guns from the Local Inventory app, though your other products still appear.

## Example (illustrative)

A family-owned running store in a mid-sized town had a strong Google rating but sold most of its shoes to people who already knew it. The owner connected the store's Square POS to the Local Inventory app, so its 400 in-stock styles appeared on its Business Profile and in Google's "in stock nearby" results. They added ShoeStore and Product markup with availability to the website, claimed Bing Places and Apple Business with matching details, and started asking for a review at every fitting. This example shows the steps, not a measured result.

## FAQ

**How do I get my store's products to show on Google Maps?**
Connect your point of sale to Google's free Local Inventory app, or upload a local inventory feed in Merchant Center. Products then show on your Business Profile, Search, Maps and the Shopping tab.

**Is showing local inventory on Google free?**
Yes. Free local listings and the Local Inventory app cost nothing. Local inventory ads are a paid option on top.

**What do I need to use the Local Inventory app?**
A physical store in the US, Canada, UK, Ireland or Australia, a compatible POS or wired barcode scanner, products with manufacturer UPC or EAN barcodes, a verified Business Profile and an eligible product category.

**Will Google call my store about stock?**
It can. Let Google Call phones US stores for some product searches. If you share in-store product details through Merchant Center, Google says it won't call to ask about inventory ([Google](https://support.google.com/business/answer/16190256)). You can also turn automated calls off in Business Profile settings.

**How do I get recommended by ChatGPT for local shopping?**
Make sure OAI-SearchBot isn't blocked, keep Bing Places and your site accurate and consistent, earn reviews and mentions on sites ChatGPT cites, and claim your ChatGPT Business Hub listing. OpenAI says claiming doesn't affect ranking, so the other steps matter more.

**Do I need llms.txt to show up in AI search?**
No. Google says no special AI files are needed for AI Overviews or AI Mode, and Google Search ignores llms.txt.

**Does schema help a store rank?**
It helps search engines understand your store, products and stock. It's a support, not a ranking shortcut. Your Business Profile, reviews and inventory data matter more for the local pack.

## Sources

All pages read November 2026. The SOCi index is a vendor study and should be read as directional.

- [Locala and EMARKETER, shoppers checking price or inventory online](https://www.emarketer.com/content/shoppers-do-their-homework-before-heading-stores)
- [Google Merchant Center, free local listings (16% figure, Nov 2023 to May 2024 data)](https://support.google.com/merchants/answer/15310605)
- [Google Business Profile, in-store products and the Local Inventory app](https://support.google.com/business/answer/9934993)
- [Google, Let Google Call (Nov 13 2025)](https://blog.google/products/shopping/agentic-checkout-holiday-ai-shopping/)
- [Google Business Profile, automated calls and opt-out](https://support.google.com/business/answer/16190256)
- [SOCi 2026 Local Visibility Index via Search Engine Land](https://searchengineland.com/ai-local-visibility-report-2026-468085)
- [Google, how local results are ranked](https://support.google.com/business/answer/7091)
- [Google, AI features and your website](https://developers.google.com/search/docs/appearance/ai-features)
- [Google, AI optimization guide (llms.txt)](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- [Google, LocalBusiness structured data](https://developers.google.com/search/docs/appearance/structured-data/local-business)
- [Google, self-serving review stars](https://developers.google.com/search/docs/appearance/structured-data/review-snippet)
- [schema.org Store](https://schema.org/Store) and [ItemAvailability](https://schema.org/ItemAvailability)
- [OpenAI crawlers](https://developers.openai.com/api/docs/bots)
- [OpenAI, businesses on ChatGPT](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt)
- [Anthropic crawlers](https://support.claude.com/en/articles/8896518)
- [Perplexity crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md)
- [ChatGPT local search and Bing (Search Engine Land)](https://searchengineland.com/how-does-chatgpt-conduct-local-searches-454894)
- [Apple Business](https://business.apple.com/)
- [Google review gating policy](https://support.google.com/contributionpolicy/answer/7400114)
- [FTC reviews rule warning letters](https://www.ftc.gov/news-events/news/press-releases/2025/12/ftc-warns-10-companies-about-possible-violations-agencys-new-consumer-review-rule)

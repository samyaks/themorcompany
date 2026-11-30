# How salons, spas and med spas get found and booked on Google and AI in 2026


Beauty clients find salons through word of mouth, social media and Google, and they book wherever booking is easiest, which now includes Google's AI Mode booking through Booksy, Fresha and Vagaro. A salon or spa that connects its booking tool to Google, keeps its details identical across booking apps, and earns steady reviews will be found and booked; a med spa must also keep its treatment and drug claims accurate.

## The short answer

- **Clunky booking loses clients.** 67% of Gen Z and 64% of Millennials have abandoned a salon or spa because online booking was too clunky ([Boulevard, Nov 2025](https://www.businesswire.com/news/home/20251106310588/en), a vendor survey of more than 2,000 beauty consumers).
- **Clients book after hours.** 81% of salon and spa regulars manage appointments outside business hours at least sometimes, and 73% are more likely to rebook with 24/7 booking ([Zenoti, Oct 2025](https://www.zenoti.com/thecheckin/salon-spa-booking-communication-trends), a vendor survey).
- **AI can now book the appointment.** Google's AI Mode can book beauty and wellness appointments through partners including Booksy, Fresha and Vagaro for US users in Labs ([Google, Nov 2025](https://blog.google/products-and-platforms/products/search/agentic-plans-booking-travel-canvas-ai-mode/)).
- **Social proof drives the choice.** 55% of Gen Z and 47% of Millennials say social media is very or extremely important when deciding to book ([Boulevard](https://www.businesswire.com/news/home/20251106310588/en)).

## How clients choose a salon or spa now

Word of mouth and social media start the search; reviews and booking finish it. 69% of clients have skipped booking because it was too hard to reach someone or book online, rising to 79% of med spa clients ([Zenoti](https://www.zenoti.com/thecheckin/salon-spa-booking-communication-trends)). 44% of beauty consumers prefer texting ([Boulevard](https://www.businesswire.com/news/home/20251106310588/en)).

Reviews set the bar. 68% of consumers will only use a business rated 4 stars or higher, 31% require 4.5 or higher, and 74% only care about reviews from the last three months ([BrightLocal, Feb 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)).

## Where AI assistants get answers about salons and spas

Google's AI Mode and AI Overviews lean on your Google Business Profile; ChatGPT barely uses it and relies on websites, directories and Yelp ([BrightLocal, Sep 2026](https://www.brightlocal.com/research/local-ai-visibility-study/)). In a single-run test of Perplexity answers about med spas in 10 metros, the most-cited sites were Yelp, Instagram and Reddit ([Avante, Jul 2026](https://avantevisibility.com/research/ai-visibility-index), a vendor study).

Booking platforms matter twice: they are listings AI can read, and they are the pipes AI Mode books through. Booksy says its AI Mode integration carries no extra fee or commission ([Booksy, Nov 2025](https://biz.booksy.com/en-us/blog/booksy-google-ai-mode-integration)), and its Reserve with Google setup needs a Google profile, matching name, address and phone, and auto-confirm turned on ([Booksy](https://biz.booksy.com/blog/reserve-with-google-faq-everything-you-need-to-know-about-bookings-with-google-and-booksy)).

## The checklist

### This week

- [ ] Claim and verify your Google Business Profile with the most specific primary category (for example Hair salon, Nail salon, Day spa, Medical spa).
- [ ] Connect your booking tool to Google from the Bookings section of your profile. Google says the button appears within about a week and the provider may charge ([Google](https://support.google.com/business/answer/7475773?hl=en)).
- [ ] Turn on auto-confirm for online bookings if your tool requires it for Google booking.
- [ ] Make the name, address and phone identical on Google, Booksy, Fresha, Vagaro, Yelp and Instagram.
- [ ] Claim Apple Business and add a booking action to your Apple Maps place card ([Apple](https://business.apple.com/docs/onboarding-guide/place-card)).

### This month

- [ ] List every service with its length and starting price on Google, your booking tool and your website.
- [ ] Build a page per main service (balayage, gel manicure, facials, laser hair removal) with who it suits, how long it takes and aftercare.
- [ ] Add a page per stylist or provider with photos of their work.
- [ ] Add the right structured data (example below).
- [ ] Post fresh before-and-after photos, with client consent, to your Google profile and Instagram.

### Ongoing

- [ ] Ask every client for a review a few days after the visit; most beauty clients expect a request three days to a week later ([BrightLocal, Jan 2025](https://www.brightlocal.com/research/local-consumer-review-survey-2025/)).
- [ ] Reply to every review in your own words. Med spas: never confirm treatment details in replies.
- [ ] Reply to booking messages and texts quickly, including after hours where you can.

## Structured data to add

schema.org has specific types under HealthAndBeautyBusiness: BeautySalon, DaySpa, HairSalon, HealthClub and NailSalon ([schema.org](https://schema.org/HealthAndBeautyBusiness)). There is no "MedSpa" type; a med spa can combine DaySpa with a medical type such as MedicalClinic ([schema.org](https://schema.org/MedicalBusiness)). Google recommends using the most specific subtype ([Google](https://developers.google.com/search/docs/appearance/structured-data/local-business)).

```json
{
  "@context": "https://schema.org",
  "@type": "HairSalon",
  "name": "Example Hair Studio",
  "url": "https://www.example.com",
  "telephone": "+1-555-555-0100",
  "address": {"@type": "PostalAddress", "streetAddress": "600 Main St", "addressLocality": "Springfield", "addressRegion": "CA", "postalCode": "90000"},
  "geo": {"@type": "GeoCoordinates", "latitude": 37.12345, "longitude": -122.12345},
  "priceRange": "$$",
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday","Wednesday","Thursday","Friday","Saturday"], "opens": "09:00", "closes": "19:00"}]
}
```

For a med spa, use `"@type": ["DaySpa", "MedicalClinic"]`.

## AI crawler access and llms.txt

Make sure robots.txt doesn't block OAI-SearchBot (ChatGPT search) ([OpenAI](https://developers.openai.com/api/docs/bots)), PerplexityBot ([Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md)) or Claude-SearchBot ([Anthropic](https://support.claude.com/en/articles/8896518)).

You don't need an llms.txt file. Google says its search ignores it and that no special markup is needed for AI features ([Google](https://developers.google.com/search/docs/appearance/ai-features)).

## Rules to follow

- **Med spa drug claims.** The FDA sent a warning letter to a med spa for advertising compounded semaglutide as "Ozempic" ([FDA, Sep 2025](https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/cosmo-medical-spa-dba-cosmo-med-spa-715873-09092025)), and Ohio's attorney general warned 14 med spas over claims that compounded drugs are FDA-approved or as safe as brand drugs ([Ohio AG, Apr 2025](https://www.ohioattorneygeneral.gov/Media/News-Releases/April-2025/AG-Yost-Warns-Med-Spas-Stop-Misleading-Consumers-A)). Name compounded products accurately.
- **Med spa review replies.** If your med spa is covered by HIPAA, don't disclose patient information when replying to reviews; HHS has settled with a dental practice over exactly that ([HHS](https://www.hhs.gov/about/news/2022/12/14/hhs-civil-rights-office-enters-settlement-with-dental-practice-over-disclosures-of-patients-protected-health-information.html)).
- **No fake or bought reviews.** The FTC bans fake reviews and incentives tied to positive reviews ([FTC](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)). Google bans any incentive for a review and asking only happy clients ([Google](https://support.google.com/contributionpolicy/answer/7400114?hl=en)).

## Example (illustrative)

A four-chair salon books through Instagram messages and phone calls. Its Google profile has no booking button, and its Fresha listing shows an old suite number.

The owner connects Fresha to Google, turns on auto-confirm, fixes the address everywhere, lists each service with a starting price, and sends a review request by text three days after each visit. Clients can now book at 11 p.m., and AI Mode has a booking partner to book through.

## FAQ

**Can Google's AI book appointments at my salon?** Yes, through supported partners. Google's AI Mode can book beauty and wellness appointments through Booksy, Fresha and Vagaro for US users in Labs ([Google](https://blog.google/products-and-platforms/products/search/agentic-plans-booking-travel-canvas-ai-mode/)). Connect your booking tool to your Google profile first.

**How do I add a "Book online" button to my salon's Google profile?** Go to Bookings in your Business Profile, choose your provider and connect it. It appears within about a week ([Google](https://support.google.com/business/answer/7475773?hl=en)).

**Which schema type should a salon use?** The most specific one: HairSalon, NailSalon, BeautySalon or DaySpa ([schema.org](https://schema.org/HealthAndBeautyBusiness)).

**How should a med spa advertise weight-loss injections?** Accurately. Don't call a compounded drug by a brand name or say it is FDA-approved; regulators have warned med spas for both.

**When should I ask for a review?** A few days after the visit, by text, with a direct link, and ask every client, not only happy ones.

**Does Instagram help me show up in AI answers?** It can. Instagram was one of the most-cited sites in one test of Perplexity's med spa answers ([Avante](https://avantevisibility.com/research/ai-visibility-index)). Keep your profile's name, address and booking link consistent with Google.

## Sources

All pages read November 2026. Vendor studies are marked in the text and are directional.

- [Boulevard Self-Care Client Report 2026](https://www.businesswire.com/news/home/20251106310588/en)
- [Zenoti salon and spa booking trends](https://www.zenoti.com/thecheckin/salon-spa-booking-communication-trends)
- [BrightLocal Local Consumer Review Survey 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)
- [BrightLocal Local Consumer Review Survey 2025](https://www.brightlocal.com/research/local-consumer-review-survey-2025/)
- [BrightLocal local AI visibility study](https://www.brightlocal.com/research/local-ai-visibility-study/)
- [Avante AI Visibility Index](https://avantevisibility.com/research/ai-visibility-index)
- [Google: AI Mode agentic booking](https://blog.google/products-and-platforms/products/search/agentic-plans-booking-travel-canvas-ai-mode/)
- [Google Business Profile: bookings](https://support.google.com/business/answer/7475773?hl=en)
- [Booksy: AI Mode integration](https://biz.booksy.com/en-us/blog/booksy-google-ai-mode-integration)
- [Booksy: Reserve with Google FAQ](https://biz.booksy.com/blog/reserve-with-google-faq-everything-you-need-to-know-about-bookings-with-google-and-booksy)
- [schema.org HealthAndBeautyBusiness](https://schema.org/HealthAndBeautyBusiness)
- [FDA warning letter to a med spa](https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/cosmo-medical-spa-dba-cosmo-med-spa-715873-09092025)
- [Ohio AG warning to med spas](https://www.ohioattorneygeneral.gov/Media/News-Releases/April-2025/AG-Yost-Warns-Med-Spas-Stop-Misleading-Consumers-A)
- [FTC final rule on fake reviews](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)

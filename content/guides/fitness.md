# How fitness studios and gyms get found on Google and AI assistants in 2026


People pick a studio by checking reviews, the class schedule and whether they can try it first, and AI assistants now answer "best pilates studio near me" by mixing directories, booking apps and studio websites. A studio that connects its live schedule to Google, publishes a clear intro offer and class pages, and keeps reviews coming will be easy to find and easy to book.

## The short answer

- **Trials and reviews decide.** When choosing a gym, 64% want a free trial or day pass, 47% read online reviews and 44% take a tour ([Chatmeter, Jan 2025](https://www.chatmeter.com/resource/press-release/gym-reputation-ranking-2025/), a vendor survey of 1,059 consumers).
- **Demand for studio formats is surging.** Pilates was ClassPass's most-booked workout for the third year running, up 66% year over year with more than 27 million searches, and HYROX bookings rose 432% ([ClassPass, Dec 2025](https://blog.classpass.com/classpass-releases-its-2025-look-back-report-revealing-the-global-fitness-and-wellness-trends-that-defined-the-year/)).
- **AI is a new front door.** 45% of US consumers now use ChatGPT or other AI tools for local recommendations, up from 6% a year earlier ([BrightLocal, Feb 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)).
- **Directories matter more than usual.** "Best gym" was one of only four search terms where business websites made up less than half of ChatGPT's sources ([BrightLocal, Dec 2024](https://www.brightlocal.com/research/uncovering-chatgpt-search-sources/)).

## How people choose a studio now

The path is usually: a search or a friend's mention, a look at reviews and photos, a check of the schedule, then a trial class. Social media plays a bigger role for younger members: 28% of consumers check a gym's social media, and 55% of Gen Z do ([Chatmeter](https://www.chatmeter.com/resource/press-release/gym-reputation-ranking-2025/)). Reviews that mention "vibe" rose 35.6% in Chatmeter's analysis of 85,000 Google reviews of large chains, a sign that people choose on atmosphere as much as equipment.

Recency matters. 74% of consumers only care about reviews from the last three months, and 47% won't use a business with fewer than 20 reviews ([BrightLocal](https://www.brightlocal.com/research/local-consumer-review-survey/)).

## Where AI assistants get answers about studios

AI tools pull from your Google profile, your website, booking apps and fitness directories. Google AI Mode and AI Overviews rely heavily on Google Business Profiles, while ChatGPT barely uses them and leans on websites and directories ([BrightLocal, Sep 2026](https://www.brightlocal.com/research/local-ai-visibility-study/)). Booking apps are a discovery channel of their own: the Mindbody app says it has more than 3 million active users and that about 22,000 consumers a month find a business and buy for the first time there ([Mindbody](https://www.mindbodyonline.com/business/mindbody-app), self-reported).

AI is also starting to book. Google's AI Mode can book beauty and wellness appointments through partners such as Booksy, Fresha and Vagaro for US users in Labs ([Google, Nov 2025](https://blog.google/products-and-platforms/products/search/agentic-plans-booking-travel-canvas-ai-mode/)). A studio whose schedule is connected to Google through its booking software is ready for that shift.

## The checklist

### This week

- [ ] Claim and verify your Google Business Profile with the most specific primary category (for example Pilates studio, Yoga studio, Gym, Boxing gym).
- [ ] Connect your booking software to Google so a "Book online" button appears. Google lets you pick a booking provider from the Bookings section of your profile, and it shows within about a week ([Google](https://support.google.com/business/answer/7475773?hl=en)).
- [ ] Write your intro offer plainly on your profile and website: what it costs, how many classes, and how to book.
- [ ] Claim Bing Places and Apple Business so ChatGPT's search, Copilot and Siri see the same details.

### This month

- [ ] Build a page per class type (reformer pilates, hot yoga, HYROX training, spin) explaining level, length, what to bring and who it suits.
- [ ] Publish a live or regularly updated schedule as text on your website, not just an embedded widget.
- [ ] Claim and complete ClassPass, Mindbody app, Yelp and Facebook listings with the same name, address, phone and class types.
- [ ] Add ExerciseGym structured data and mark recurring classes with Event and Schedule (example below).
- [ ] Post photos of the room, equipment, instructors and classes in action.

### Ongoing

- [ ] Ask every new member for a review after their first few classes, with a direct link. Ask everyone, not only regulars.
- [ ] Reply to each review by name of the class or instructor, in your own words.
- [ ] Update holiday hours and special classes on Google ahead of time.
- [ ] Keep membership and cancellation terms clear on your site (see Rules below).

## Structured data to add

Use ExerciseGym, which sits under SportsActivityLocation and LocalBusiness ([schema.org](https://schema.org/ExerciseGym)). For recurring classes, schema.org's Schedule type describes repeating times with byDay, startTime, repeatFrequency and scheduleTimezone, linked from an Event through eventSchedule; an Event using eventSchedule should not also have startDate or endDate ([schema.org](https://schema.org/Schedule)).

```json
{
  "@context": "https://schema.org",
  "@type": "ExerciseGym",
  "name": "Example Pilates Studio",
  "url": "https://www.example.com",
  "telephone": "+1-555-555-0100",
  "address": {"@type": "PostalAddress", "streetAddress": "500 Main St", "addressLocality": "Springfield", "addressRegion": "CA", "postalCode": "90000"},
  "geo": {"@type": "GeoCoordinates", "latitude": 37.12345, "longitude": -122.12345},
  "event": {
    "@type": "Event",
    "name": "Reformer Pilates, all levels",
    "eventSchedule": {"@type": "Schedule", "repeatFrequency": "P1W", "byDay": ["https://schema.org/Monday", "https://schema.org/Wednesday"], "startTime": "07:00", "scheduleTimezone": "America/Los_Angeles"}
  }
}
```

Google requires only name and address for LocalBusiness markup and recommends geo, openingHoursSpecification, priceRange, telephone and url ([Google](https://developers.google.com/search/docs/appearance/structured-data/local-business)).

## AI crawler access and llms.txt

Make sure robots.txt doesn't block OAI-SearchBot (ChatGPT search) ([OpenAI](https://developers.openai.com/api/docs/bots)), PerplexityBot ([Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md)) or Claude-SearchBot ([Anthropic](https://support.claude.com/en/articles/8896518)).

An llms.txt file is optional. Google says no special files or markup are needed for AI Overviews or AI Mode ([Google](https://developers.google.com/search/docs/appearance/ai-features)). A schedule and class pages written as plain text help every engine more.

## Rules to follow

- **Auto-renewing memberships.** The FTC's "click to cancel" rule was struck down by a federal appeals court in July 2025, but the FTC's older negative option rule, the federal ROSCA law and state auto-renewal laws such as California's still apply ([Barnes & Thornburg](https://btlaw.com/en/insights/alerts/2025/eighth-circuit-vacates-ftcs-click-to-cancel-rule-days-before-enforcement)). Show renewal and cancellation terms clearly before people buy.
- **No fake or bought reviews.** The FTC bans fake reviews and incentives tied to positive reviews ([FTC](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)). Google also bans any incentive for a review, so no free class for a Google review ([Google](https://support.google.com/contributionpolicy/answer/7400114?hl=en)).

## Example (illustrative)

A reformer pilates studio fills its classes through Instagram and ClassPass but has 11 Google reviews and no booking button on its profile. Its website shows the schedule only inside an embedded widget.

The owner connects the studio's booking software to Google, writes "Intro offer: 3 classes for one price" on the profile and homepage, publishes class pages with levels and what to wear, adds ExerciseGym markup, and asks every new member for a review after their third class. The studio now has the trial offer, reviews and schedule that people check before they book.

## FAQ

**How do I get my studio to show up when people ask AI for a pilates or yoga class near them?** Keep your Google profile complete with a booking link, list your studio on the booking apps and directories people use (ClassPass, Mindbody, Yelp), make your website crawlable, and publish class pages in plain text.

**Do I need to be on ClassPass to be found?** No, but booking apps are a discovery channel and a source AI tools can read. Weigh the bookings they bring against what they cost you.

**How do I add a "Book" button to my Google profile?** Open the Bookings section of your Business Profile, choose a supported booking provider, and connect it. Google says bookings show within about a week and providers may charge a fee ([Google](https://support.google.com/business/answer/7475773?hl=en)).

**What should my intro offer be?** Anything easy to say yes to. 64% of people choosing a gym want a free trial or day pass ([Chatmeter](https://www.chatmeter.com/resource/press-release/gym-reputation-ranking-2025/)).

**What schema should a fitness studio use?** ExerciseGym for the business, and Event with Schedule for recurring classes ([schema.org](https://schema.org/Schedule)).

**Can I give a free class for a review?** Not for Google reviews; Google bans incentives for any review. Ask every member instead.

## Sources

All pages read November 2026. Vendor studies are marked in the text and are directional.

- [Chatmeter gym reputation ranking 2025](https://www.chatmeter.com/resource/press-release/gym-reputation-ranking-2025/)
- [ClassPass 2025 look back report](https://blog.classpass.com/classpass-releases-its-2025-look-back-report-revealing-the-global-fitness-and-wellness-trends-that-defined-the-year/)
- [BrightLocal Local Consumer Review Survey 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)
- [BrightLocal: ChatGPT search sources](https://www.brightlocal.com/research/uncovering-chatgpt-search-sources/)
- [BrightLocal local AI visibility study](https://www.brightlocal.com/research/local-ai-visibility-study/)
- [Mindbody app for businesses](https://www.mindbodyonline.com/business/mindbody-app)
- [Google: AI Mode agentic booking](https://blog.google/products-and-platforms/products/search/agentic-plans-booking-travel-canvas-ai-mode/)
- [Google Business Profile: bookings](https://support.google.com/business/answer/7475773?hl=en)
- [schema.org ExerciseGym](https://schema.org/ExerciseGym)
- [schema.org Schedule](https://schema.org/Schedule)
- [Barnes & Thornburg: click-to-cancel rule vacated](https://btlaw.com/en/insights/alerts/2025/eighth-circuit-vacates-ftcs-click-to-cancel-rule-days-before-enforcement)
- [FTC final rule on fake reviews](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)

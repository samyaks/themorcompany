# How dental practices get found on Google and ChatGPT in 2026


Patients still choose a dentist mostly through referrals and Google, but AI assistants now answer "best dentist near me" and treatment questions, and for dental care they cite the practice's own website more than any other source. A practice that publishes clear treatment pages, keeps its Google profile and health directories consistent, and earns steady reviews it can answer without breaking HIPAA will be found in both places.

## The short answer

- **Referrals start the search; Google checks it.** 47% of patients choose a dentist through friends or family, and 59% say reviews affect their choice ([ADA 2024 report via Becker's](https://www.beckersdental.com/uncategorized/10-dental-patient-trends-to-know)).
- **Your website is the top AI source.** In 1,405 ChatGPT questions about dental care across 20 metros, practice websites were 53.8% of cited sources, and 87.2% of questions cited at least one practice site ([Dental Economics, Oct 2026](https://www.dentaleconomics.com/practice/article/55404165/when-patients-ask-chatgpt-about-dental-care-these-are-the-websites-it-cites-most)).
- **Almost all dental citations are in your control.** For dental and vision, 95% of AI citations came from sources the business can manage: its site and its listings ([Yext, Spring 2026](https://yext.github.io/yxr-ai-citation-report-explorer-spring-2026), a vendor study).
- **A review reply can cost you.** HHS fined one dental practice $50,000 and settled with another for $23,000 over patient details shared in replies to online reviews ([HHS](https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/upi/index.html), [HHS](https://www.hhs.gov/about/news/2022/12/14/hhs-civil-rights-office-enters-settlement-with-dental-practice-over-disclosures-of-patients-protected-health-information.html)).

## How patients choose a dentist now

For healthcare in general, 79% of patients read reviews before choosing a provider, 56% start their research on Google, 53% won't consider a provider below 4 stars, and 43% want online booking ([Tebra, Oct 2025](https://www.tebra.com/theintake/patient-experience/tips-and-trends/patient-survey-questions-preferences-habits), a vendor survey of 3,964 adults). 70% say a reply to a negative review improved their opinion of the provider.

AI is now part of that check. 45% of US consumers use ChatGPT or other AI tools for local recommendations, up from 6% a year earlier ([BrightLocal, Feb 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)). But most still verify: 88% of AI users fact-check what AI tells them ([BrightLocal, Mar 2026](https://www.brightlocal.com/research/lcrs-ai-trust/)), usually on Google.

## Where AI assistants get dental answers

Dental is unusual: AI leans on the practice's own site for treatment questions and on directories for vague "best dentist" questions.

| Question type | What AI cites most |
| --- | --- |
| Treatment questions ("do I need a crown or a filling") | Practice websites, which explain the treatment ([Dental Economics](https://www.dentaleconomics.com/practice/article/55404165/when-patients-ask-chatgpt-about-dental-care-these-are-the-websites-it-cites-most)) |
| "Best dentist in \[city\]" | Practice sites fall to about 46% of sources and directories rise to about 15% (same study) |
| Healthcare overall | Listings were 52.6% of AI citations, led by WebMD, Vitals and industry directories ([Yext, Oct 2025](https://www.businesswire.com/news/home/20251009106549/en/Yext-Research-86-of-AI-Citations-Come-from-Brand-Managed-Sources-Clarifying-How-Marketers-Can-Compete-in-the-AI-Search-Era)) |
| Google AI Mode and AI Overviews | Your Google Business Profile and website ([BrightLocal, Sep 2026](https://www.brightlocal.com/research/local-ai-visibility-study/)) |

So a dental practice gets the biggest return from one good page per treatment, written for patients, plus accurate listings on Google, Healthgrades and other health directories.

## The checklist

### This week

- [ ] Claim and verify your Google Business Profile with the right primary category (Dentist, Cosmetic dentist, Pediatric dentist, Orthodontist) and every service you offer.
- [ ] Set hours, including evening or Saturday hours, and turn on online booking if your practice software supports it.
- [ ] State whether you accept new patients and which insurance networks you are in, on your profile and website.
- [ ] Claim Bing Places and Apple Business so Copilot, ChatGPT's search and Siri show the same details.
- [ ] Write a HIPAA-safe review reply template with your team (see Rules below).

### This month

- [ ] Build one page per treatment: implants, clear aligners, crowns, root canal, whitening, emergency visits. Cover who it is for, what affects cost, how long it takes, alternatives and insurance.
- [ ] Claim and complete Healthgrades, Zocdoc (if you use it), Yelp and your insurers' directories with matching name, address, phone and dentists' names.
- [ ] Add Dentist structured data with isAcceptingNewPatients (example below).
- [ ] Add a bio page for each dentist with education, licenses and memberships.

### Ongoing

- [ ] Ask every patient for a review after the visit, by text or email, with a direct link. Never ask only happy patients.
- [ ] Reply to every review without confirming the person is a patient.
- [ ] Refresh treatment pages when fees, technology or insurance change.
- [ ] Consider Google Local Services Ads, which for dentists require background checks, state license checks and NPI verification ([Google](https://support.google.com/localservices/answer/12174778?hl=en&co=GENIE.CountryCode%3DUS)).

## Structured data to add

Use the Dentist type, which sits under LocalBusiness and MedicalBusiness. Useful properties include isAcceptingNewPatients, medicalSpecialty and healthPlanNetworkId; there is no "acceptedInsurance" property ([schema.org](https://schema.org/Dentist)). Google requires only name and address and recommends geo, openingHoursSpecification, priceRange, telephone and url ([Google](https://developers.google.com/search/docs/appearance/structured-data/local-business)).

```json
{
  "@context": "https://schema.org",
  "@type": "Dentist",
  "name": "Example Family Dental",
  "url": "https://www.example.com",
  "telephone": "+1-555-555-0100",
  "address": {"@type": "PostalAddress", "streetAddress": "300 Main St", "addressLocality": "Springfield", "addressRegion": "CA", "postalCode": "90000"},
  "geo": {"@type": "GeoCoordinates", "latitude": 37.12345, "longitude": -122.12345},
  "isAcceptingNewPatients": true,
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday"], "opens": "08:00", "closes": "17:00"}, {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "13:00"}]
}
```

Add FAQPage markup only to pages that really show questions and answers. Don't mark up your own patient reviews as stars; Google doesn't show review stars for a business's reviews of itself ([Google](https://developers.google.com/search/docs/appearance/structured-data/review-snippet)).

## AI crawler access and llms.txt

Check that robots.txt doesn't block OAI-SearchBot (ChatGPT search) ([OpenAI](https://developers.openai.com/api/docs/bots)), PerplexityBot ([Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md)) or Claude-SearchBot ([Anthropic](https://support.claude.com/en/articles/8896518)). Some practice website vendors block bots broadly; ask yours.

An llms.txt file is optional. Google says its search ignores it and needs no special markup for AI features ([Google](https://developers.google.com/search/docs/appearance/ai-features)). Your treatment pages matter far more.

## Rules to follow

- **Never confirm a patient relationship in a review reply.** HHS's Office for Civil Rights says: "Providers cannot disclose protected health information of their patients when responding to negative online reviews" ([HHS](https://www.hhs.gov/about/news/2022/12/14/hhs-civil-rights-office-enters-settlement-with-dental-practice-over-disclosures-of-patients-protected-health-information.html)). A safe reply thanks the reviewer, says you take feedback seriously, and invites them to call the office, without naming treatment, dates or that they were seen.
- **Only announce recognized specialties.** The ADA Code says general dentists must avoid implying they are specialists, and paid endorsements must be disclosed ([ADA Code](https://www.ada.org/-/media/project/ada-organization/ada/ada-org/files/about/principles/2026_code_of_ethics_complete.pdf)). Most states also regulate how dental specialties are advertised ([ADA](https://www.ada.org/resources/practice/legal-and-regulatory/marketing-and-advertising)).
- **No fake or incentivized-for-praise reviews.** The FTC rule bans fake reviews and incentives tied to positive reviews ([FTC](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)), and Google bans incentives and review gating ([Google](https://support.google.com/contributionpolicy/answer/7400114?hl=en)).

## Example (illustrative)

A two-dentist general practice has one "Services" page that lists 20 treatments in a single paragraph. Its Google profile says it accepts new patients, but its Healthgrades profile lists a dentist who left two years ago.

The office manager splits the services page into six treatment pages, each answering cost drivers, timing and insurance in plain words; fixes Healthgrades; adds Dentist markup with isAcceptingNewPatients; and trains the front desk on the review reply template. When a patient asks ChatGPT whether aligners can fix their bite, the practice now has a page that answers it.

## FAQ

**How do I get my dental practice recommended by ChatGPT?** Publish a clear page for each treatment you offer, make sure ChatGPT's search crawler can read your site, and keep your listings on Google, Bing, Healthgrades and insurer directories accurate. Practice websites were 53.8% of ChatGPT's dental sources in one large test ([Dental Economics](https://www.dentaleconomics.com/practice/article/55404165/when-patients-ask-chatgpt-about-dental-care-these-are-the-websites-it-cites-most)).

**How should a dentist reply to a bad review?** Thank the reviewer, avoid any detail that confirms they are a patient, and invite them to call the practice. HHS has penalized dental practices for disclosing patient information in review replies.

**What schema should a dental website use?** The Dentist type, with name, address, phone, hours, geo coordinates and isAcceptingNewPatients ([schema.org](https://schema.org/Dentist)).

**Do patients really check reviews for dentists?** Yes. 59% say reviews affect their choice of dentist ([ADA via Becker's](https://www.beckersdental.com/uncategorized/10-dental-patient-trends-to-know)), and 53% of healthcare patients won't consider a provider below 4 stars ([Tebra](https://www.tebra.com/theintake/patient-experience/tips-and-trends/patient-survey-questions-preferences-habits)).

**Can a general dentist call themselves an implant specialist?** Not safely. The ADA Code lets only recognized specialists announce a specialty, and state rules vary. Describe the services you provide instead.

**Is online booking worth it?** 43% of patients want online booking ([Tebra](https://www.tebra.com/theintake/patient-experience/tips-and-trends/patient-survey-questions-preferences-habits)), and a booking link on your Google profile turns a search into an appointment.

## Sources

All pages read November 2026. Vendor studies are marked in the text and are directional.

- [ADA 2024 Communications Trend Report via Becker's](https://www.beckersdental.com/uncategorized/10-dental-patient-trends-to-know)
- [Tebra patient survey, Oct 2025](https://www.tebra.com/theintake/patient-experience/tips-and-trends/patient-survey-questions-preferences-habits)
- [Dental Economics: what ChatGPT cites for dental care](https://www.dentaleconomics.com/practice/article/55404165/when-patients-ask-chatgpt-about-dental-care-these-are-the-websites-it-cites-most)
- [Yext AI citation explorer, Spring 2026](https://yext.github.io/yxr-ai-citation-report-explorer-spring-2026)
- [Yext AI citation research, Oct 2025](https://www.businesswire.com/news/home/20251009106549/en/Yext-Research-86-of-AI-Citations-Come-from-Brand-Managed-Sources-Clarifying-How-Marketers-Can-Compete-in-the-AI-Search-Era)
- [BrightLocal Local Consumer Review Survey 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)
- [BrightLocal AI trust analysis](https://www.brightlocal.com/research/lcrs-ai-trust/)
- [HHS: $23,000 settlement over review replies](https://www.hhs.gov/about/news/2022/12/14/hhs-civil-rights-office-enters-settlement-with-dental-practice-over-disclosures-of-patients-protected-health-information.html)
- [HHS: $50,000 penalty over a review reply](https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/upi/index.html)
- [ADA marketing and advertising guidance](https://www.ada.org/resources/practice/legal-and-regulatory/marketing-and-advertising)
- [ADA Code of Ethics](https://www.ada.org/-/media/project/ada-organization/ada/ada-org/files/about/principles/2026_code_of_ethics_complete.pdf)
- [schema.org Dentist](https://schema.org/Dentist)
- [Google: LocalBusiness structured data](https://developers.google.com/search/docs/appearance/structured-data/local-business)
- [Google: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features)

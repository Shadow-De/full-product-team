# Standards and rules going into 2027

Checked on 27 December 2026. This is a map for asking the right questions, not legal advice. Rules move: if you can browse, confirm any item that affects a launch date, and tell the user when a lawyer or accountant should confirm. Local law in the customer's country matters as well as the company's.

## By market

**European Union**
- **GDPR**: legal basis per purpose, plain privacy notice, processor contracts, transfer safeguards, access, export and deletion, breach notice to the authority within 72 hours where required. Consent before non-essential cookies, with refusing as easy as accepting.
- **European Accessibility Act**: in force since 28 June 2025 for consumer services such as e-commerce and banking. The technical standard is EN 301 549; v4.1.1, published 2 September 2026, moves to WCAG 2.2 AA. Check whether it has been cited in the Official Journal. Microenterprises providing services are exempt (fewer than 10 people and at most EUR 2 million turnover or balance sheet), but products are not. Build to WCAG 2.2 AA anyway.
- **Cyber Resilience Act**: covers downloadable software including mobile apps, free ones in a commercial context, and back-end services they depend on. Pure SaaS is generally outside. Since 11 September 2026, actively exploited vulnerabilities and severe incidents must be reported, with a first warning within 24 hours. The remaining duties apply from 11 December 2027: secure by design, support period, software bill of materials, conformity assessment. For an app sold in the EU, start the SBOM, vulnerability contact and update policy now.
- **AI Act**, as amended by the 2026 Digital Omnibus: telling people they are dealing with AI applies since 2 August 2026. Machine-readable marking of generated content applies to new systems since that date and to older ones since 2 December 2026. High-risk rules apply from 2 December 2027 (stand-alone uses such as hiring, credit, education) and 2 August 2028 (inside regulated products).
- **Consumer law**: total price first, 14-day withdrawal for most distance sales, clear renewal terms, no dark patterns, genuine reviews only.

**United Kingdom**: UK GDPR, PECR for cookies and marketing, Equality Act, consumer law on subscriptions and reviews.

**United States**: state privacy laws (California first), COPPA for children under 13, ADA claims about websites, CAN-SPAM, FTC rules on reviews and endorsements.

**Elsewhere**: look up the customer's country. Sri Lanka, India, Brazil, Canada and others have their own data protection laws, and payment licensing varies widely.

## By activity

| If the product... | Check |
|---|---|
| Takes card payments | Hosted fields or checkout from the provider to keep PCI DSS scope small; strong customer authentication in Europe |
| Holds, pools or passes on other people's money (gift cards, wallets, marketplaces) | Licensing. Use a provider that is licensed for it. Lawyer needed before launch |
| Serves children | Age rules, parental consent, no profiling, store family policies |
| Handles health, religion, orientation or biometrics | Special category data: explicit basis, extra protection, impact assessment |
| Lets users post | Reporting, moderation, takedown process, terms |
| Sends email or messages | Consent records, sender authentication, opt-out |
| Sells abroad | VAT, GST or sales tax; a merchant of record can handle it for a fee |

## App stores

- **Google Play**: new apps and updates must target Android 16 (API 36) since 31 August 2026. The level rises about every August, so plan for the next one in 2027.
- **Apple**: uploads must be built with Xcode 26 and the iOS 26 SDK or later since 28 April 2026. A move to the 27 tools around April 2027 fits the pattern, but Apple had not announced a date when this was checked.
- Both: accurate privacy disclosures, in-app account deletion when accounts can be created, a reviewer login, billing rules for digital goods. These billing rules now differ by country, so check the current text.

## Engineering references

| Area | Use |
|---|---|
| Web security risks | OWASP Top 10:2025 |
| Detailed security checks | OWASP ASVS; MASVS for mobile |
| AI application risks | OWASP Top 10 for LLM applications |
| Accessibility | WCAG 2.2 AA |
| Web speed | Core Web Vitals: LCP 2.5 s, INP 200 ms, CLS 0.1 at the 75th percentile |
| Delivery performance | DORA's five measures |
| Build integrity | SLSA; SBOM in CycloneDX or SPDX |
| Buyers asking for certificates | SOC 2 (US buyers), ISO 27001 (international). Start when a deal needs it |

## Legal pages before launch

Privacy notice that matches what the code does, terms, cookie choice if needed, refund and cancellation terms, company identity and contact, accessibility statement where required, subprocessor list for business buyers. Draft them from the real data flows, mark them as drafts, and recommend a qualified review.

## Finance

- Unit view: price, minus tax, payment fee, hosting, AI and messaging, support time = margin per customer. Then cost to win a customer and months to earn it back.
- Three scenarios with visible assumptions. Runway in months. A stop point agreed in advance.
- Separate company account, invoices, and an accountant for tax questions.

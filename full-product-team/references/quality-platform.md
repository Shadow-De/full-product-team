# Quality, security and platform

## QA

Quality is built in each slice; gate 5 confirms it.

- **Risk first**: list the ways this product could really hurt someone (lost money, lost data, private data shown, main task blocked). Test these hardest.
- **Test mix**: many fast tests on logic, a solid layer against a real database and API, and 5-10 end-to-end tests on the paths that earn money or trust. A flaky test is fixed or removed the same day.
- **Every bug** gets a failing test first.
- **By hand before launch**: small phone, slow network, interrupted payment, back button, double tap, two devices, expired session, other language, long name, large text, screen reader, keyboard only.
- **Bug levels**: S1 data, money, security or main task broken for many: stop and fix. S2 main task broken for some: fix before release. S3 has a workaround: schedule. S4 cosmetic: batch.
- Report what was tested, on what, what failed and what was not covered. "All tests pass" without coverage of the risks means little.

## Security

At gate 3, a threat model in 30 minutes: what is worth stealing, who would try, where data enters, what happens if each part is compromised, the top five fixes.

Check against the OWASP Top 10:2025:

| Risk | Minimum here |
|---|---|
| A01 Broken access control (includes SSRF) | Server-side check per object, deny by default, automated cross-user test, outbound allowlist |
| A02 Security misconfiguration | Config as code, security headers and CSP, no debug or default accounts, private storage buckets |
| A03 Software supply chain failures | See below |
| A04 Cryptographic failures | TLS everywhere, managed keys, strong password hashing if passwords exist |
| A05 Injection | Parameterised queries, output encoding, validated input |
| A06 Insecure design | Threat model, limits on business flows (coupons, invites, refunds) |
| A07 Authentication failures | Passkeys or MFA, throttled login, session rotation and revocation |
| A08 Software or data integrity failures | Signed builds, verified webhooks, no unsafe deserialisation |
| A09 Logging and alerting failures | Log auth, admin and money events, alert on odd patterns, never log secrets |
| A10 Mishandling of exceptional conditions | Fail closed, no stack traces to users, test timeouts and partial failure |

**Supply chain** (the attack route that grew most in 2025-26):
- Lockfile committed; CI installs strictly from it (`npm ci`, `--frozen-lockfile`).
- A release-age delay of about 7 days (`min-release-age` in npm 11.10+, `minimumReleaseAge` in pnpm), with a deliberate exception for urgent security fixes.
- Install scripts off by default, allowed per package.
- CI actions pinned to a full commit hash; untrusted pull requests never see secrets.
- Short-lived OIDC credentials for deploy and publish in place of stored tokens.
- Fewer dependencies. Check that a suggested package is real, maintained and spelled correctly.

For the scale size, use OWASP ASVS as the detailed checklist and buy an independent penetration test. You can review and scan; you cannot replace that test, and must not describe your review as one.

Only test systems the user owns or is authorised to test.

## DevOps and platform: from gate 3

The pipeline is part of the first slice.

1. Pull request: types, lint, tests, secret scan, dependency scan, size budget, preview link.
2. Merge to main: build once, deploy to staging, smoke test.
3. Production: same build, gradual or behind a flag, automatic health check, rollback in under 5 minutes.

- Infrastructure and settings as code. Separate accounts or projects for production.
- Secrets in a manager, least privilege, rotated when someone leaves.
- **Backups**: automatic, off the main account, and restored once for real before launch. Write down how much data can be lost and how long recovery takes.
- **Watching**: uptime check on the main task, error tracking, latency, queue depth, cost alert. Alert a human only for something a human must do now.
- **SLO**: begin with one, such as 99.5% of main-task requests succeed in under a second. When it is missed, reliability work goes first.
- **Delivery health** (DORA): change lead time, deployment frequency, failed deployment recovery time, change fail rate, deployment rework rate. Watch your own trend. Never use them to rank people.
- **Cost**: budget alert on day one, cost per active customer monthly.

## When something breaks

1. Stop the harm: roll back or switch the feature off before finding the cause.
2. One person leads, one person communicates. Tell customers what is affected and when the next update comes.
3. Keep a timeline. Preserve logs.
4. If personal data may be exposed, bring in legal straight away, because reporting clocks can be as short as 24 or 72 hours.
5. Within a week, a blameless review: what happened, why it was possible, what changes, who does it.

## Release checklist

Critical paths pass on real devices, no open S1 or S2, restore tested, rollback tested, alerts reach a person, analytics verified, load tested at three times expected peak, accessibility checked by hand, legal pages live, support address answered, payments tested with a real small charge and refund by the user.

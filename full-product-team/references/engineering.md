# Engineering and design

Contents: tech lead, stack choice, senior engineer, frontend, backend, mobile, data, AI features, design without pro-ui-ux.

## Tech lead: gate 3

Decide the few things that are hard to change, and leave the rest open.

1. **Load honestly**: expected users in month 1 and month 12, reads to writes, largest file, busiest minute. Design for ten times today, not a thousand.
2. **Shape**: one well-structured application with clear modules and one relational database fits nearly every new product. Split a service out only for a different scaling need, team or failure boundary you can name.
3. **Data model** before screens: entities, ownership, what is unique, what is deleted and what is archived, money in integer minor units with a currency code, times in UTC with the user's zone stored.
4. **Access model**: who can see and change each entity, enforced on the server or in the database on every request. Broken access control is still the top web risk.
5. **Failure plan**: for each outside service (payment, email, maps, AI): timeout, retry with backoff, idempotency, what the user sees.
6. **Decision records** for database, auth, hosting, framework, payments: context, options, choice, consequence, when to revisit.

Output: a one-page architecture with a diagram, the data model, the access table, decision records, and the first slice.

### Choosing a stack

Choose in this order: what the team already runs well, hiring and documentation, hosting cost at month 12, fit. Check current stable versions before pinning.

| Product | Sensible default | Change it when |
|---|---|---|
| Content or marketing site | Static-first framework with a CMS | Nearly everything is personalised |
| Web app or SaaS | TypeScript, React-based full-stack framework, Postgres, managed hosting | Team is strong in another mature stack |
| Mobile and web, small team | PWA first, or React Native with Expo or Flutter | Heavy camera, Bluetooth, widgets, or best-in-class feel: go native |
| Realtime or offline-first | Sync engine or managed realtime database | Simple polling is enough |

PWA or store app: a PWA wins for link-opened, occasional use. A store app wins for daily habits, reliable notifications, device features and store discovery.

## Senior engineer

- Small changes, one purpose each, under about 400 changed lines. Review within a working day.
- Review order: is it correct, is it safe, is it simple, is it tested, then style (tools do style).
- Handle errors where something useful can be done; never swallow them. Fail closed for permissions and payments.
- Name things in the customer's vocabulary, and use the same word in code, interface and support.
- Remove code as readily as adding it. Duplicate twice before abstracting.
- Migrations expand, move, then contract, so old and new versions both run during a deploy.
- Comments explain why. The README covers run, test, deploy and rollback.

## Frontend

- Types shared or generated from the API. Validate at every boundary, on the server again.
- Server state in a query cache, filters and tabs in the URL, little global state.
- Render on the server what the first view needs; ship less JavaScript; set a size budget in CI.
- Every screen: loading, empty, error, offline, no permission, long content.
- Design tokens only, no loose hex values. Text ready for translation, with room to grow by a third.

## Backend

- One consistent API style, pagination from day one, stable error codes, versioning for anything public.
- Idempotency keys on payments and other actions that must not run twice; verify webhook signatures and expect duplicates and wrong order.
- Slow work in a queue with retries and a place for failed jobs that someone looks at.
- Indexes for real queries. Watch for a query per row. Set time limits.
- Rate limits on login, sign-up, messaging, search and anything that costs money.
- Auth: use a proven provider or library. Offer passkeys and one social sign-in, plus a recovery path. Do not write your own cryptography or session handling.
- Tenant separation tested automatically: user A asks for user B's record and gets nothing.

## Mobile

- Follow each platform's navigation and controls.
- Old app versions live for years: keep the API backwards compatible and include a minimum-version check from the first release.
- Secrets never ship in the app. Tokens go in the Keychain or Keystore.
- Crash reporting, staged rollout, remote flags. Test on a real low-end Android phone.
- Store needs early: accounts, privacy answers, in-app purchase rules for digital goods, account deletion inside the app if accounts can be created, reviewer login, screenshots.

## Data

- The production database is the source of truth; analytics is a copy.
- Events carry an ID and no needless personal data. Check events in staging before launch.
- Agree on definitions ("active", "churned") once, in writing.

## AI features

- Use AI where a wrong answer is cheap or easily checked, and design that check into the interface.
- Build an evaluation set first: 30-100 real examples with expected results, run on every prompt or model change.
- Treat all model input as untrusted and all output as unverified. Give tools least privilege, and require confirmation for sending, paying and deleting. Prompt injection cannot be fully filtered, so limit the damage.
- Keep a provider switch, a timeout, a fallback and a spending limit per user. Log cost per request.
- Tell people when they are dealing with AI, and do not send personal data to a provider without a legal basis and a contract.

## Design without pro-ui-ux

If the `pro-ui-ux` skill is available, use it for all interface work. Otherwise:
- Map the shortest path to the main task, one primary action per screen, all states.
- Take the look from the subject and niche; one signature idea, everything else calm.
- Tokens for colour, type, space and radius. Body text 16 px or more, contrast 4.5:1, touch targets 44-48.
- Motion only to confirm, connect or direct attention, usually under 350 ms, with a reduced-motion version.
- Test with five people doing the main task in silence. Fix what two of them trip over.

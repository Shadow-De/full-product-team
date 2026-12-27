# Product and project management

## Product manager: gate 1, problem

Prove the need before designing the solution.

- **Who, exactly**: one first customer group small enough to list by name or place. "Couples" is not a group; "couples in their first year of sharing rent" is.
- **Evidence ladder**, weakest to strongest: opinion, search demand, complaints about current tools, people using a workaround, people who give time or an email, people who pay. Aim for the last two.
- **Interviews**: 5-8 conversations about the past ("tell me about the last time..."), never about whether they like the idea. You cannot run these; prepare the guide, let the user hold them, then analyse the notes. Do not simulate interviews and call them research.
- **Alternatives**: include spreadsheets, chat groups and doing nothing. Those are usually the real competitor.
- **Money**: who pays, how much, how often, and rough cost to reach and serve one. If the numbers cannot work even in the good case, say so now.
- **Riskiest assumption**: name the one belief that kills the product if wrong, and the cheapest test for it.

Output, one page: problem, first customer, evidence, alternatives, why now, risk and test, go or stop.

## Product manager: gate 2, shape

- **Success measure**: one number that rises only when users get value (weekly couples who both logged something, not sign-ups). Add one guard number that must not get worse.
- **Scope**: list features, then ask of each: does the main task fail without it? If not, it goes to Later. A first version normally keeps 3-5 capabilities.
- **Not doing**: write this list. It prevents more delay than any schedule.
- **Requirement format**: as situation, behaviour and proof. "When a guest opens the link on a phone with no account, they can reply in under 30 seconds. Proof: 5 of 5 testers."
- Cover for each: empty, error, permission denied, slow network, two people at once, and abuse.
- **Tracking plan**: 8-15 events named object_action (`invite_sent`), each tied to a question someone will act on.

## Product manager: gate 7, grow

Read retention before acquisition: a leaking product cannot be fixed by traffic. Look at one cohort curve, the activation step where most people stop, and the top support reasons. Then choose one bet per cycle, with the expected effect written before building. Every quarter, remove something.

If retention stays flat near zero after two or three honest attempts, present stopping or changing direction as a real option.

## Project manager

The job is fewer surprises, not more meetings.

- **Plan** in slices with an order and an owner. Weekly outcomes for the next 2-4 weeks, themes after that.
- **Estimate** as a range with the reason for the high end. For human work, add store review, content, legal and payment-provider approval: these cause more slips than code. Payment and developer accounts can take weeks, so open them at gate 2.
- **Limit work in progress**: one slice per person at a time.
- **When late**, cut scope before quality or dates, and say so early.
- **Risks** in `risks.md`: likelihood, damage, early sign, action, owner. Review weekly; five live risks are better than thirty dead ones.
- **Weekly note** to the founder: done, next, blocked, decision needed.
- **Retro** after each gate: one thing to keep, one to change. Then actually change it.

### Order that usually works

| Weeks (solo) | Product and design | Build | Growth and business |
|---|---|---|---|
| 1 | Problem page, interviews | - | Positioning draft, talk to 10 buyers, open store and payment accounts |
| 2 | Scope, flows, direction | Pipeline, hosting, auth choice | Landing page with waitlist |
| 3-5 | Test each slice with users | Slices, riskiest first | Content, partner list, pricing test |
| 6 | Fixes only | Hardening, restore test, store submission | Launch assets, support answers, terms |
| 7+ | Read the data | Fix, then next bet | One channel, repeated |

Treat it as an ordering, not a promise.

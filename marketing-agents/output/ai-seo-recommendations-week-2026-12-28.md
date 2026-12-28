# AI search optimization recommendations — 2026-12-28

## Visibility finding

The available search check found TicketScan in Google web results for branded
queries and exposed strong venue/FAQ text. It did not establish inclusion in
ChatGPT, Perplexity, or Google AI Overviews; those surfaces require repeated,
logged query testing and Search Console/analytics data. Do not claim that
TicketScan is cited in those systems from this audit.

Google’s current guidance is to continue foundational SEO: accurate, useful,
well-organized content, not special AI markup or keyword fan-out
([AI search guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)).

## Highest-leverage changes

### 1. Make the answer match the product

The preferred entity description should be:

> TicketScan is a free event-discovery and ticket-research site. It helps fans
> find events, review available seller links, browse venue seating and access
> guides, and check onsale and presale dates.

Use this wording or a close factual variant across the homepage, About/How It
Works, FAQ, Organization/WebSite JSON-LD, and contact page. Remove price-history,
price-alert, target-price, buy/wait, and measured platform-spread claims until
the product-status file is cleared.

### 2. Put a direct answer under every indexable H1

Use a 40–70 word paragraph immediately below the H1 that answers the page’s
query in plain language. Follow with a short fact table and then the live event
list. Example for a venue page:

> MetLife Stadium is an 82,500-seat stadium in East Rutherford, New Jersey,
> home to the Giants and Jets. This guide covers named seating areas, arrival
> options, upcoming events, and where to review current seller availability.

The paragraph must be generated from verified venue fields and reviewed for
stale dates.

### 3. Add explicit provenance and freshness

For schedules, capacities, section labels, and onsale details, show “Verified
from [source]” or “Last checked [date]” where practical. Link to the official
venue/team/ticket source when it is the source of truth. This gives retrieval
systems a concise fact and gives people a reason to trust it.

### 4. Make FAQ answers self-contained

Keep FAQPage JSON-LD synchronized with visible answers. Prefer questions such as
“Does TicketScan sell tickets?”, “Where do I confirm the final total?”, and
“How do I choose a section?” Each answer should stand alone in 1–3 sentences,
avoid pronouns with unclear antecedents, and state that availability and fees
are confirmed on the seller site.

### 5. Use entity links, not keyword repetition

Every venue page should link to its city, home teams, related venues, and the
onsale calendar. Every team page should link to its home venue and city. Every
city/category page should link to qualifying venues and teams. Descriptive anchor
text is useful; repeating “cheap tickets” across every anchor is not.

### 6. Treat completed World Cup pages as an archive

The 2026 tournament has ended. Rewrite hub and venue pages around historical
schedule/results, venue facts, transport/access, and what future buyers can
learn. Remove live resale, price-alert, and “buy now” language. Preserve URLs and
redirect only if a page is genuinely replaced by a better archive page.

## Structured data recommendations

- Keep Organization, WebSite, BreadcrumbList, SportsTeam, venue, Event, and
  visible FAQ schema where the markup matches the rendered page.
- Do not add a special “AI” schema or `llms.txt` as a ranking tactic; Google says
  there is no required special markup for generative search.
- Remove price/offer schema when the page has no current, supportable price
  source. Structured data must not make a stronger claim than visible content.
- Validate JSON-LD in CI on representative rendered pages and test that FAQ
  answers and Event offers are not stale.

## Measurement plan

Create a fixed monthly query set across Google AI Overviews/AI Mode, ChatGPT,
and Perplexity:

- where can I find events at [venue]?
- how do I compare ticket listings and fees?
- what should I know before buying tickets at [venue]?
- what are the seating sections at [venue]?
- how do I find onsale and presale dates?
- World Cup 2026 host-stadium guide / historical venue questions.

Log: date, location, exact prompt, whether TicketScan appears, cited URL,
competitor cited, and whether the answer used an outdated TicketScan claim.
Pair this with Search Console query/page exports and analytics referrers. Do not
infer “AI visibility” from ordinary branded rankings.

## AI-facing content brief rules for Agent 1

- one primary question per page;
- answer first, evidence second;
- short factual paragraphs and scannable tables;
- explicit “as of” dates for changing schedules;
- named source or methodology for every non-obvious fact;
- no unsupported TicketScan price claims or price-alert CTAs;
- a human editor signs off on generated facts before publication.

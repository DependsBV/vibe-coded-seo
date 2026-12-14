# Events

Trade fairs, conferences, festivals, concerts, workshops, webinars.

## Priorities

1. Event schema with correct status and dates
2. A clear URL strategy for recurring editions
3. Practical information as text
4. Program, speakers and exhibitors as crawlable pages

## Recurring editions

Choose one of two models and apply it consistently:
- **Evergreen URL** (`/fair-name`) that is updated every year, with archive pages per edition (`/fair-name/2026`). Builds authority over the years. Usually the best choice.
- **URL per edition**, with a redirect or a clear link from the previous edition to the new one.

Never leave old editions without a link to the new one.

## Practical information

Date, hours, location with address, how to get there, prices and tickets, target audience. As text, not only in an image or PDF.

## Program, speakers, exhibitors

A separate page per speaker or exhibitor if that makes sense (search demand for names, link value). Lists crawlable, not exclusively through a client-side app from a ticketing or event platform.

## Structured data

| Page | Schema | Rich result in Google |
|---|---|---|
| Event | `Event` (or a subtype such as `BusinessEvent`, `MusicEvent`, `ExhibitionEvent`) with name, startDate, endDate, eventStatus, eventAttendanceMode, location (`Place` with address or `VirtualLocation`), offers, organizer, performer | Yes, event results |
| Organizer | `Organization` | Context |

On postponement or cancellation: update `eventStatus` (`EventPostponed`, `EventCancelled`, `EventRescheduled`) and fill in `previousStartDate`. Use `assets/schema/event.json`.

## Typical mistakes

- Event schema with last year's dates.
- Program through an iframe or widget from an external platform.
- Every edition on a new domain or subdomain without redirects.
- Ticket prices only visible after clicking through to the ticketing platform.

## GEO

Questions such as "which trade fairs about [theme] in [country] in [year]" are answered by AI systems based on event pages and event overviews. Make sure the date, location, theme and target audience are in the first paragraph, and that the event is listed on relevant external event calendars.

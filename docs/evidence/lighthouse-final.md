# Lighthouse, final build

Scores are 0 to 100. Largest paint is when the biggest element appears, layout shift (CLS) measures jumping content, blocking time (TBT) measures how long the page was stuck.

## http://127.0.0.1:8765/web/

Run on 2026-12-24 in headless Chrome. Phone is the default mobile preset (simulated slow 4G, 4 times slower processor). Desktop is the desktop preset.

| Page | Device | Performance | Accessibility | Best practices | SEO | Largest paint | Layout shift | Blocking time |
|---|---|---|---|---|---|---|---|---|
| `index.html` | Phone | 96 | 100 | 100 | 100 | 2.7 s | 0.001 | 0 ms |
| `index.html` | Desktop | 99 | 100 | 96 | 100 | 0.7 s | 0.056 | 0 ms |
| `programme.html` | Phone | 96 | 100 | 100 | 100 | 2.6 s | 0.002 | 0 ms |
| `programme.html` | Desktop | 100 | 100 | 100 | 100 | 0.6 s | 0.002 | 0 ms |
| `performers.html` | Phone | 100 | 100 | 100 | 100 | 1.7 s | 0.001 | 0 ms |
| `performers.html` | Desktop | 100 | 100 | 96 | 100 | 0.5 s | 0.002 | 0 ms |
| `venues.html` | Phone | 100 | 100 | 100 | 100 | 1.7 s | 0.001 | 0 ms |
| `venues.html` | Desktop | 100 | 100 | 100 | 100 | 0.4 s | 0.002 | 0 ms |
| `roots.html` | Phone | 99 | 100 | 100 | 100 | 2.3 s | 0.002 | 0 ms |
| `roots.html` | Desktop | 100 | 100 | 100 | 100 | 0.6 s | 0.004 | 0 ms |
| `practical.html` | Phone | 98 | 100 | 100 | 100 | 1.7 s | 0.079 | 0 ms |
| `practical.html` | Desktop | 100 | 100 | 100 | 100 | 0.4 s | 0.003 | 0 ms |
| `tickets.html` | Phone | 100 | 100 | 100 | 100 | 1.6 s | 0.013 | 0 ms |
| `tickets.html` | Desktop | 100 | 100 | 100 | 100 | 0.4 s | 0.013 | 0 ms |
| `login.html` | Phone | 100 | 100 | 100 | 100 | 1.1 s | 0.001 | 0 ms |
| `login.html` | Desktop | 100 | 100 | 100 | 100 | 0.3 s | 0.002 | 0 ms |
| `my-programme.html` | Phone | 100 | 100 | 100 | 100 | 1.4 s | 0.001 | 0 ms |
| `my-programme.html` | Desktop | 100 | 100 | 100 | 100 | 0.3 s | 0.008 | 0 ms |
| `search.html?q=guitar` | Phone | 99 | 100 | 96 | 100 | 1.4 s | 0.056 | 10 ms |
| `search.html?q=guitar` | Desktop | 100 | 100 | 100 | 100 | 0.3 s | 0.018 | 0 ms |
| `sessions/club-night-dj-tarek-noor-fri.html` | Phone | 100 | 100 | 100 | 100 | 1.4 s | 0.002 | 0 ms |
| `sessions/club-night-dj-tarek-noor-fri.html` | Desktop | 99 | 100 | 100 | 100 | 0.4 s | 0.079 | 0 ms |
| `performers/marisol-and-tavo.html` | Phone | 100 | 100 | 100 | 100 | 1.7 s | 0.001 | 0 ms |
| `performers/marisol-and-tavo.html` | Desktop | 100 | 100 | 100 | 100 | 0.4 s | 0.005 | 0 ms |


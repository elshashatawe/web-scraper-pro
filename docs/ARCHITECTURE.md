# Architecture

```
+-----------------+       +----------------+       +----------------+
| YAML Config     |  -->  | CLI (argparse) |  -->  | Scraper/Parsers|
+-----------------+       +----------------+       +----------------+
         |                          |                        |
         v                          v                        v
    Requests/UA               Logging (loguru)           CSV / JSON
         |                          |
         v                          v
     Robots.txt check        Retry + backoff
```

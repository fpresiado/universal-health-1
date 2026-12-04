# B_SOURCE_ACCESS - reachability of authoritative hosts (agent B)

## Probe 2 (after the owner widened the allowlist): 2026-12-04, `date -u` = Fri Dec 4 05:10:09 UTC 2026

Method: one `curl -sS -L --max-time 40` per host, redirects followed, through the session proxy. No WebFetch, no WebSearch, no route around the proxy. Only hosts on the owner's allowlist were used as sources.

| Host (candidate URL) | HTTP | Final URL after redirects | Reachable for sources |
|---|---|---|---|
| https://www.who.int/news-room/fact-sheets | 200 | same | YES |
| https://icd.who.int/ | 200 | https://icd.who.int/en/ (1 redirect) | YES (not used yet) |
| https://medlineplus.gov/ | 200 | same | YES |
| https://www.nhs.uk/ | 200 | same | YES |
| https://www.cdc.gov/ | 200 | https://www.cdc.gov/index.html (1 redirect) | YES (not used yet) |
| https://www.nice.org.uk/ | 200 | same | YES (not used yet) |
| https://pubmed.ncbi.nlm.nih.gov/ | 200 | same | YES (not used yet) |
| https://www.ncbi.nlm.nih.gov/books/ | 200 | same | YES (not used yet) |
| https://eutils.ncbi.nlm.nih.gov/entrez/eutils/einfo.fcgi | 200 | same | YES (not used yet) |
| https://dailymed.nlm.nih.gov/dailymed/ | 200 | same | YES (not used yet) |
| https://www.healthychildren.org/ | 200 | https://www.healthychildren.org/English/Pages/default.aspx (3 redirects) | YES (not used yet) |
| https://www.cochranelibrary.com/ | 403 | same (HTTP 403 from the server, not a proxy CONNECT failure) | NO: HTTP 403, not retried |
| https://doi.org/ | CONNECT tunnel failed, response 403 | redirects to https://www.doi.org/, which is not on the allowlist | NO: proxy 403, not retried |

Reachable: 11 of 13 candidate hosts. Two fail: cochranelibrary.com (site returns 403) and doi.org (proxy 403 after redirect to a non-allowlisted host).

## Probe 1 (before the allowlist change, 2026-12-04 01:53:31 UTC)

All 11 candidate hosts returned `curl: (56) CONNECT tunnel failed, response 403` (HTTP 000). Those results are superseded by probe 2 and are kept only as history.

## Notes

- Agent A recorded `getaddrinfo ENOTFOUND` for icd.who.int and healthychildren.org in an earlier session. Probe 2 shows both reachable.
- cochranelibrary.com returns HTTP 403 from the server itself, with no proxy error line. It is not used as a source. No retry.
- Licence and reuse terms were NOT read for any host in this session. Every source record carries `license: "UNVERIFIED: ..."` until those terms are read.

# B_SOURCE_ACCESS - reachability of authoritative hosts (agent B)

Probe date (UTC): 2026-12-04, `date -u` = Fri Dec 4 01:53:31 UTC 2026.
Method: one `curl -sS -I --max-time 25` per host, from this container, through the session's configured proxy. No retries. No WebFetch, WebSearch or other route around the proxy. Proxy policy (/root/.ccr/README.md, "403 / 407 from the proxy"): a 403 is a policy denial; do not retry or route around it; report the host.

## Result per host

| Host (candidate URL) | Probe result (exact) | Reachable |
|---|---|---|
| https://www.who.int/news-room/fact-sheets | `curl: (56) CONNECT tunnel failed, response 403` (HTTP 000) | NO |
| https://medlineplus.gov/ | `curl: (56) CONNECT tunnel failed, response 403` (HTTP 000) | NO |
| https://www.nhs.uk/ | `curl: (56) CONNECT tunnel failed, response 403` (HTTP 000) | NO |
| https://www.cdc.gov/ | `curl: (56) CONNECT tunnel failed, response 403` (HTTP 000) | NO |
| https://www.nice.org.uk/ | `curl: (56) CONNECT tunnel failed, response 403` (HTTP 000) | NO |
| https://www.cochranelibrary.com/ | `curl: (56) CONNECT tunnel failed, response 403` (HTTP 000) | NO |
| https://pubmed.ncbi.nlm.nih.gov/ | `curl: (56) CONNECT tunnel failed, response 403` (HTTP 000) | NO |
| https://dailymed.nlm.nih.gov/dailymed/ | `curl: (56) CONNECT tunnel failed, response 403` (HTTP 000) | NO |
| https://www.ncbi.nlm.nih.gov/books/ | `curl: (56) CONNECT tunnel failed, response 403` (HTTP 000) | NO |
| https://www.healthychildren.org/ | `curl: (56) CONNECT tunnel failed, response 403` (HTTP 000) | NO |
| https://icd.who.int/ | `curl: (56) CONNECT tunnel failed, response 403` (HTTP 000) | NO |

Reachable hosts: 0 of 11.

## Notes on earlier results (not re-tested here)

- Agent A recorded `getaddrinfo ENOTFOUND icd.who.int` and `getaddrinfo ENOTFOUND www.healthychildren.org` earlier (research/sources/SOURCE_REGISTER.md section 2). This probe returned the proxy 403 for the same hosts. The failure class changed between probes; both are recorded here and neither is retried.
- Agent A recorded cdc.gov as a 403 policy denial; this probe agrees.

## Consequence for batches

- No source page was retrieved in this session by agent B. Every claim that depends on a page is UNVERIFIED and stays out of record bodies (work order item 3).
- Schema requires at least one claim and at least one source per record (medical-record.schema.json: `claims.minItems` 1, `sources.minItems` 1; each source requires `accessed`, `locator`, `license`). A record without retrieved sources would carry only UNVERIFIED content, so no record body can be written honestly. Batch 1 is therefore BLOCKED(external: proxy policy 403 on all candidate authoritative hosts).
- Owner action needed: allow the hosts listed above in the session network settings (OWNER_QUESTIONS item 9). After that, this probe is re-run before any batch.
- Not probed in this file: ESHRE, ASCCP, FIGO, Lullaby Trust, NIAID, ACOG, FDA, which agent A listed separately. Not added to the candidate list because the work order named the candidates above.

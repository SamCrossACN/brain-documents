# F-02: Event collection tool to APIM event endpoint

| | |
|---|---|
| **ID** | F-02 (added while building the Solution Hub; no ID in the source documents) |
| **From** | Event collection tool |
| **To** | APIM event endpoint |
| **Data** | Events (HTTPS) |
| **Mode** | Automated |
| **Mechanism** | Event forwarding to APIM |
| **Lifecycle** | Target state (new) |
| **Change** | New |
| **Workstreams** | WS3 |
| **Owner of sending side** | Event Collection team (lead) |
| **Owner of receiving side** | Integrations / API Management team |

## What it is

The event collection tool sends events to the APIM endpoint, which does not exist yet. WS3 supplies requirements; the Integrations team designs, builds and runs the endpoint.

## What happens to it

New (WS3 Task 12).

## Notes and risks

- Who owns the endpoint in Integrations and their lead time are open questions.

## Related tasks

- [WS3 Task 12: APIM Endpoint](../03_WS3_Event_Collection/12 APIM Endpoint.md)
- [WS3 Task 6: Event Collection Tool Setup](../03_WS3_Event_Collection/06 Event Collection Tool Setup.md)

## Sources

- `03_WS3_Event_Collection.md`
- `03_WS3_Event_Collection/02 Event Collection Tool Selection.md`
- `03_WS3_Event_Collection/06 Event Collection Tool Setup.md`
- `03_WS3_Event_Collection/07 Wrapper Libraries.md`
- `03_WS3_Event_Collection/12 APIM Endpoint.md`

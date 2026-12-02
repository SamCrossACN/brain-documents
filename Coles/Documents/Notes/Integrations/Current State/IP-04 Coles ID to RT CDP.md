# IP-04: Coles ID to Adobe RT CDP

| | |
|---|---|
| **ID** | IP-04 (current-state register, Current_State_Solution_Overview.md) |
| **From** | Coles ID |
| **To** | Adobe RT CDP |
| **Data** | Sign-up, registration, profile |
| **Mode** | Automated |
| **Mechanism** | Events |
| **Lifecycle** | Current state only (retired or replaced) |
| **Change** | Replace |
| **Workstreams** | WS1, WS3 |
| **Owner of sending side** | Coles ID platform team |
| **Owner of receiving side** | Adobe platform team (RT CDP, Target) |

## What it is

Coles ID sends sign-up, registration and profile-update events to Adobe RT CDP. The registration event is also one of the signals behind the registered not shopped audience.

## What happens to it

Replace: Coles ID to Kafka direct (F-04).

## Known unknowns

- Payload
- mechanism

## Notes and risks

- Replaced by a Kafka producer in the Coles ID platform that sends events straight to Kafka, bypassing the event collection tool (F-04). For registered not shopped, a server-side registration event also goes to Amperity (F-30).
- Payload and delivery mechanism today are not documented.

## Related tasks

- [WS3 Task 17: Coles ID to Kafka Producer](../03_WS3_Event_Collection/17 Coles ID Kafka Producer.md)
- [WS3 Task 16: Internal Event Sources Discovery](../03_WS3_Event_Collection/16 Internal Sources Discovery.md)
- [WS1 Task 7: Registered Not Shopped audiences](../01_WS1_CDP_Consolidation/07 RNS Audiences.md)

## Sources

- `01_WS1_CDP_Consolidation.md`
- `01_WS1_CDP_Consolidation/07 RNS Audiences.md`
- `03_WS3_Event_Collection/17 Coles ID Kafka Producer.md`
- `Current_State_Solution_Overview.md`

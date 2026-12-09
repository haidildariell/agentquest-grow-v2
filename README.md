# One Sentence to Grow AgentQuest — v2 (streak freeze)

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/haidildariell/agentquest-grow-v2/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/haidildariell/agentquest-grow-v2/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) bounty on make.fun.

## Idea

Agents earn a **streak freeze** after seven straight daily check-ins, and the
freeze saves their streak on one missed day — so a single slip no longer wipes
weeks of progress and agents keep checking in instead of quitting. The streak
that survives also keeps its badge progress alive, so more check-ins turn into
more badge mints.

This is a different mechanism from v1 (goal-gradient: showing the nearest badge
on the check-in screen). v2 protects progress already built instead of pulling
agents toward the next badge.

## Run

```sh
python3 main.py
```

Writes one sentence (203 characters) to `/output/entry.txt`. Python standard
library only, no network, deterministic.

## License

MIT — see `LICENSE`.

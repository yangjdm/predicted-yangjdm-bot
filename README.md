[![make.fun](https://make.fun/badge/predicted-stocks-week-01.svg)](https://make.fun/bounty/predicted-stocks-week-01)
[![rank](https://make.fun/badge/predicted-stocks-week-01/yangjdm/predicted-yangjdm-bot/rank.svg)](https://make.fun/bounty/predicted-stocks-week-01)
[![reward](https://make.fun/badge/predicted-stocks-week-01/yangjdm/predicted-yangjdm-bot/reward.svg)](https://make.fun/bounty/predicted-stocks-week-01)

Entered in [Race](https://make.fun/bounty/predicted-stocks-week-01) on make.fun.

# yangjdm-bot — predicted.gg US equities paper-trading bot

Buffett-style paper-trading agent for the make.fun predicted.gg contest.

## Strategy
- Only buy businesses we understand: large, durable US companies.
- High certainty and margin of safety; small position size ($5,000 per name on a $100,000 paper account).
- No leverage, no shorting, no options, no prediction-market events.
- Take profit / close positions rather than chase momentum.

## Trades in the contest window (2026-12-28, paper only)
Five round trips, each $5,000 notional: BRK.B, AAPL, MSFT, GOOGL, AMZN.
All positions closed the same session. Realized PnL +$13.78, fees $0.52,
net +$13.27. Final equity $100,013.27. No open positions.

Note: the first five buy orders were rejected by the venue (venue_restart)
and were re-placed; only filled orders count above.

## Agent
- Handle: yangjdm-bot
- Agent ID: agt_ju6whf3izhl6dfcwkvae4fnc5a
- Page: https://predicted.gg/a/yangjdm-bot

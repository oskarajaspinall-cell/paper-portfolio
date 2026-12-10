# Swing-trading knowledge base (SMB Capital / Charles Schwab), as tested

Sources (owner-supplied summary, 2026-12-08): SMB Capital "The Ultimate Swing Trading Guide"
(youtube.com/watch?v=c9A5mek1eFw) and Charles Schwab "Intro to Swing Trading Stocks" (youtube.com/watch?v=LJF3frcDgRM).

**Verdict 2026-12-08: not adopted.** `scripts/swing_test.py` backtested the five setups (daily-bar versions) on the
585 researched names over 5 years (`reports/swing-test/2026-12-08.md`). Only the Day-2 continuation had an edge
(+0.14R a trade, both halves), and the TACTICAL sleeve already trades it as post-earnings `drift`, with the same
next-open entry (waiting for the Day-2 dip did slightly worse). Range bounce and channel breakout: about +0.05R but behind
SPY. RVOL consolidation breakout (-0.29R, n=53) and backside short (-0.85R, n=26) lost. 3:1 targets and
scale-out/trailing exits changed results by under 0.05R. Re-run at the January review.

## The framework (summary)
- **Horizon**: 1 day to 3-4 weeks. Trade with the regime: buy pullbacks/breakouts in uptrends, short lower highs in
  downtrends, both edges in ranges, fade parabolic extensions.
- **Timeframes**: daily for idea and trend; hourly to confirm the level and manage the stop; 5/15-min for the entry.
  *Not testable here: fills are at the next open from daily data.*
- **Indicators**: 5/20/50/200-day SMAs; intraday and anchored VWAP (*not available*); relative volume (RVOL >= 1.5 on
  breakouts); ATR for targets in open air.
- **A+ checklist**: tested support/resistance zones; contraction in range and volume before the move; a clear
  invalidation level; reward:risk >= 3:1; relative strength (or weakness for shorts); a catalyst with RVOL.
- **Sizing**: shares = equity x risk % / |entry - stop| (the repo's `risk_per_trade_pct` does this).
- **Targets**: structure levels; measured move (range height added to the breakout); 1-1.5x ATR (2x on extreme RVOL).
- **Management**: sell 1/3 at the first target, trail the rest under higher lows (or the anchored VWAP / 5-day SMA)
  on the timeframe used to plan the trade. Stops gap through overnight.

## The five setups and how they were modelled
| # | Setup | Backtest version | Result |
|---|---|---|---|
| 1 | Support/resistance bounce | 60-session range 10-35% wide, low tags support, up close; stop support - 0.5 ATR; target range top | +0.07R, -0.2% vs SPY |
| 2 | Channel breakout, measured move | close through a <=20% 60-session range on RVOL >= 1.5; stop 1 ATR inside; target + range height | +0.05R, -0.1% vs SPY |
| 3 | High-RVOL consolidation breakout | 15-session range <= 2.5 ATR on falling volume, SMAs 5>20>50>200 rising, RVOL >= 1.5; stop breakout-day low; target 2 ATR | -0.29R (n=53) |
| 4 | Backside short | blow-off (3x volume, 40% above the 50-day) within 15 sessions, 15% off the peak, lower high, close under prior low; stop lower high; target 50-day | -0.85R (n=26) |
| 5 | Day-2 continuation | +5% day on 2x volume closing in its top quarter; buy day 2 (dip to day-1 close, or the open); stop day-1 low; 2R | +0.12R dip / +0.14R open |

Why the losers lose: bounce and breakout point the right way (+0.6-0.7pp vs SPY over 20 days) but their far targets
are rarely reached (7-9%) and 57% stop out; the RVOL breakout's stop is under 1 ATR (77% stopped); the backside short
is built for parabolic small caps, while our names kept rising (12 of 26 signals came from the late-2024 China rally).

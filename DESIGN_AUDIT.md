# Design Audit

## Pivot Goal

The first playable set worked technically but leaned too much on reaction speed, timers, and moving-target pressure. This pivot shifts the games toward light-strategy casual puzzles where the player scans visible constraints, chooses a short sequence, and understands why a near miss happened.

## Pulse Sorter

- Current core mechanic: queue and buffer sorting. The player parks visible pulses in three buffer slots, then feeds matching colors into gate orders.
- Too reaction-speed based: no. The falling pulse timer was removed.
- Thinky but casual fit: strong. The player reads the front of each gate, chooses which queue item to park, and avoids clogging the buffer. It asks for 2-4 step planning without hidden math or serious puzzle-test framing.
- Concrete redesign plan completed: replaced the falling-pulse clicker with a finite 12-clear puzzle, three buffer slots, visible gate sequences, move budget, win/loss state, restart, and keyboard shortcuts for buffer slots.

## Orbit Shepherd

- Current core mechanic: limited-move spatial routing. The player moves colored satellites one adjacent grid cell at a time onto matching orbit targets while spark cells block routes.
- Too reaction-speed based: no. Real-time drift, moving sparks, shields, and timer scoring were removed.
- Thinky but casual fit: medium-strong. The player scans route length, blockers, and target positions, then chooses which satellite to route first. The grid is small enough to stay casual, and the move budget creates a visible near miss.
- Concrete redesign plan completed: replaced indirect physics steering with a 5x5 board, four satellites, four matching orbit cells, fixed spark blockers, 10 moves, selected-piece feedback, win/loss state, and restart.

## Echo Lanes

- Current core mechanic: layered reveal order clearing. The player clears a visible target order using only each lane's top tile and a two-slot buffer.
- Too reaction-speed based: no. Sequence preview, countdown pressure, and memory-speed failure were removed.
- Thinky but casual fit: strong. The player scans the next target, lane tops, hidden layers, and buffer capacity. The core choice is whether to clear now or park a wrong tile to reveal something better.
- Concrete redesign plan completed: replaced timed sequence recall with four tile stacks, hidden lower layers, a 10-step target order, two buffer slots, 16 moves, progress display, win/loss state, restart, and lane keyboard shortcuts.

## Remaining Tuning Notes

- Pulse Sorter may benefit from a second level layout once the base buffer loop is playtested.
- Orbit Shepherd is the simplest puzzle and may need one extra blocker or one fewer move if it feels too easy.
- Echo Lanes has the richest tactical texture and should be checked for whether the fixed target order creates enough viable routes.

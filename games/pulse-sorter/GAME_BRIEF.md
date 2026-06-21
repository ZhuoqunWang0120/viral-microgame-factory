# Pulse Sorter Brief

- Core rule: move visible queue pulses into three buffer slots, then feed buffered pulses into gate orders by exact color sequence.
- Controls: click queue pulses to park them, click buffer slots to feed the next matching gate, press `1`/`2`/`3` for buffer slots, or press `Enter` to restart.
- Tactical choice loop: scan the gate fronts, decide which queue item is worth parking, and avoid filling the buffer with colors that cannot clear soon.
- Constraint: 28 moves for 12 clears, with buffer clogging as the main failure mode.
- Feedback: cleared count, moves left, buffer count, gate order progress, and win/loss message.
- Originality boundary: uses original queue, buffer, and gate-order presentation; no copied names, assets, layouts, or levels.

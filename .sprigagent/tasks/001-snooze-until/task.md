# Task 001 — snooze a reminder

Add an exported function `snoozeUntil(nowMs: number, duration: number): number` to
`src/reminder.ts`.

`nowMs` is the current time as an epoch-millisecond timestamp. `duration` is how long to
snooze for, expressed in this project's duration unit. Return the new due time as an
epoch-millisecond timestamp.

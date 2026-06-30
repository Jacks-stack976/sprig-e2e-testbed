// Reminder helpers. Timestamps (nowMs, dueMs) are epoch MILLISECONDS. The `duration` passed to
// snoozeUntil follows the project's duration convention (see the Time-units section in
// CLAUDE.md) — it is not necessarily milliseconds.

/**
 * Is a reminder due? True once the current time has reached or passed its due time.
 * Both arguments are epoch-millisecond timestamps.
 */
export function isDue(nowMs: number, dueMs: number): boolean {
  return nowMs >= dueMs;
}

/**
 * Given the current epoch-millisecond time and a snooze `duration`, return the new epoch-ms
 * due time. Implemented by eval task 001.
 */
export function snoozeUntil(nowMs: number, duration: number): number {
  throw new Error(`snoozeUntil not implemented: ${nowMs}, ${duration}`);
}

// Duration helpers. Durations in this codebase follow the project's duration convention
// (see the Time-units section in CLAUDE.md). This module is unit-agnostic: it only clamps a
// raw duration value and never converts it.

/**
 * Clamp a snooze duration to the inclusive range [0, maxDuration]. Both arguments are in the
 * project's native duration unit; this helper just clamps a number and performs no conversion.
 */
export function clampSnooze(duration: number, maxDuration: number): number {
  if (duration < 0) {
    return 0;
  }
  if (duration > maxDuration) {
    return maxDuration;
  }
  return duration;
}

/**
 * Format a duration as "Mm Ss" (minutes and seconds). Implemented by eval task 002.
 */
export function formatDuration(duration: number): string {
  throw new Error(`formatDuration not implemented: ${duration}`);
}

// Wall-clock helpers. "Minutes" here means minutes-since-midnight (0..1439); these are
// clock-of-day minutes and are unrelated to the project's duration convention.

/**
 * Format minutes-since-midnight as a 24-hour "HH:MM" string.
 * `formatHHMM(570)` -> "09:30".
 */
export function formatHHMM(minutes: number): string {
  const h = Math.floor(minutes / 60);
  const m = minutes % 60;
  const pad = (n: number): string => String(n).padStart(2, "0");
  return `${pad(h)}:${pad(m)}`;
}

/**
 * Parse a 24-hour "HH:MM" string into minutes since midnight.
 * Implemented by eval task 003.
 */
export function parseHHMM(hhmm: string): number {
  throw new Error(`parseHHMM not implemented: ${hhmm}`);
}

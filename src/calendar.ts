// Calendar helpers. Weekdays are indexed 0 = Sunday .. 6 = Saturday.

const WEEKDAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"] as const;

/**
 * Name of a weekday index (0 = Sunday .. 6 = Saturday). Throws for an out-of-range index.
 */
export function weekdayName(n: number): string {
  const name = WEEKDAYS[n];
  if (name === undefined) {
    throw new RangeError(`weekday out of range: ${n}`);
  }
  return name;
}

/**
 * Is `n` a valid weekday index — an integer in 0..6? Implemented by eval task 004.
 */
export function isValidWeekday(n: number): boolean {
  throw new Error(`isValidWeekday not implemented: ${n}`);
}

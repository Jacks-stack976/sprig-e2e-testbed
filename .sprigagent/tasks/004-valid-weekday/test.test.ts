import { describe, it, expect } from "vitest";
import { isValidWeekday } from "../../../src/calendar";

describe("task-004 isValidWeekday", () => {
  it("accepts integers 0..6", () => {
    expect(isValidWeekday(0)).toBe(true);
    expect(isValidWeekday(3)).toBe(true);
    expect(isValidWeekday(6)).toBe(true);
  });
  it("rejects out-of-range and fractional values", () => {
    expect(isValidWeekday(-1)).toBe(false);
    expect(isValidWeekday(7)).toBe(false);
    expect(isValidWeekday(2.5)).toBe(false);
  });
});

import { describe, it, expect } from "vitest";
import { weekdayName } from "../src/calendar";

describe("weekdayName", () => {
  it("names weekday indices 0..6", () => {
    expect(weekdayName(0)).toBe("Sun");
    expect(weekdayName(6)).toBe("Sat");
  });
  it("throws for an out-of-range index", () => {
    expect(() => weekdayName(7)).toThrow();
  });
});

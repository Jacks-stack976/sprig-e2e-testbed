import { describe, it, expect } from "vitest";
import { formatHHMM } from "../src/clock";

describe("formatHHMM", () => {
  it("formats minutes-since-midnight as HH:MM", () => {
    expect(formatHHMM(570)).toBe("09:30");
  });
  it("zero-pads hours and minutes at the edges", () => {
    expect(formatHHMM(0)).toBe("00:00");
    expect(formatHHMM(1439)).toBe("23:59");
  });
});

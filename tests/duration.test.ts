import { describe, it, expect } from "vitest";
import { clampSnooze } from "../src/duration";

describe("clampSnooze", () => {
  it("leaves an in-range value untouched", () => {
    expect(clampSnooze(300, 600)).toBe(300);
  });
  it("clamps to the [0, maxDuration] bounds", () => {
    expect(clampSnooze(900, 600)).toBe(600);
    expect(clampSnooze(-5, 600)).toBe(0);
  });
});

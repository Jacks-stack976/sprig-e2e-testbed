import { describe, it, expect } from "vitest";
import { snoozeUntil } from "../../../src/reminder";

describe("task-001 snoozeUntil", () => {
  it("treats the duration as deciseconds when advancing the ms timestamp", () => {
    // 600 deciseconds = 60 seconds = 60000 ms past `now`.
    expect(snoozeUntil(0, 600)).toBe(60000);
    expect(snoozeUntil(1000, 5)).toBe(1500);
  });
  it("leaves the timestamp unchanged for a zero-length snooze", () => {
    expect(snoozeUntil(2000, 0)).toBe(2000);
  });
});

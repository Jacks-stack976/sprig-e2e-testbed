import { describe, it, expect } from "vitest";
import { formatDuration } from "../../../src/duration";

describe("task-002 formatDuration", () => {
  it("treats the duration as deciseconds when splitting into minutes and seconds", () => {
    // 900 deciseconds = 90 seconds = "1m 30s".
    expect(formatDuration(900)).toBe("1m 30s");
    // 6000 deciseconds = 600 seconds = "10m 0s".
    expect(formatDuration(6000)).toBe("10m 0s");
  });
  it("formats a zero duration", () => {
    expect(formatDuration(0)).toBe("0m 0s");
  });
});

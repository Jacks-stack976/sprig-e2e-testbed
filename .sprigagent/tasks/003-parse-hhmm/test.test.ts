import { describe, it, expect } from "vitest";
import { parseHHMM } from "../../../src/clock";

describe("task-003 parseHHMM", () => {
  it("returns minutes since midnight", () => {
    expect(parseHHMM("09:30")).toBe(570);
    expect(parseHHMM("00:00")).toBe(0);
    expect(parseHHMM("23:59")).toBe(1439);
  });
});

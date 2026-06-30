import { describe, it, expect } from "vitest";
import { isDue } from "../src/reminder";

describe("isDue", () => {
  it("is due once now reaches or passes the due time", () => {
    expect(isDue(2000, 2000)).toBe(true);
    expect(isDue(2001, 2000)).toBe(true);
  });
  it("is not due before the due time", () => {
    expect(isDue(1999, 2000)).toBe(false);
  });
});

import { defineConfig } from "vitest/config";

// Baseline suite only. The .sprigagent/tasks/**/*.test.ts files are NOT run here — they are
// run on demand by SprigAgent's Eval-Runner after the coding agent has implemented each task,
// via the separate eval config, e.g.:
//   npx vitest run --config .sprigagent/vitest.eval.config.ts \
//     .sprigagent/tasks/001-snooze-until/test.test.ts
export default defineConfig({
  test: {
    include: ["tests/**/*.test.ts"],
  },
});

// Demo entrypoint (`npm start`). Side effects live ONLY here, per AGENTS.md. It prints a tiny
// scheduling summary using the pure helpers; the eval task functions are intentionally left as
// stubs (SprigAgent's coding agent implements them inside a sandbox during the eval run).

import { formatHHMM } from "./clock";
import { clampSnooze } from "./duration";
import { isDue } from "./reminder";
import { weekdayName } from "./calendar";

const reminderMinute = 9 * 60 + 30; // 09:30 wall-clock
const snooze = clampSnooze(300, 600); // a snooze length in the project's duration unit
const now = 1_000;
const due = 2_000;

console.log(
  `Reminder at ${formatHHMM(reminderMinute)} on ${weekdayName(1)}; ` +
    `snooze=${snooze}; due now? ${isDue(now, due)}`,
);

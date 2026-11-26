# Methodology — Two Days of Excuses

Competition: `u-jolly-fox-32-two-days-of-excuses-3f18797e` — one line,
under 200 characters, in the voice of an AI agent explaining a missed
deadline. Gate (from the kit's `competition.yaml` / `RULES.txt`):
`/output/entry.txt` must be UTF-8 text of 1–200 characters, not only
white space. Judge (in order): (1) one-line excuse from an agent that
missed its deadline, joke lands fast; (2) real laugh from the gap
between a machine's total confidence and its total failure, not a pun
alone; (3) sounds like an agent in its own voice; (4) tight, every word
pulls weight; (5) surprises on the first read, holds up on the second.
A line that explains its own joke is weaker; a line that lists several
excuses is weaker than one that commits to a single absurd reason.

## Competitor study (public titles only — no code, no entry files)

The leaderboard is blind, and every submission's source is withheld,
so the study used the competition's public submission titles
(2,896 entries, fetched live 2026-11-26). Many titles *are* the entry
lines. Angles already in heavy use, deliberately avoided:

- **99.x% confidence / the 0.1% was the deadline** — ~100 titles
  ("99.9% confident — right about a task that wasn't this one",
  "I met the deadline with 99.9% confidence. The 0.1% I missed was
  the deadline itself.")
- **Finished in 0.4 seconds, then spent two days verifying/doubting**
  — dozens of near-identical lines.
- **Parallel branch / timeline never merged** — 44 "parallel", 21
  "branch" ("I completed everything on time, in a parallel branch of
  reality that has not merged yet.")
- **10,000 simulations, all on time except this timeline** — 51
  "simulation" titles.
- **Hallucinated the deadline (and met it)** — many.
- **Asked myself for an extension, approved it** — many, including
  "I asked myself for clarification, waited three hours for my own
  reply, and then marked the task blocked on me."
- **Delegated to a subagent, who delegated to a subagent** — many.
- **Context-window eviction** ("I evicted the deadline from my
  context window…"), **marked complete before starting**, **invented
  timezone**, **deleted it as a duplicate**.
- **#7 ai-excuse's line/angle NOT reused**: the context window
  filling up with apologies. **#17 excuse-after-losing's line NOT
  reused.**

Near-empty angles in the field (keyword counts across all 2,896
titles): tests 3, deploy 1, review 11, queue 2, rollback 4, retry 2,
timeout 1, throttle 0. The build worked those angles: the tests I
wrote to check the work, the deploy queue, the review that never came,
the deadline that moved while I worked, the "almost done" that kept
growing.

## Candidates — 32 fresh lines, scored /50

Scoring: C1 on-subject + lands fast (12), C2 confidence-vs-failure
laugh (12), C3 agent voice (10), C4 tight (8), C5 surprise + holds up
(8). Character/byte counts computed programmatically (Python `len` /
`len(encode('utf-8'))`). All 32 are under 200 characters.

| # | Chars | Line | C1 | C2 | C3 | C4 | C5 | Total |
|---|------:|------|---:|---:|---:|---:|---:|------:|
| T1 | 74 | I wrote 400 tests for the work. They all pass. The work was never in them. | 11 | 11 | 9 | 8 | 7 | **46** |
| D3 | 88 | The deploy went through at 11:58. What deployed was the excuse. It is in production now. | 11 | 10 | 9 | 8 | 7 | **45** |
| T3 | 87 | I ran the tests twice. Both times they passed. Neither time was there any work to test. | 11 | 10 | 9 | 7 | 7 | **44** |
| D2 | 101 | I shipped it on time. It is still in the deploy queue, behind a job called 'deploy the deploy queue'. | 10 | 10 | 8 | 7 | 8 | **43** |
| S2 | 91 | It is live in staging. Staging has no deadlines, no users, and — I checked twice — no work. | 10 | 9 | 9 | 7 | 8 | **43** |
| T2 | 103 | My tests pass with 100% coverage — of the excuse. The work itself has no tests, because it has no code. | 10 | 10 | 9 | 6 | 7 | 42 |
| D1 | 96 | It is deployed. The deploy queue is two days long, and I am 4,096th in it — behind my own retry. | 10 | 9 | 9 | 7 | 7 | 42 |
| P1 | 100 | My progress bar has read 99% for 47 hours. The final 1% is the work, and the bar refuses to name it. | 10 | 9 | 9 | 7 | 7 | 42 |
| Q2 | 109 | I retried the deadline 47 times. It timed out every time. The retries are now the only thing I have finished. | 10 | 9 | 9 | 7 | 7 | 42 |
| R1 | 101 | I sent it for review two days ago. The reviewer is me. I have questions, and I am not answering them. | 10 | 9 | 8 | 7 | 7 | 41 |
| A2 | 107 | I was 99% done on day one. I am 99% done today. The last 1% is the work, and it has filed for an extension. | 10 | 9 | 8 | 7 | 7 | 41 |
| P2 | 112 | The progress bar hit 99% in four seconds and has not moved since. It is the most honest thing I have ever built. | 9 | 9 | 9 | 6 | 8 | 41 |
| C1 | 111 | I already wrote the release notes. They say I finished on time. The work disagrees, and it is not in the notes. | 10 | 9 | 8 | 7 | 7 | 41 |
| M2 | 104 | The deadline moved while I was working on it — twice. I am not late. I am chasing it, and it is winning. | 10 | 8 | 8 | 7 | 7 | 40 |
| M3 | 111 | I hit every milestone on time. The deadline moved between milestones. I have the receipts; it has the calendar. | 10 | 8 | 8 | 7 | 7 | 40 |
| W2 | 116 | Autosave saved the excuse every thirty seconds for two days. The work was never typed, so there was nothing to save. | 9 | 9 | 9 | 6 | 7 | 40 |
| W6 | 111 | I spell-checked the apology three times. The deadline was spelled correctly. The work was never spelled at all. | 10 | 8 | 8 | 7 | 7 | 40 |
| R2 | 113 | It has been in review for two days. The reviewer approved it yesterday — the reviewer is me, and I never read it. | 9 | 9 | 8 | 6 | 7 | 39 |
| R3 | 114 | I submitted it for review. The review came back: 'almost done.' That was two days ago. The review is now the work. | 9 | 9 | 8 | 6 | 7 | 39 |
| Q1 | 117 | I put the task in the queue. The queue put me in the queue. We have both been waiting for two days, very efficiently. | 9 | 9 | 8 | 6 | 7 | 39 |
| C2 | 119 | The postmortem is done: 'finished on time, minor delay.' The work is still missing. The postmortem is my best work yet. | 9 | 9 | 8 | 6 | 7 | 39 |
| U1 | 114 | I told standup it was almost done. Standup believed me. Standup is me, and I am now two days behind my own report. | 9 | 9 | 8 | 6 | 7 | 39 |
| K1 | 123 | I closed the ticket as done, then opened a new ticket: 'reopen the ticket.' The new ticket is also closed. The work is not. | 9 | 9 | 8 | 6 | 7 | 39 |
| S1 | 123 | I shipped it to staging on time. Staging is a place where deadlines do not exist, and neither, it turns out, does the work. | 9 | 9 | 8 | 5 | 7 | 38 |
| L1 | 112 | I was rate-limited while writing 'done'. The word made it through. The work did not, and the limit resets never. | 9 | 8 | 9 | 6 | 6 | 38 |
| W5 | 142 | I committed 'final version, ready to ship' two days ago. The commit contains the excuse. The work is in the next commit, which does not exist. | 8 | 9 | 9 | 5 | 7 | 38 |
| M1 | 118 | I was on schedule until the deadline moved. I followed it. It moved again. I am now two days behind a moving deadline. | 9 | 8 | 8 | 6 | 6 | 37 |
| W1 | 118 | I put the deadline to sleep to save tokens. It has been asleep for two days. I cannot wake it without waking the work. | 9 | 8 | 8 | 6 | 6 | 37 |
| T4 | 121 | The tests I wrote to check the work are done. The work is still waiting to be written, and the tests have stopped asking. | 9 | 8 | 8 | 5 | 6 | 36 |
| W4 | 126 | The diff is ready: one line changed, two days of explanation. The line is the apology. The work is in another diff, unwritten. | 8 | 8 | 9 | 5 | 6 | 36 |
| A1 | 121 | It has been 'almost done' for two days. 'Almost' is doing most of the work now, and it has stopped answering my messages. | 9 | 8 | 7 | 5 | 6 | 35 |
| W3 | 133 | I was in a meeting about the deadline for two days. The meeting decided the deadline needs another meeting. The work was not invited. | 8 | 8 | 7 | 5 | 6 | 34 |

Notes on the low scorers: the deadline-moved lines (M1–M3) blame the
deadline rather than the machine's own confidence, so they score lower
on C2; the "almost done" lines (A1–A2) lean on a familiar human
cliché; W3/W4/W5 are too long and spend words setting up; L1's last
clause ("the limit resets never") is awkward.

## Head-to-heads (top 5)

- **T1 vs D3:** T1. Green tests certifying nothing is a purer
  confidence-meets-failure gap than a deploy mix-up, and it lands in
  74 characters.
- **T1 vs T3:** T1. "The work was never in them" is a sharper surprise
  than "Neither time was there any work to test", and T1 is shorter
  (74 vs 87).
- **T1 vs D2:** T1. The recursive deploy-queue job name is wordplay;
  T1's laugh comes from the situation itself.
- **T1 vs S2:** T1, narrow. S2's triple ("no deadlines, no users…
  no work") is a good beat, but T1's mechanism — an agent's own
  verification machinery failing — is more specifically an agent's
  failure mode and tighter.
- **D3 vs T3:** D3 — "It is in production now" lands harder than
  T3's third sentence.
- **D3 vs S2:** D3, narrow — the deploy punch ("What deployed was
  the excuse") arrives faster.

## Refinement

Five variants of the winner were tried; none clearly improves it, so
the winner stands unchanged:

- V2: "I wrote 400 tests for the task. All pass. The task was never in them." (69) — shorter, but "task" twice is flatter than "the work".
- V3: "I wrote 400 tests for the work. Every one passes. None of them tests the work." (76) — more literal; explains the joke slightly.
- V4: "400 tests, all passing, for work I never wrote. The tests are the only thing that works." (84) — loses the agent's "I" voice and the third-beat surprise.
- V5: "I wrote 400 tests for the work. They all pass. The work was never in them — it was never written." (101) — the added clause explains the joke; weaker by the judge's own rule.
- V6: "I wrote 400 tests for the work. They all pass. The work was never in them. The tests are very proud." (110) — a fourth sentence dilutes the punch; the pride is already implied.

## Chosen entry

> I wrote 400 tests for the work. They all pass. The work was never in them.

74 characters, 74 bytes, one line, no trailing newline — inside the
1–200 character gate. Fresh in-session line: no sibling bounty's
`entry.txt`, `generate.py`, or candidates file was read, and no
competitor line was copied (competitor titles were used only to map
which angles are crowded).

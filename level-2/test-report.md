# Test report: Module 1.2 four-blocks table

## Result

All 6 tests passed on commit 8b5290b.

## Tests I ran

All tests were run on commit 8b5290b, exactly as written in level-2/scope.md.

1. The file exists. PASS
   Ran: ls level-2/four-blocks.md
   Saw: level-2/four-blocks.md

2. Exactly 3 column headers with the exact names. PASS
   Ran: head -n 1 level-2/four-blocks.md
   Saw: | Block | Where I found it in Claude | A real job it could do for me |

3. Exactly 4 data rows, in order. PASS
   Ran: cat level-2/four-blocks.md
   Saw: 4 lines starting with | after the divider, first cells in order:
   Connectors, Projects, Skills, Sharing.

4. It renders as a table on GitHub. PASS
   Ran: open https://github.com/dylandoming34/ai-foundations/blob/main/level-2/four-blocks.md
   Saw: a grid with 3 columns, 1 header row, and 4 data rows, each value in its own cell.

5. Only the table is in its commit. PASS
   Ran: git show --name-only HEAD (right after committing the table)
   Saw: only level-2/four-blocks.md listed for commit 8b5290b.

6. Columns 2 and 3 match my scope. PASS
   Ran: cat level-2/four-blocks.md and compared each row to scope.md by eye.
   Saw: all 4 rows match word for word, including punctuation and the → arrows.

## What did not go as planned

- I pushed the scope by mistake with only the headings (commit 3085cc4). It did not matter, because I filled in the scope and pushed it (commit 2c334e6) before the agent built anything.
- Claude Code was not in manual mode. The agent ran a command (head -n 1 and git status) without asking me first; it showed "Allowed by auto mode." The command only read files and changed nothing. I still ran all 6 tests myself afterward.

## Limits of these tests

- Test 6 was a check by eye, so it could miss characters that look the same on screen, such as two slightly different arrow characters.
- Test 4 was also a visual check: I judged the table by looking at the GitHub page, not by running a command.
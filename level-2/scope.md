

# Scope: Module 1.2 four-blocks table

## What it does
Creates a file at level-2/four-blocks.md containing a Markdown table that summarizes my Module 1.2 notes on the four building blocks of Claude.

Column headers, in this order:
1. Block
2. Where I found it in Claude
3. A real job it could do for me

Rows, in this order:
1. Connectors | Settings → Plugins → Connectors; also the + (add) button in the message box | Reading Microsoft's Copilot release notes pages for my software tracking project instead of guessing
2. Projects | Left sidebar → Projects | Keeping my course notes and the software tracking brief in one place so I don't have to re-explain them
3. Skills | Settings → Plugins → Skills | A release write-up skill that turns any release into date / title / what / features / plan / URL
4. Sharing | Same Skills page, where items say "from your organization" | David or Bonner running a skill I build without me walking them through it


## What it does not do
- The agent creates only level-2/four-blocks.md and does not create or change any other file.
- The table has only the 3 columns and 4 rows listed above (no title, links, or notes).
- The agent does not commit or push; I do that myself.

## How I will know it works

1. The file exists.
   Check: ls level-2/four-blocks.md
   Pass if: the terminal prints level-2/four-blocks.md (not "No such file or directory").

2. Exactly 3 column headers with the exact names.
   Check: head -n 1 level-2/four-blocks.md
   Pass if: the line has exactly 3 cells between the | marks, reading left to right
   Block / Where I found it in Claude / A real job it could do for me,
   with the same spelling and capital letters. Extra spaces around the | marks don't count.

3. Exactly 4 data rows, in order.
   Check: cat level-2/four-blocks.md, then count the lines that start with |
   after the divider line (the |---|---|---| line).
   Pass if: there are exactly 4 such lines, and the first cell of each reads,
   in order: Connectors, Projects, Skills, Sharing (same spelling and capitals).

4. It renders as a table on GitHub (run after pushing).
   Check: open https://github.com/dylandoming34/ai-foundations/blob/main/level-2/four-blocks.md
   Pass if: the page shows a grid with 3 columns, one header row, and 4 data rows below it, each value in its own cell.
   Fail if: the page shows the raw | and - characters instead of a grid.

5. Only the table is in its commit.
   Check: git show --name-only HEAD
   (run right after I commit the table, before I commit anything else)
   Pass if: below the commit message, the only file listed is level-2/four-blocks.md.

6. Columns 2 and 3 match my scope.
   Check: cat level-2/four-blocks.md and compare each row to the rows under "What it does."
   Pass if: all 4 rows match word for word, including punctuation and the → arrows.
   Extra spaces around the | marks don't count.
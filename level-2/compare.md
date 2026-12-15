# Module 2.3 comparison

## 1. What I did by hand in Module 2.2
I skipped 2.2, so my hand workflow was setting up this portfolio repo myself: mkdir, git init, created compare.md and gi-verify.txt, git add, git commit, and gh repo create --public --push. I ran each command one at a time and saw each result before the next.

## 2. What the agent did differently
In a separate practice repo (agent-practice), Claude Code did init, first commit, branch, file change, push, pull request and merge.
- It bundled several steps into one command with && (e.g. ls -A && git init && echo ... > README.md && git add && git commit && git log).
- It ran extra checks I didn't ask for: ls -A, git log --online, git status --short, cat README.md.
- It used >> to append the second line instead of overwriting the file, which was correct.
- When I typed a request into a session running in the wrong folder (~/GI), it checked, changed nothing, and asked what I meant.
- When the push failed with an authentication error, it checked the remote and gh login, then pushed with a one-time credential setting instead of changing my global git config.
- Before merging, it checked the PR state and whether it could merge.

## 3. One thing the agent could have done better, and what I changed
It added a line to every commit message that I never asked for. From git show HEAD on the first commit:

    Initial commit: add README

    Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

    +This is a practice repo for Module 2.3.

The diff itself matched my request (one file, one line), but the commit message included the Co-Authored-By line. The same line appeared on the branch commit ("Add second line to README"). The first commit was also authored with a made-up local email (dylandominguez@Dylans-MacBook-Air.local). I set my git name and email and had the agent amend the commit with --amend --reset-author, then confirmed with git show HEAD that the author was Dylan Dominguez <dylandoming34@users.noreply.github.com>. I also checked the PR's Files changed tab: only README.md, one added line, original line untouched.

## 4. What I would check first next time
- Which folder the agent is running in before I give it instructions.
- That git name, email and GitHub login are set up before starting, so the agent doesn't have to work around them.
- The commit message, not just the diff, since that's where the unrequested change showed up.
- Tell the agent about changes I make outside its session (it didn't know I had run gh auth setup-git).
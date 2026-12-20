# Group contract - Assignment 2 (Expression Analysis Toolkit)

Complete this file in the first week, commit it, and do not delete the headings. Replace every
`<...>` placeholder with your own text. Delete the member and signature lines you do not need
(groups have 3 or 4 members). The marker checks that no `<...>` placeholder is left.

## 1. Group and members

- Group ID: G01
- Member 1: Lee Hui Zhen, A24CS0259, Core Implementer & Repo Host (data cleaning, ExpressionDataset core, interpretation Sec 1)
- Member 2: Wang Rongying, X26EC0010, Coordinator & Integration Implementer (metadata merge, group summary, README, interpretation Sec 2 & 5)
- Member 3: Muhammad Luqman Bin Mohd Azmi, A24CS0138, NumPy Implementer & Tester/Reviewer (normalisation, gene filter, ruff & AI log, interpretation Sec 3)
- Member 4: Seah Zhang Jian, A24CS0297, Statistical Analyst & QA Tester (Welch t ranking, pipeline verification, interpretation Sec 4 & 6)

## 2. Roles

Suggested roles: coordinator (keeps the plan and the issue list), analyst (docs/interpretation.md and the
checks of the results), implementer (src/a2_expression.py), tester (tests and ruff), reviewer (reads every change
before it is merged). Everybody writes code and everybody commits. Roles rotate after the first
two weeks. In the first phase, each member acts as an implementer for their assigned functions in `src/a2_expression.py` while Member 1 hosts the repository and Member 3 tracks linting and the shared AI log. Once the core functions are written, everyone rotates into tester, reviewer, and analyst duties so that every member writes unit tests in `tests/test_a2_expression.py`, reviews teammates' commits, writes their assigned section of `docs/interpretation.md`, and understands every line of code before the individual Q&A.

## 3. How we make decisions

We discuss project decisions face-to-face after class or in our WhatsApp group chat. We aim to reach a consensus first by checking the Assignment 2 specification and `pytest` requirements. If we disagree on an implementation or design detail, we explain each option and take a group vote, with Member 1 breaking a tie if needed. All final decisions and task updates are recorded in our WhatsApp group chat so everyone stays aligned.

## 4. Meetings and communication

We meet face-to-face once a week after class to review progress and divide upcoming tasks. If anyone cannot attend in person, we hold a Google Meet session at night when everyone is free. For daily coordination and quick questions, we use our WhatsApp group chat, and every member replies within 4 hours.

## 5. Rules for Git and for code

- Every member works under their own name: `git config user.name` and `user.email` are set on every machine.
- Every member makes at least 3 commits of real work. Nobody commits for somebody else.
- Commit messages say what changed and why. Small commits are better than one big commit.
- Always run `git pull` before editing files, verify `python -m pytest` and `ruff check src` pass before pushing small commits to `main`, and ask at least one teammate in WhatsApp to review changes to `src/a2_expression.py` or `docs/interpretation.md`. Never edit `data/` or `ruff.toml`.

## 6. If someone does not contribute

We remind each other in our WhatsApp group chat so everyone completes their assigned functions, tests, and documentation on time or earlier. If a member falls behind, we talk with them first to check whether they are stuck on a bug or Git issue and help unblock them. If someone still does not contribute or make their required commits, we will email the lecturer to inform her so she can use the Git commit history and individual Q&A to adjust marks fairly.

## 7. Use of AI tools (see the Assignment 2 brief)

We keep ONE shared AI_USE_LOG.md. Under AI Level 2 (assistant, with disclosure), each member logs their own AI prompts immediately (including exact prompt, output summary, verification method, and edits made), and Member 3 audits the log before submission. Before accepting any AI-suggested code or text, the member reads every line, runs `python -m pytest` and `ruff check src`, tests edge cases, and rewrites as needed so they can defend it. Every member is responsible for the whole submission, including AI use by others, can explain every line, and signs the log and this contract. We never give an AI tool real patient or participant data.

## 8. Signatures

- Signed: Lee Hui Zhen, A24CS0259, 16 Dec 2026
- Signed: Seah Zhang Jian, A24CS0297, 20 Dec 2026
- Signed: Muhammad Luqman bin Mohd Azmi, A24CS0138, 20 Dec 2026
- Signed: <Wang Rongying>, <X26EC0010>, <19 Dec 2026>

# AxelrodAlpha — IMC Prosperity 4

Private repository for our IMC Prosperity 4 hackathon competition toolkit.

## Structure

```
AxelrodAlpha/
├── algorithms/          # Our trading algorithms (the alpha)
├── backtests/           # Backtest output logs (gitignored)
├── data/                # Custom data files
└── references/          # Reference implementations (git submodules)
    ├── nabayansaha-backtester/   # PRIMARY backtester (pip install -e from here)
    ├── kevin-fu1-backtester/     # Reference: OOP architecture
    ├── xeeshan85-backtester/     # Reference: visualizer integration
    └── rust-backtester/          # Reference: Rust speed comparison
```

---

## Setup (first time)

```bash
# 1. Clone the repo with submodules in one shot
git clone --recurse-submodules <this-repo-url>
cd AxelrodAlpha

# 2. Create and activate venv
python3 -m venv venv
source venv/bin/activate          # macOS/Linux
# venv\Scripts\activate           # Windows

# 3. Upgrade pip (required for pyproject.toml editable installs)
pip install --upgrade pip

# 4. Install the primary backtester in editable mode (source stays modifiable)
pip install -e ./references/nabayansaha-backtester
```

Verify with:
```bash
prosperity4btest --help
```

---

## Running a Backtest

```bash
source venv/bin/activate
prosperity4btest algorithms/trader.py 0            # all days in round 0
prosperity4btest algorithms/trader.py 0-0          # round 0, day 0 only
prosperity4btest algorithms/trader.py 0 --merge-pnl --out backtests/run1.log
```

Upload `backtests/*.log` to the hosted visualiser (client-side, safe — data never leaves browser):
👉 https://kevin-fu1.github.io/imc-prosperity-4-visualizer/

---

## Updating Reference Submodules

Pull the latest upstream changes from any reference repo at any time:

```bash
# Update a single submodule
git submodule update --remote references/nabayansaha-backtester

# Or update all at once
git submodule update --remote

# Commit the pinned hash bump
git add .
git commit -m "Refs | nabayansaha-backtester | Update to latest upstream"
```

---

# Git Workflow

## Branching Model

| Branch | Contributor | Purpose |
| :----- | :---------: | ------: |
| `main` | PR from `develop` | Stable branch. Contains reviewed, working algo submissions only. |
| `develop` | PR from `feature/*` | Integration branch. Merge here once your feature is tested and backtest results are clean. |
| `feature/your-feature-name` | Developers | Personal working branches for new strategies, signals, or backtesting experiments. |

**Example branch names:**
```
feature/emeralds-mm
feature/tomatoes-momentum
feature/round2-arb
feature/logger-integration
```

## Branching Flow

1. Pull the latest changes:
```bash
git fetch --all
git checkout develop
git pull origin develop
# -- OR --
git rebase origin/develop
```

2. Create a new branch from `develop`:
```bash
git checkout -b feature/emeralds-mm
```

3. Work locally and commit frequently _(see commit rules below)_.

4. Push your branch:
```bash
git push origin feature/emeralds-mm
```

5. Create a Pull Request into `develop` once done _(refer to PR checklist below)_.

---

## Commit Guidelines

### Commit Message Convention

**Follow the format:**
```
MACRO | Micro | Description
```

`MACRO` = top-level domain (Strategy, Backtester, Data, Infra, Refs, System)
`Micro` = specific component or product
`Description` = concise present-tense action (~80 chars max)

**Examples:**
```
Strategy | Emeralds MM    | Add fair value computation with spread threshold
Strategy | Tomatoes       | Implement momentum signal with EMA crossover
Backtester | Runner       | Fix position limit enforcement for ASH_COATED_OSMIUM
Backtester | Logger       | Integrate visualiser-compatible Logger class
Data | Round 1            | Add INTARIAN_PEPPER_ROOT historical CSV
Refs | nabayansaha        | Update submodule to latest upstream commit
System | Admin            | Reorganise algorithms/ directory structure
Infra | venv              | Add pip upgrade step to README setup
```

### Guidelines and Collaboration Notes

- **Pull or rebase** before pushing to avoid merge conflicts.
- Keep feature branches atomic — one branch per strategy or experiment.
- Document methodology, parameters, and backtest results inside the algo file or a paired `.md` note.
- Commit messages: use present tense ("Add", not "Added"); keep descriptions under ~80 characters.
- **Squash** small related edits under one commit before opening a PR.

---

## Pull Request Checklist

Before creating a PR from your `feature/*` branch into `develop`, go through this checklist.
Every commit that ends up in `develop` or `main` must be runnable — no half-broken states.
We use a rebase-squash-merge workflow to keep a clean, linear history.

1. Sync with remote:
```bash
git fetch --all
```

2. Rebase feature branch onto latest `develop`:
```bash
git checkout develop
git pull origin develop

git checkout feature/your-branch-name
git rebase develop

# If conflicts arise, resolve them, then:
git add .
git rebase --continue
```

3. Check commit history and squash _(refer to Squash Commits section below)_.

4. Verify:
   - Backtest runs cleanly with `prosperity4btest`
   - No hardcoded file paths
   - No raw API keys or secrets committed
   - Commit messages follow `MACRO | Micro | Description`

5. Open PR on GitHub from `feature/your-branch-name → develop`; fill in title, description, and self-review the diff.

6. Another teammate cross-checks the MACROs and backtest results before approving the merge.

---

## Squash Commits

> **Note:** Only squash the _latest_ commits on your branch — don't touch shared history.

1. Identify how many commits to squash:
```bash
git log --oneline

# Commits since last push to remote
git log origin/feature/your-branch-name..HEAD --oneline

# Commits since branching from develop
git log origin/develop..HEAD --oneline
```

2. Start interactive rebase:
```bash
git rebase -i HEAD~N    # N = number of commits to squash
```

3. In the vim editor: leave the **first** commit as `pick`, change the rest to `s` (squash):
```
pick 1234abc Strategy | Emeralds MM | Add fair value skeleton
s    5678def Strategy | Emeralds MM | Fix edge case at position limit
s    9abcd12 Strategy | Emeralds MM | Add unit test for spread logic
```
Vim quick reference: `i` = insert mode · `Esc` = normal mode · `:wq` = save & quit · `:q!` = quit without saving

4. Edit the combined commit message to summarise all squashed changes:
```
Strategy | Emeralds MM | Add fair value, fix position edge case, add spread test
```

5. Force-push safely:
```bash
git push origin feature/your-branch-name --force-with-lease

# If you get an error because squashed commits were already pushed:
git fetch --all
git push origin feature/your-branch-name --force-with-lease
```

---

## Resolving Conflicts During Rebase

When rebasing onto `develop`, Git may stop with:
`CONFLICT (content): Merge conflict in algorithms/trader.py`

```bash
# List conflicted files
git status

# Open each file — look for markers:
# <<<<<<< HEAD
# # your feature branch version
# =======
# # develop branch version
# >>>>>>> develop
# Manually resolve, then:

git add algorithms/trader.py
git rebase --continue

# To abort and return to pre-rebase state:
git rebase --abort

# When done:
git log
git rebase -i HEAD~N
git push origin feature/your-branch-name --force-with-lease
```

Quick tips:
- Resolve one file at a time; don't panic if you see many conflicts.
- Use your IDE's conflict tool (VS Code, Cursor) — it highlights your version vs theirs.
- After resolving, run `prosperity4btest algorithms/trader.py 0` to confirm the algo still runs.

---

## Collaborators

- Samarth Soni

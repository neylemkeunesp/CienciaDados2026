---
name: unesp-google-classroom
description: >-
  Use this skill whenever the user asks to access UNESP's Google Classroom
  (@unesp.br), create a new topic/section (sessão/tópico), post lecture
  materials (notebooks, Google Colab links, slides PDF), or create an
  assignment (atividade avaliativa) with a due date and rubric from this
  course repository.
---

# UNESP Google Classroom Publishing Skill

This skill standardizes how course lessons from `CienciaDados2026` (UNESP -- Instituto de Biociências de Botucatu) are published to **Google Classroom** (`https://classroom.google.com/`) under the instructor's `@unesp.br` account.

## Safety & Course Rules

1. **Never publish answer keys (`Gabarito_*.ipynb`)** to students.
2. **Verify git push status for Colab links**: Google Colab links (`https://colab.research.google.com/github/...`) pull from GitHub `main`. Warn the user if local notebooks or PDFs have uncommitted/unpushed changes, or prefer direct file upload when files are not yet pushed.
3. **Never bypass login/2FA**: If Google/UNESP SSO asks for credentials, 2FA, or course selection, pause and ask the user to complete authentication in the visible browser window.
4. **Confirm destructive actions**: Never delete existing topics, materials, or assignments unless explicitly instructed.

## Workflow

### Step 1: Prepare the Publishing Payload

Run the helper script to compute the exact due date (default: `+8` days at `23:59`), assemble the Colab/GitHub URLs, and inspect local files for the target lesson folder:

```bash
python3 .agents/skills/unesp-google-classroom/scripts/prepare_payload.py \
  --aula Aula12 \
  --topic "Visualização Científica" \
  --due-days 8
```

Review the generated JSON output carefully (topic name, exact due date in `YYYY-MM-DD` and `DD/MM/YYYY`, material links, assignment description, and whether any local files still need to be pushed to GitHub).

### Step 2: Choose the Execution Path

#### Path A — Interactive Browser Automation (Default, No API Setup Required)

Use the `browser` subagent to operate `https://classroom.google.com/` directly in Chrome using the instructor's `@unesp.br` session. Follow the detailed UI checklist in [references/classroom_ui_steps.md](./references/classroom_ui_steps.md):

1. Open `https://classroom.google.com/`.
2. If not logged in to the `@unesp.br` account, pause and ask the user to sign in.
3. Open the target course (e.g., *Ciência dos Dados I: Análise Exploratória*). If multiple courses exist and the target is ambiguous, ask the user which course to select.
4. Go to **Atividades** (*Classwork*).
5. Create the **Tópico** (*Topic*) with the requested section name (e.g., `Visualização Científica`) if it does not already exist.
6. Create the **Material** item (lecture notebook Colab link + slides PDF link/upload) under that topic.
7. Create the **Atividade** (*Assignment*) item under that topic with:
   - Title and instructions from `classroom_tarefa.md` (or prepared payload)
   - Link to the student exercise notebook (`Lista_Exercicios_*.ipynb` in Colab)
   - Points (default: `10`)
   - Due date computed in Step 1 (`+N` days at `23:59`)
   - Topic set to the newly created section.
8. Verify in the **Atividades** tab that the topic, material, and assignment (with correct due date) are visible, and report back to the user.

#### Path B — Headless Google Classroom API (Optional, Requires OAuth Credentials)

If the instructor has configured Google Cloud OAuth credentials (`credentials.json` or `token.json`) with Classroom scopes, run:

```bash
python3 .agents/skills/unesp-google-classroom/scripts/publish_classroom.py \
  --payload /tmp/classroom_payload.json \
  --course-id <COURSE_ID> \
  --dry-run
```

Remove `--dry-run` to execute the API calls (list courses first with `--list-courses` if `COURSE_ID` is unknown).

## Validation Checklist

Before concluding, confirm:
- [ ] Topic exists with the exact requested title.
- [ ] Student-facing materials (practice notebook + slides) are attached and linked to the topic.
- [ ] Assignment has the exact requested due date and time (`23:59`).
- [ ] No `Gabarito_*.ipynb` was attached or shared with students.
- [ ] User is notified if local git changes need `git push` for Google Colab links to reflect the latest edits.

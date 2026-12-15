# AA4 Unit 2 Workshop Exercise: Avoiding Prosecution!

## The scenario

You've been brought in as a **data consultant** to **Calder Health Supplies**.

It started as a small online shop selling medicines, skincare and health products. It grew quickly: it now has around 1,000 staff, buys from 100 suppliers, and has hundreds of registered customers on its website. The database grew with it. Sheets were added when someone needed them, columns were copied from one place to another, and nobody has had time to step back and look at the whole thing.

The Managing Director now wants to use AI in three ways:

1. **Personalised recommendations and offers.** An AI vendor will train a model on customer purchase history so the website can recommend products and target discounts.
2. **An AI-assisted pay and bonus review.** HR will upload staff data to an AI tool to suggest pay band changes and flag "outliers".
3. **Copilot on the database.** Staff will be able to "just ask it questions" about customers, staff and sales.

**Before any of that happens, they've asked you to audit the data.** Whatever is in this database is what the AI will learn from, act on and repeat at scale.

> All of the data is fictional.

---

## Setup (about 3 minutes)

### Option A: GitHub Codespaces (recommended, nothing to install)

You need a free GitHub account. If you don't have one, create one at [github.com/signup](https://github.com/signup).

1. On this repository page, click the green **Code** button.
2. Choose the **Codespaces** tab, then **Create codespace on main**.
3. Wait for it to build (the first time takes 1 to 2 minutes).
4. The **data browser** opens automatically in a new browser tab. If it doesn't, open the **PORTS** tab at the bottom of the screen and click the globe icon next to **Data browser (8001)**.

If your browser blocks the pop-up, allow pop-ups for github.dev or use the PORTS tab as above.

If the data browser ever stops, open the terminal in the Codespace and run:

```bash
bash .devcontainer/start.sh
```

When you've finished, stop the Codespace (Code > Codespaces > ... > Stop) so it doesn't use up your free hours.

### Option B: Docker on your own machine

```bash
docker compose up --build
```

Then open <http://localhost:8001>.

### Option C: Excel (if GitHub or Docker is blocked at work)

Download [`Spreadsheet Dataset.xlsx`](Spreadsheet%20Dataset.xlsx) (click the file, then the download icon). Each table is on its own sheet. Filters, lookups and pivot tables will do everything you need.

Think about whether you *should* paste this data into Copilot or any other AI tool before you do.

---

## Using the data browser

- The home page lists every table. Click one to browse it, 50 rows at a time.
- Click the **cog** on any column heading to **sort**, **filter** or **Facet by this** (group and count the values).
- Further down the database page are **two AI extracts** that have been prepared for the AI projects. Open them. They join tables together the way the AI would see them.
- There's a **SQL** box on the database page if you want it. **You don't need SQL to complete this exercise.**

---

## Your brief

Work in your breakout group. You have about **35 minutes**.

### 1. Find the problems (15 mins)

Review the database and log as many issues as you can. Look for:

- **Personal data** covered by UK GDPR, and any **special category** data
- Sensitive data that's **stored when it shouldn't be**, or **kept longer than it needs to be**
- **Security** problems
- **Data quality and structure** problems: duplicates, wrong formats, things that don't match up between tables
- What changes when tables are **joined together**, as in the two AI extracts

Some problems are obvious. Some only appear when you look across tables or think about what the data *reveals* about people.

### 2. Grade them (5 mins)

Give each issue a priority: **High**, **Medium** or **Low**. Link each one to the Data Protection Principle(s) it breaks:

1. Lawfulness, fairness and transparency
2. Purpose limitation
3. Data minimisation
4. Accuracy
5. Storage limitation
6. Integrity and confidentiality (security)
7. Accountability

### 3. Fix them (15 mins)

Work through your issues in priority order and decide what you'd recommend. Not everything can be fixed by changing the database. For each issue, think about whether you need:

- a **technical** change (delete, mask, encrypt, restrict access, add validation or keys)
- a **process** change (policy, retention schedule, training, review step)
- a **conversation** with customers, staff, suppliers or a regulator
- a **decision** about whether one of the AI projects should go ahead in its current form

Use [`Worksheet.docx`](Worksheet.docx) to record your findings (copy it into Word or OneNote if that's easier).

### 4. Be ready to share

Each group will share:

- your **single highest priority issue**, and why
- **one issue that would change what the AI learns or does**
- **one thing you'd tell the MD before Copilot is connected to this database**

---

## How this links to your Unit 2 task

Your Task 2 governance framework asks you to explain the lawful basis for processing, whether data minimisation has been applied, where bias could enter, and what controls you'd put in place. This is the same thinking applied to someone else's data. Most of the issues you'll find here have a close cousin in your own organisation.

---

## For coaches

`scripts/build_db.py` loads `Spreadsheet Dataset.xlsx` into SQLite as-is (no cleaning). The two AI extracts are defined as saved queries in `metadata.yml`. The answer key is held separately and is not in this repository.

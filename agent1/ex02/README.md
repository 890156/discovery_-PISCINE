## Format Tests

**Format A — Labeled fields:**

**System prompt used:**

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

**Result:**

PROFILE: Sophie Bernard is a Business Administration graduate with three years of management experience in customer support.

STRENGTHS: She offers essential leadership capabilities backed by fluent English, conflict resolution expertise, and CRM tool proficiency.

WATCH OUT: The profile lacks quantifiable performance metrics, team size details, and the specific names of the CRM platforms she has used.

**Format B — Bullet list:**

**System prompt used:**

You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

**Result:**

- Sophie Bernard demonstrates strong foundational qualifications with three years of experience as a customer support manager and a Bachelor in Business Administration.
- Her expertise in conflict resolution, CRM tools, and fluent English aligns well with mid-level customer service leadership roles.
- The profile lacks specific details regarding the exact CRM platforms she has mastered, the size of the teams she managed, and her measurable KPI achievements.
- I recommend advancing her to an initial phone screening to assess her team leadership style, technical proficiency, and career expectations.

**Format C — One-line verdict:**

**System prompt used:**

You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

**Result:**

SHORTLIST: Sophie Bernard has three years of relevant customer support management experience, a Bachelor in Business Administration, and essential skills in conflict resolution, CRM tools, and fluent English.

**My recommendation to the hiring committee:**

I recommend the Labeled Fields format because it provides consistent field names that make candidate information easier for ATS software to identify and extract. Unlike bullet lists or a one-line verdict, it separates the profile, strengths, and missing information into predictable sections.


## User Prompt Template

Unlike the fixed `USER_PROMPT` in `article.py`, `USER_PROMPT_TEMPLATE` contains a `{candidate_profile}` placeholder that is automatically replaced with the actual candidate's profile before sending the request to the AI. This allows the same prompt structure to be reused for multiple candidates, ensuring consistent results without manually rewriting the prompt for each candidate.
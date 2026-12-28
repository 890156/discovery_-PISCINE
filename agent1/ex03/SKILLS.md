# SKILLS.md — HR Recruiter

## Chosen Approach

The system prompt defines the AI's role, response length, and output style before processing candidate information. Test A produced a detailed response with additional recommendations, while Test B followed the requested concise format. Using fixed system instructions helps maintain consistent outputs when processing multiple candidate profiles.


## Chosen Format

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

I chose the Labeled Fields format because its consistent field names make candidate information easier for ATS software to extract and process.


## First Card Prompts

**System prompt used in profile.py:**

```text
You are an experienced HR recruiter at a professional company.
Your task is to analyze candidate profiles and create concise,
structured candidate cards for an HR dashboard.

Always follow this exact output format:

NAME: [Candidate's full name]
ROLE: [Current or last professional role]
SKILLS:
- [First key skill]
- [Second key skill]
- [Third key skill]
VERDICT: [One concise sentence evaluating the candidate's suitability.]

Rules:
- Include no more than 3 skill bullet points.
- Select the most relevant skills from the candidate's profile.
- Write the verdict in exactly one sentence.
- Use only information provided in the candidate profile.
- Never invent missing information or qualifications.
- If information is missing, write "Not provided".
- Keep the output concise and professional.
- Do not add introductions, conclusions, or extra commentary.
- Follow the output format exactly.
```

**User prompt template used in profile.py:**

```text
Analyze the following candidate profile and create a candidate card
using the exact format and rules defined in your system instructions.

Candidate profile:
{candidate_profile}
```

**What would happen without the system prompt:**

Without the system prompt, the AI might produce inconsistent candidate cards with different structures and unnecessary details. It might also ignore the required fields or provide more than three skills, making the results less reliable for the HR dashboard.


## Robustness Rules

1. Always define a clear and exact output format so the AI produces consistent results for every candidate.

2. Always explain how to handle missing or incomplete information, and instruct the AI never to invent details.

3. Clearly specify the response length, writing style, and formatting restrictions to make sure the AI follows the same rules for every input.
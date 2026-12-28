## Format Robustness

**Which candidate broke my format:**

Candidate 3 challenged the format because the profile contained no information. However, neither prompt broke the required format. Both prompts successfully handled the empty profile while maintaining their expected output structures.

**How I handled the incomplete profile:**

In the labeled format, I instructed the AI to write "Not provided" for the missing name, role, and skills, and to state that there was not enough information to assess the candidate. In the prose format, I instructed it to explain the missing information in exactly three plain sentences without inventing any details.

**How I adapted for the prose version (plot twist):**

I kept the same information and recruiter assessment but changed the output instructions. Instead of using field labels such as NAME, ROLE, SKILLS, and VERDICT, I instructed the AI to write exactly three plain sentences without headings or bullet points.

**3 rules for writing a robust system prompt:**

1. Define a clear and exact output format so the AI produces consistent results for every input.
2. Include explicit instructions for missing or incomplete information and never allow the AI to invent details.
3. Specify the response length, writing style, and formatting restrictions to keep outputs consistent across different profiles.
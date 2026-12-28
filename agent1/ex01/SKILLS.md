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
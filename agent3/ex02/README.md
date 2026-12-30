## Data vs Invention

### Test A — Generic Prompt (Without Client Data)

**Prompt:**

You are a sales representative at a software company.  
Write a short outreach email for a prospect  
in the healthcare industry.

**Result:**

**Subject:** Cutting down admin time at [Organization Name]

Hi [First Name],

With how busy things are in healthcare right now, I know teams at [Organization Name] are constantly balancing quality patient care with heavy administrative workflows.

At [Your Company], we build software that helps healthcare providers automate [specific process, e.g., patient intake / scheduling / clinical documentation] while staying fully compliant with data privacy standards. Recently, we helped [Similar Clinic/Hospital] cut their staff's administrative time by [X]%, allowing clinicians to focus more on patients rather than screens.

Would you be open to a brief 10-minute chat next week to see if we could help streamline things for your team?

Best regards,

[Your Name]  
[Your Title] | [Your Company]  
[Phone Number] | [Website Link]

### Test B — Data-Driven Prompt (With Client Data)

**Prompt:**

You are a sales representative at a software company.  
Here is the profile of a prospect:

Company: MediCare Solutions  
Industry: Healthcare  
Size: 120 employees  
Current tools: Excel, paper-based patient records  
Pain point: No centralized patient data system, heavy manual workload  
Contact: Sophie Nguyen, Operations Manager  
Note: Looking for a solution before their Q3 audit.

Write a short outreach email addressed to Sophie Nguyen.  
Reference at least 2 specific details from her profile.  
Do not invent any information that is not in the profile.

**Result:**

**Subject:** Centralizing patient data at MediCare Solutions ahead of your Q3 audit

Hi Sophie,

As the Operations Manager at a 120-employee healthcare organization like MediCare Solutions, I understand how relying on Excel and paper-based patient records without a centralized patient data system can create a heavy manual workload.

With your Q3 audit approaching, I would love to connect and discuss what you are looking for in a software solution to help centralize your patient data and reduce that manual workload.

Would you have a few minutes this week for a brief introductory call?

Best regards,

[Your Name]  
Sales Representative  
[Your Company Name]


## Reading the Room

### Step 2 — Without the system prompt

Hi Sophie,

I am reaching out to you as the Operations Manager at MediCare Solutions, a 120-employee company in the healthcare industry.

I understand you currently use Excel and paper-based patient records, have no centralized patient data system, and face a heavy manual workload.

Since you are looking for a solution before your Q3 audit, would you be open to connecting?

Best regards, [Your Name]

### Step 2 — With the system prompt

Hi Sophie,

I understand that as Operations Manager at MediCare Solutions, a 120-employee healthcare company, relying on Excel and paper-based patient records creates a heavy manual workload.

Because you currently have no centralized patient data system and are looking for a solution before your Q3 audit, I wanted to reach out.

Would you be open to a brief conversation about what you need in a new system ahead of the audit?

Best, [Your Name]


## First Email

### System Prompt

```text
You are a professional sales representative at a software company.

Your task is to write short, personalized, and professional
outreach emails using the client profile provided.

Follow these rules strictly:
- Never invent or assume any client information.
- Use only details explicitly provided in the client profile.
- Address the email to the correct contact by name.
- Reference at least 2 specific details from the client profile.
- Do not invent product features, services, statistics,
  customer success stories, or business results.
- Do not claim that our company offers a specific solution
  unless that information is provided.
- Do not make promises or unsupported claims.
- If information is missing, do not guess or create details.
- Write between 5 and 8 lines for the email body.
- Count the greeting and sign-off as lines.
- Keep the subject line separate from the email body.
- Do not add unnecessary signature fields or placeholders.
- Use a friendly, professional, and natural tone.
- End with a clear and simple call to action.
- Do not invent meeting dates, durations, or commitments.
- Return only the email without explanations.
```

### User Prompt Template

```text
Write a personalized outreach email using the following
client profile.

Client profile:
{client_profile}

Requirements:
- Address the correct contact by name.
- Include at least 2 specific details from the profile.
- Write 5 to 8 lines in the email body, including the greeting and sign-off.
- Keep the subject line separate.
- Use only information explicitly provided in the profile.
- Do not invent product features, statistics, results,
  promises, meeting dates, or missing information.
- End with a clear and natural call to action.

Return only the email without explanations or comments.
```
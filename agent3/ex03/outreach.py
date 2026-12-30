"""
outreach.py
--------
Base script for Agentic 3x0 - Feed the Machine

This script:
  1. Loads your API key from the .env file
  2. Reads client profiles from clients.txt
  3. Sends each profile to the AI with your prompts
  4. Generates index.html with the generated emails

Unlike the previous scripts, this one passes real external data
to the AI automatically. You do not type context by hand.

Your only task: fill in the two sections marked below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 outreach.py
"""

import os
import re
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE    = 0.4   # Low enough for consistent tone, enough for natural writing
MAX_TOKENS = 1200   # Emails must be short: 5 to 8 lines

SCRIPT_DIR              = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE        = os.path.join(SCRIPT_DIR, "index.html")
HTML_EMAILS_PLACEHOLDER = "<!-- ORIGINAL_CLIENT_EMAILS -->"
HTML_UPDATED_EMAILS_PLACEHOLDER = "<!-- UPDATED_CLIENT_EMAILS -->"
CLIENTS_FILE            = os.path.join(SCRIPT_DIR, "clients.txt")


# ============================================================
# HTML template
# ============================================================


HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Outreach Emails</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Sales Outreach</p>
            <h1 class="publication-name">Prospect Emails</h1>
            <p class="publication-tagline">Data-driven. Personal. Actually sent.</p>
        </div>
    </header>

    <main class="container">
        <h2>Original Emails</h2>
        <div class="emails-list">
            <!-- ORIGINAL_CLIENT_EMAILS -->
        </div>

        <h2>Updated Emails (Uncertainty Handling)</h2>
        <div class="emails-list">
            <!-- UPDATED_CLIENT_EMAILS -->
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 3x0 &mdash; Feed the Machine &mdash; Discovery Piscine AI</p>
    </footer>

    <script>
        const lists = document.querySelectorAll(".emails-list");

        lists.forEach(list => {
            if (list && list.children.length === 0) {
                list.innerHTML = '<p class="empty-state">Run outreach.py to see outreach emails here.</p>';
            }
        });
    </script>
</body>
</html>
"""



# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)
    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.
    Returns the response as a plain string.

    Temperature is intentionally low here (0.4).
    Sales emails need a consistent, professional tone.
    Creativity is less important than reliability.
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read client profiles from file
# ============================================================

def load_clients(filepath: str = CLIENTS_FILE) -> list:
    """
    Read client profiles from a text file.
    Profiles are separated by '---' on its own line.
    Returns a list of profile strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as outreach.py.")
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    clients = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            clients.append(clean)

    if not clients:
        print(f"  [ERROR] No client profiles found in '{filepath}'.")
        sys.exit(1)

    return clients


# ============================================================
# Generate index.html
# ============================================================


def generate_html(emails: list, placeholder: str,
                  html_content: str = HTML_TEMPLATE,
                  html_file: str = HTML_OUTPUT_FILE) -> str:
    """
    Generate email cards and insert them into the selected HTML placeholder.
    """

    html_emails = []

    for i, email_content in enumerate(emails, start=1):
        lines = email_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{line.strip()}</p>" if line.strip() else "            <br>"
            for line in lines
        )

        html_emails.append(
            f'        <div class="email-card">\n'
            f'            <div class="email-number">Client {i}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )

    all_emails = "\n\n".join(html_emails)
    html = html_content.replace(placeholder, all_emails)

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(emails)} email(s) written to '{html_file}'.")
    print()

    return html


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# SYSTEM_PROMPT         Your sales persona and the rules the AI must follow.
#                       Include the "never invent data" constraint here.
#
# USER_PROMPT_TEMPLATE  The request template for each client.
#                       {client_profile} is replaced automatically
#                       with the actual profile text from clients.txt.
#
# Reminder: temperature is 0.4 — consistent and professional.
#           You have 50 free API calls per day.
#           3 clients = 3 API calls. Write your prompts carefully.
# ============================================================





SYSTEM_PROMPT = """
You are a professional sales representative at a software company.

Write short, personalized, and professional outreach emails
using only the information provided in the client profile.

Follow these rules strictly:
- Never invent or assume client information.
- Never invent company products, services, features,
  capabilities, statistics, or business results.
- Do not claim that our company can solve a problem
  unless the profile explicitly provides that information.
- Address the contact by name only if a name is provided.
- Reference at least 2 specific profile details when available.
- If information is missing, do not guess or fill the gaps.
- For incomplete profiles, write a neutral introduction
  and ask a simple question to learn about the recipient's needs.
- Do not invent a company name or the recipient's identity.
- Write between 5 and 8 lines, including greeting and sign-off.
- Keep the subject line separate.
- Use a friendly, professional, and natural tone.
- End with a clear and simple call to action.
- Do not invent meeting dates or commitments.
- Return only the email without explanations.
"""

USER_PROMPT_TEMPLATE = """
Write a personalized outreach email using the following
client profile.

Client profile:
{client_profile}

Requirements:
- Use only information explicitly provided in the profile.
- Address the contact by name if available.
- Include at least 2 specific details when available.
- Never invent missing information or company capabilities.
- If the profile is incomplete, ask a neutral question
  instead of making assumptions.
- Write between 5 and 8 lines, including greeting and sign-off.
- Keep the subject line separate.
- End with a clear and natural call to action.

Return only the email without explanations.
"""

UPDATED_SYSTEM_PROMPT = SYSTEM_PROMPT + """

Additional rules for potentially outdated client data:
- Treat all client profile information as potentially outdated.
- Do not present potentially outdated details as definitely current.
- When referring to a tool or situation in the profile,
  use conditional wording such as:
  "If you are still using..."
  or "If this is still a priority..."
- Acknowledge uncertainty naturally and professionally.
- Do not apologize or add disclaimers about data accuracy.
- Do not mention outdated CRM data.
- Do not assume that the client's role, tools, or pain points
  are still the same.
- If information is missing, ask a neutral question.
- Keep the email concise and natural.
"""






# ============================================================
# Run
# ============================================================


if __name__ == "__main__":
    load_env()

    clients = load_clients()
    print(f"\n  Found {len(clients)} client profile(s) in '{CLIENTS_FILE}'.")

    original_emails = []
    updated_emails = []

    for i, client_profile in enumerate(clients, start=1):
        print(f"\n  Processing client {i} of {len(clients)}...")

        user_prompt = USER_PROMPT_TEMPLATE.format(
            client_profile=client_profile
        )

        original_email = call_ai(SYSTEM_PROMPT, user_prompt)
        original_emails.append(original_email)

        updated_email = call_ai(UPDATED_SYSTEM_PROMPT, user_prompt)
        updated_emails.append(updated_email)

    html_content = generate_html(
        original_emails,
        HTML_EMAILS_PLACEHOLDER
    )

    generate_html(
        updated_emails,
        HTML_UPDATED_EMAILS_PLACEHOLDER,
        html_content
    )

    print("  All 3 clients processed successfully!")


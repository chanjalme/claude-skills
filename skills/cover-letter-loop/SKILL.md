---
name: cover-letter-loop
description: "Use when Christian shares a job post and wants a cover letter. Triggers on 'cover letter', 'apply to this job', 'write a letter for this role', pasting a job description or job URL. Runs the full loop: pull resume facts + vault template, tailor to the post, output a .docx to ~/Downloads/[Company] - Cover Letter.docx, and log the application to the vault job tracker."
category: job-hunt
catalog_summary: "Job post to tailored .docx cover letter, logged"
---

# Cover Letter Loop

Closes the loop Christian currently does by hand. Job post in, finished document out, application logged.

## Inputs needed
A job post (text or URL). If only a URL, fetch it. If key facts are missing (company, role title, salary), ask once as a numbered list.

## Procedure
1. **Load template:** read vault `30 - Resources/Cover Letter Template.md` (vault root `/Users/chanjalme/Documents/ClaudeProject/Obsedian/sample/smaple1`). Follow its structure exactly.
2. **Load his facts:** pull resume/experience from the vault (search "resume", "experience", "LinkedIn"). Do not fabricate experience.
3. **Tailor:** map his real experience to the post's top 3-4 requirements. Match tone to the company. Filipino applicant, UTC+8, open to remote/PH roles.
4. **Write the .docx** to `~/Downloads/[Company] - Cover Letter.docx` using the `docx` skill.
5. **Log it:** append to the vault job tracker (search "job", "applications", "tracker") a row: date, company, role, salary range, link, status=applied.

## Style rules
- No em dashes. No AI filler ("I am excited to leverage..."). Plain, direct, specific.
- One page. Lead with the single strongest match to the role.
- Don't claim skills not in his actual history.

## Done check
Confirm: file written to the right path, tracker updated. Report both.

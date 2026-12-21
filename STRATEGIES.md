# Resume Strategies: Eazl Method + Additions

How the Data Scientist resume in this repo was built.

- **Part 1:** the Eazl method from the Udemy course *The Eazl Step by Step Guide to Writing a Great Resume*, all 10 steps, with how each one shows up in the resume.
- **Part 2:** the Eazl Anti Robot Protocol (ATS keyword optimization), 5 steps.
- **Part 3:** the Eazl AI prompts: what each one takes in and gives back, plus ready-to-use versions for picking the Big Six and writing job responsibilities.
- **Part 4:** strategies added on top of Eazl, each with the reason for it.

---

## Part 1: The Eazl method, step by step

### Step 1. Name and contact
- Write your name, credentials (if any), and contact info at the top.
- Hyperlink your email and LinkedIn (and GitHub).
- Save the file as first initial + last name + "Resume" (e.g. *HPundla Resume*).

*In this resume:* name, a headline, then one hyperlinked contact line.

### Step 2. Build your Big Six Skills
1. Find 2 to 3 job descriptions for the kind of job you want.
2. Pick 4 to 6 skills those postings ask for. A skill listed higher in a posting is a higher priority for the employer.
3. Blend them with your own specialties and interests. You can reword them later.
4. Use the **Big Six prompt** (Part 3) to speed this up.

*In this resume:* the Big Six came from three current Data Scientist postings (a senior data scientist role for AI and
predictive systems, an applied data scientist role for model pipelines, and a data scientist role for computer-vision
metrics). The skills they repeated most, in priority order:
1. Machine Learning & NLP Modeling
2. Experimentation & Model Evaluation
3. Python, SQL & Data Pipelines
4. LLM & Retrieval Systems
5. Production ML & Monitoring
6. Stakeholder Reporting & Analytics

### Step 3. Job titles, dates, organization names
- Hyperlink each organization name to its website.
- Group promotions within one organization, or a cluster of consulting or temporary roles, under one header.
- Use the **Role prompt** (Part 3) for this step and the next two.

### Step 4. Describe each organization
- Size (employees, revenue, or funding), major brands (partners, customers, suppliers), and what it does.
- Think of the journalist's questions: who, what, where.
- Estimates are fine; mark them with a tilde (~2,500 employees).

### Step 5. Describe each role generally
- One general line on your responsibilities or functions.
- Use it to show duties that prepare you for the target job.
- Need ideas? Look up job descriptions for that title and see how employers describe it.
- Save the high-impact details for the bullets.

### Step 6. Powerful body bullet points
- Build trust with **brands, quantities, and details**.
- 1 to 3 bullets per role (more is fine for long roles). Base each bullet on one Big Six skill, highest priority first.
- Try to use every Big Six skill somewhere. You **must** show the top-priority one.
- Polish with the Power Language Tool (strong action verbs).

*In this resume:* every bullet opens with its Big Six label, e.g. **Machine Learning & NLP Modeling:** Designed ...

### Step 7. Education and extras
- Education in the template's format.
- Add volunteering or relevant projects only if they support your case for this job.
- Keep "Other Relevant Information" relevant to the target role. A resume isn't your life story.
- Use the **Side Project prompt** and **Volunteer prompt** (Part 3) for these lines.

### Step 8. Smart summary (Executive Summary)
- The "Skills Summation" is a very general phrase that tells the reader what you are ("data scientist", "fundraising expert").
- Follow the template's structure, and add keywords if applying to a large organization:
  > A **[skills summation]** with **X years** of experience in **[industries]**.
  > A **[characteristic]** professional who specializes in **[skill]**, **[skill]**, and **[skill]**.
  > A **[specialist]** with a proven track record in **[keywords]**.
- Use the **Executive Summary prompt** (Part 3).

### Step 9. Proofread, polish, hyperlink
- Zero mistakes, and a professional email address.
- Hyperlink where it helps: LinkedIn, employers, clients, university, certificates.
- Run the **Anti Robot Protocol** (Part 2) for large organizations.
- In Google Docs, check that the document outline shows only the resume's sections.

### Step 10. Make it shareable
- If the resume is a Google Doc: Share, then "Anyone with the link can view".
- Shorten the link with a link-shortener into something simple (e.g. *rebrand.ly/yournameresume*).
- Download as PDF or .docx when an application needs a file.

*In this repo:* the shareable version is the PDF here. For a public link, use the copy without a phone number (Part 4, #11).

### Section order (Eazl template)
1. Name and contact
2. Executive Summary
3. Functional Expertise (Big Six, two columns of three)
4. Functional Expertise Demonstrated (experience)
5. Previous Roles (optional, one line each)
6. Relevant Projects
7. Education (plus Additional Professional Development, 4 maximum)
8. Other Relevant Information (tools, languages, awards)

### Personal adjustments agreed earlier (hybrid layout)
- A compact **Technical Skills** block sits right after Functional Expertise, because engineering recruiters and ATS
  look for the stack first. Because of that, there's no separate tools list at the bottom.
- Facts stay fixed across every version: titles, dates, numbers, and tools come only from real work.
- One production tool named per bullet. Extra tools go in Technical Skills.
- No keyword stuffing. Tailoring cuts what a job doesn't want and adds only what it requires or prefers.
- Every bullet is a responsibility bullet with a number.
- Keep one strong base resume per field, and tailor a copy for each job from that base.

---

## Part 2: The Anti Robot Protocol (ATS keyword optimization)

1. **Matching language:** find words and phrases common to the posting and job description, and work them into the
   summary, role descriptions, and bullets. A word cloud of the posting shows the most frequent terms.
2. **Buzzwords:** read the target company's About page for industry- or company-specific words, and use them,
   most easily in the summary ("...interested in {buzzwords}...").
3. **Titles:** where it's honest and appropriate, adjust a job title to match the posting's wording.
4. **Relevant software:** search the company or industry + "software" for tools they use. List ones you know;
   mark basic knowledge as such, e.g. *Stata (basic)*.
5. **Keyword audit:** run your finished resume through a word cloud and check the right words stand out.

Use the **Word Strategy prompt** (Part 3) for steps 1 and 2.

---

## Part 3: The Eazl AI prompts

The course comes with a set of AI prompts (saved in the *Prompts* Google Doc in my Drive). Each one starts with
general instructions (accurate, organized, short sentences, no flowery language), then a form to fill in. What each
one needs and returns:

| Prompt | You fill in | It returns |
|--------|-------------|-----------|
| **Big Six** | 2 job descriptions (`<jd1>`, `<jd2>`); up to 2 unique talents (`<talents>`) | 6 skills, each 27 characters or fewer, aligned to the postings with higher-listed skills first, with your talents blended in. Tip: for remote roles, add a talent like *Collaborating Remotely*. |
| **Word Strategy** | 2 job descriptions; 2 company About pages (`<about1>`, `<about2>`) | 8 matching phrases and 8 buzzwords, each ranked by how much it raises an ATS match score |
| **Role (Previous Job)** | Org name, industry, # employees, revenue, recognizable partners, job title, team size, a description of your work; 3 to 5+ sentences of accomplishments with brands, quantities, details; your Big Six | An organization description (under 200 characters), a role description (under 200 characters), and one bullet per Big Six skill (under 300 characters, formatted *Skill*: bullet), each with a 1 to 5 alignment score, sorted best first |
| **Side Project** | The Big Six skill it shows, start and stop dates, a description with brands, quantities, details | One line under 200 characters: **Skill**: summary (dates) |
| **Volunteer** | Organization, start and stop dates, description of the work | One line under 200 characters in the Eazl volunteer format |
| **Executive Summary** | Your full resume | A summary under 300 characters with a bold 1 to 5 word Skills Summary |

### Ready-to-use prompt: pick the Big Six
Paste into Claude with 2 to 3 postings and the base resume.

```text
You are a resume strategist using the Eazl Big Six method.

<jd1>
[paste job description 1]
</jd1>
<jd2>
[paste job description 2]
</jd2>
<jd3>
[optional: paste job description 3]
</jd3>
<talents>
[up to 2 unique talents, or leave blank]
</talents>
<resume>
[paste my base resume]
</resume>

Build my Big Six Skills:
1. List the skills the postings ask for, ranked. A skill listed higher in a posting, or under
   "required" or "ideal candidate", ranks higher. Show where each came from.
2. Pick 6 skills, each 27 characters or fewer, that match the top of that ranking AND that my resume
   can prove with a real bullet. Blend in my talents if they fit.
3. For each skill, name the resume bullet that proves it. If none does, say so; don't invent one.
4. List any posting skill that isn't in my resume, so I can tell you whether I have it.
Output: the 6 skills in priority order, then the evidence table, then the gaps.
```

### Ready-to-use prompt: write job responsibilities (org line, role line, bullets)
Run once per job.

```text
You are writing one job of my resume in the Eazl format.

<info>
Organization: [name]   Industry: [ ]   Employees: [~ ]   Revenue: [if known]
Recognizable partners or clients: [ ]
Job title: [ ]   Team size: [ ]   Dates: [ ]
What I did there: [general description]
</info>
<accomplishments>
[3 to 5+ sentences: what I built or changed, tools used, brands, quantities, results]
</accomplishments>
<skills>
[my Big Six, in priority order]
</skills>
<target_jd>
[optional: the posting I'm tailoring for]
</target_jd>

Write:
1. Organization description: under 200 characters; size, brands, what it does; use ~ for estimates.
2. Role description: one general line under 200 characters on my responsibilities.
3. Bullets: for each Big Six skill, give an alignment score 1-5 against my accomplishments, then a
   bullet under 300 characters formatted "Skill: bullet". Each bullet starts with a strong action
   verb, includes a number from my accomplishments, and names only one production tool.
   Use the target posting's own terms where they're true for me.
4. Sort bullets by score, highest first. Mark anything you had to assume.
Rules: use only facts I gave you. Don't invent numbers, tools, or titles.
```

---

## Part 4: Strategies added on top of Eazl

| # | Strategy | Why |
|---|----------|-----|
| 1 | **Target-title headline under the name** (e.g. "Data Scientist \| Machine Learning, NLP, Experimentation & LLM Systems") | Recruiters search ATS by title. A headline gives the title match when past job titles differ from the target role, and it tells a reader in one glance what role this is for. |
| 2 | **Standard experience heading**: "Professional Experience (Functional Expertise Demonstrated)" | Many ATS parsers (Workday, Taleo, iCIMS) find the work history by looking for the word "Experience". Keeping Eazl's name in brackets keeps the method and avoids a parsing miss. |
| 3 | **Spell out acronyms once**: "natural language processing (NLP)", "retrieval-augmented generation (RAG)" | Some recruiters search the full term, others the acronym. Writing both once matches either search. |
| 4 | **Ground the Big Six in live postings, not memory** | Postings change. Reading 2 to 3 current ones each time keeps the Big Six aligned with what employers ask for now. |
| 5 | **A number in every bullet, result first or last (Google's X-Y-Z: did X, measured by Y, by doing Z)** | Numbers are what a reader remembers, and they make the claim checkable in an interview. |
| 6 | **Never split a role across pages; fill a page or cut to one** | A role broken over a page break reads as two jobs to some parsers and looks unfinished to a person. A half-empty second page signals padding. |
| 7 | **Text-based PDF with standard fonts, no images, icons, or text boxes** | ATS reads the text layer. Graphics and text boxes are often dropped or scrambled. |
| 8 | **Set PDF metadata and a clear file name** (`Firstname_Lastname_Role.pdf`) | Recruiters download dozens of files a day. A clear name and title keep the file findable and look professional. |
| 9 | **Current role in present tense for ongoing duties, past tense for finished results** | Tense consistency is one of the first things a careful reader notices. |
| 10 | **Skills you can defend in an interview only** | Every listed skill is fair game in a technical screen. A skill you can't discuss costs more than leaving it off. |
| 11 | **Keep a public copy without a phone number** | A resume in a public repo or portfolio is indexed by search engines and scraped by spam bots. Email and LinkedIn are enough for a public copy. |
| 12 | **Keep the source, not only the PDF** | The resume is built from `src/build_resume.py`, so every version is reproducible and changes show up in Git history. |
| 13 | **Link projects to public code when it exists** | A GitHub link next to a project lets a hiring manager verify it in seconds, which is stronger than any description. |

---

## Checklist before sending any version
- [ ] Big Six picked from 2 to 3 current postings for this exact role
- [ ] Summary follows the three-sentence formula and names the target role
- [ ] Every bullet starts with a Big Six label and a Power Language verb, and has a number
- [ ] One production tool per bullet; other tools only in Technical Skills
- [ ] Nothing listed that I can't explain in an interview
- [ ] All links open (email, LinkedIn, GitHub, company sites)
- [ ] One page, or a full second page; no role split across pages
- [ ] File named `Firstname_Lastname_Role.pdf`

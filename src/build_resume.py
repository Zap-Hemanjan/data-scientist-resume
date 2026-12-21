"""Build Hemanjan Reddy Pundla's Data Scientist resume (Eazl method + added strategies).

Usage:  python src/build_resume.py resume/Hemanjan_Pundla_Data_Scientist.pdf [--phone "(555) 555-5555"]

The public copy leaves the phone number out; pass --phone to add one for a private copy.

Layout follows the Eazl template, section by section (see STRATEGIES.md):
name + contact, Executive Summary, Functional Expertise (Big Six), Technical Skills,
Functional Expertise Demonstrated (experience, every bullet labeled with a Big Six skill),
Relevant Projects, Education & Certification.
"""
import sys
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors

OUT = sys.argv[1] if len(sys.argv) > 1 else 'Hemanjan_Pundla_Data_Scientist.pdf'
PHONE = sys.argv[sys.argv.index('--phone') + 1] if '--phone' in sys.argv else None

W = 7.8 * inch
name = ParagraphStyle('n', fontName='Helvetica-Bold', fontSize=16, alignment=1, leading=19)
headline = ParagraphStyle('h', fontName='Helvetica-Bold', fontSize=10, alignment=1, leading=13, textColor=colors.HexColor('#333333'))
contact = ParagraphStyle('c', fontName='Helvetica', fontSize=8.3, alignment=1, leading=11)
sec = ParagraphStyle('s', fontName='Helvetica-Bold', fontSize=10.5, leading=11, spaceBefore=2.5, spaceAfter=1)
body = ParagraphStyle('b', fontName='Helvetica', fontSize=8.5, leading=9.7)
bul = ParagraphStyle('bl', parent=body, leftIndent=11, bulletIndent=2)
org = ParagraphStyle('o', parent=body, fontName='Helvetica-Oblique', textColor=colors.HexColor('#444444'))
NOPAD = [('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0),
         ('TOPPADDING', (0, 0), (-1, -1), 0), ('BOTTOMPADDING', (0, 0), (-1, -1), 0)]


def S(t):
    return [Paragraph(t.upper(), sec),
            Table([['']], colWidths=[W], rowHeights=[1],
                  style=TableStyle([('LINEABOVE', (0, 0), (-1, -1), 0.6, colors.black)]))]


def row(l, r, font='Helvetica-Bold'):
    st = ParagraphStyle('x', parent=body, fontName=font)
    t = Table([[Paragraph(l, st), Paragraph(r, ParagraphStyle('r', parent=st, alignment=2))]],
              colWidths=[5.5 * inch, 2.3 * inch])
    t.setStyle(TableStyle(NOPAD))
    return t


# ---------- Step 2: Big Six (priority order, from 3 current Data Scientist postings) ----------
ML = 'Machine Learning &amp; NLP Modeling'
EXP = 'Experimentation &amp; Model Evaluation'
PIPE = 'Python, SQL &amp; Data Pipelines'
LLM = 'LLM &amp; Retrieval Systems'
PROD = 'Production ML &amp; Monitoring'
STAKE = 'Stakeholder Reporting &amp; Analytics'
BIG6 = [ML, EXP, PIPE, LLM, PROD, STAKE]

# ---------- Step 1: name + contact (hyperlinked) ----------
links = ['Falls Church, VA (open to relocation)']
if PHONE:
    links.append(PHONE)
links += ['<a href="mailto:hemanjanreddy@gmail.com" color="blue">hemanjanreddy@gmail.com</a>',
          '<a href="https://linkedin.com/in/hemanjanreddy-p" color="blue">linkedin.com/in/hemanjanreddy-p</a>',
          '<a href="https://github.com/Zap-Hemanjan" color="blue">github.com/Zap-Hemanjan</a>']
s = [Paragraph('Hemanjan Reddy Pundla', name),
     Paragraph('Data Scientist | Machine Learning, NLP, Experimentation &amp; LLM Systems', headline),
     Paragraph(' | '.join(links), contact)]

# ---------- Step 8: Smart summary (Eazl 3-sentence formula) ----------
s += S('Executive Summary')
s.append(Paragraph(
    'A data scientist with 5 years of experience building machine learning, natural language processing (NLP), '
    'and analytics systems across banking, home services, and industrial services, with an M.S. in Artificial Intelligence. '
    'A hands-on professional who specializes in predictive modeling, experimentation and model evaluation, and Python, SQL, '
    'and Spark data pipelines. A machine learning specialist with a proven track record in taking models and '
    'retrieval-augmented generation (RAG) systems from prototype to production and turning results into decisions '
    'for business stakeholders.', body))

# ---------- Step 2 on the page: Functional Expertise, two columns of three ----------
s += S('Functional Expertise')
cells = [[Paragraph('• ' + BIG6[i], body), Paragraph('• ' + BIG6[i + 3], body)] for i in range(3)]
t = Table(cells, colWidths=[W / 2, W / 2])
t.setStyle(TableStyle(NOPAD + [('TOPPADDING', (0, 0), (-1, -1), 0.5)]))
s.append(t)

# ---------- Hybrid addition (agreed Dec 16): compact Technical Skills block ----------
s += S('Technical Skills')
for k, v in [
    ('Machine Learning', 'scikit-learn, XGBoost, LightGBM, CatBoost, PyTorch, TensorFlow, Keras, JAX, Hugging Face Transformers; '
     'classification, regression, clustering, anomaly detection, feature engineering, SHAP, CNNs, RNNs/LSTMs, '
     'sequential modeling, NLP (spaCy, NLTK), recommendation systems'),
    ('Statistics &amp; Experimentation', 'Hypothesis testing, A/B testing (lift, confidence intervals, power analysis), causal inference, '
     'Bayesian methods, time-series forecasting (ARIMA, Prophet), survival analysis'),
    ('Languages &amp; Data', 'Python (pandas, NumPy, SciPy), SQL, R; Apache Spark (PySpark), Databricks, Hive, AWS Glue, Airflow, dbt, Kafka, '
     'Snowflake, Redshift, BigQuery, PostgreSQL, MongoDB'),
    ('GenAI &amp; LLMs', 'RAG, Amazon Bedrock, OpenAI, LangChain, LangGraph, LlamaIndex, Pinecone, embeddings, fine-tuning, LLM-as-judge'),
    ('Production ML &amp; Cloud', 'MLflow, SageMaker, Vertex AI, model monitoring, data drift detection, distributed GPU training; '
     'AWS (S3, Lambda, EKS), GCP, Docker, Kubernetes, OpenShift (Red Hat EX280 certified)'),
    ('Visualization &amp; Reporting', 'Tableau, Power BI, Looker, Matplotlib, Plotly, Streamlit, Grafana; data storytelling, mentoring'),
]:
    s.append(Paragraph(f'<b>{k}:</b> {v}', body))

# ---------- Steps 3-6: Functional Expertise Demonstrated ----------
s += S('Professional Experience (Functional Expertise Demonstrated)')


def job(company, site, dates, orgline, title, loc, roleline, items):
    block = [Spacer(1, 1.5),
             row(f'<a href="{site}" color="black">{company.upper()}</a>', dates),   # step 3: org hyperlinked
             Paragraph(orgline, org),                                                # step 4: one-line org description
             row(title, loc, 'Helvetica-BoldOblique'),
             Paragraph(roleline, body)]                                              # step 5: one general role line
    for lab, txt in items:                                                           # step 6: labeled Big Six bullets
        assert lab in BIG6, lab
        block.append(Paragraph(f'<b>{lab}:</b> {txt}', bul, bulletText='•'))
    s.append(KeepTogether(block))                                                    # never split a role across pages


job('Capital One', 'https://www.capitalone.com', 'Apr 2026 – Present',
    'Fortune 500 U.S. bank (NYSE: COF) offering credit cards, consumer banking, and auto lending.',
    'Senior Software Engineer, GenAI Platform', 'McLean, VA (Hybrid)',
    'Build ML, retrieval, and LLM services for Prometheus Financial Core (PFC), a platform used by 4 business areas; mentor 4 interns.', [
        (ML, 'Designed a multi-agent extraction system on Amazon Bedrock that pulls fields from loan documents at 94% '
             'field-level accuracy, cutting analyst handling time from ~45 to under 8 minutes per file'),
        (EXP, 'Created an evaluation framework (golden datasets, LLM-as-judge scoring, A/B tests of prompts and models) that '
              'gates every model and prompt change in CI and catches quality regressions before release'),
        (LLM, 'Built a RAG pipeline on OpenSearch over 25K+ policy and product documents with hybrid BM25 + vector search and '
              'reranking, raising grounded-answer accuracy from 72% to 89%'),
        (PROD, 'Run PFC on EKS at ~50K requests/day, monitoring latency, token usage, and answer quality, and led root-cause '
               'analysis on 5 incidents, sustaining 99.9% availability'),
    ])

job('Neighborly', 'https://www.neighborlybrands.com', 'Nov 2024 – Mar 2026',
    'Home-services franchisor operating 30+ brands such as Molly Maid, Mr. Rooter, and Mr. Electric.',
    'Software Development Engineer', 'Irving, TX',
    'Built scoring, data, and reporting services for the call-center lead-management platform across 12 brands.', [
        (ML, 'Designed a lead-priority scoring service combining SLA age, recency, and engagement signals to rank at-risk leads, '
             'reducing median lead close time by 18%'),
        (PIPE, 'Built CRM sync jobs with idempotent retries, deduplication, and data-quality checks, cutting duplicate outreach by ~30%'),
        (STAKE, 'Defined lead SLA rules with operations and product, and built supervisor dashboards that surface backlogs '
                'within 5 minutes across ~40K leads/month'),
    ])

job('University of North Texas', 'https://www.unt.edu', 'Oct 2023 – Jul 2024',
    'Public research university in the Dallas–Fort Worth area.',
    'AI/ML Research Assistant', 'Denton, TX',
    'Built and evaluated machine learning pipelines for faculty research.', [
        (ML, 'Fine-tuned a BERT text classifier on a 50K-document dataset, using weighted loss, stratified sampling, and error '
             'analysis to raise macro-F1 from 0.78 to 0.86 over a TF-IDF + logistic regression baseline'),
        (PIPE, 'Preprocessed the 50K-document corpus with Apache Spark, cutting end-to-end preprocessing from hours to minutes'),
    ])

job('BrandSafway', 'https://www.brandsafway.com', 'Apr 2020 – Mar 2023',
    'Global provider of scaffolding and industrial access services.',
    'Software Development Engineer', 'India',
    'Built reporting data and internal systems for equipment rental and workforce scheduling used across 150+ branches.', [
        (PIPE, 'Built nightly AWS Glue ETL jobs loading equipment and asset data from operational Postgres into a star-schema '
               'reporting layer for month-end reconciliation reports'),
        (PIPE, 'Rewrote slow SQL queries and indexes on the reporting layer used for analytics and forecasting, cutting report '
                'latency from ~12s to under 2s'),
    ])

# ---------- Step 7: Relevant projects + education ----------
s += S('Relevant Projects')
for n, d in [
    ('Spend Sentinel – Finance Controls Analytics', 'Built a Spark pipeline that checks ~1M synthetic purchase-order and invoice '
     'records against finance rules, flagging ~3% as exceptions for analyst review'),
    ('AuraWorx – Enterprise AI Platform', 'Built a multi-tenant enterprise assistant on LibreChat with an OCR pipeline '
     'processing 500+ pages/hour'),
]:
    s.append(Paragraph(f'<b>{n}:</b> {d}', bul, bulletText='•'))

s += S('Education')
s.append(row('M.S. in Artificial Intelligence. University of North Texas (Denton, TX)', 'Aug 2023 – May 2025', 'Helvetica'))
s.append(row('B.Tech. in Electronics and Communications Engineering. JNTU Anantapur', '2017 – 2021', 'Helvetica'))

SimpleDocTemplate(OUT, pagesize=letter, leftMargin=0.35 * inch, rightMargin=0.35 * inch, topMargin=0.25 * inch,
                  bottomMargin=0.2 * inch, title='Hemanjan Reddy Pundla - Data Scientist Resume',
                  author='Hemanjan Reddy Pundla', subject='Data Scientist resume').build(s)
print('wrote', OUT)

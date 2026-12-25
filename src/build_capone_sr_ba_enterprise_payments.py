# Eazl hybrid layout (agreed Dec 16): contact top, Executive Summary, Functional Expertise (Big Six, 2 columns),
# Technical Skills, Functional Expertise Demonstrated (labeled bullets), Relevant Projects, Education. One page.
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
import sys
out=sys.argv[1]
PHONE=sys.argv[sys.argv.index('--phone')+1] if '--phone' in sys.argv else ''
W=7.7*inch
name=ParagraphStyle('n',fontName='Helvetica-Bold',fontSize=16,alignment=1,leading=19)
contact=ParagraphStyle('c',fontName='Helvetica',fontSize=9,alignment=1,leading=12)
sec=ParagraphStyle('s',fontName='Helvetica-Bold',fontSize=10.5,leading=12,spaceBefore=2,spaceAfter=1)
body=ParagraphStyle('b',fontName='Helvetica',fontSize=9,leading=10.0)
bul=ParagraphStyle('bl',parent=body,leftIndent=11,bulletIndent=2)
org=ParagraphStyle('o',parent=body,fontName='Helvetica-Oblique',textColor=colors.HexColor('#444444'))
NOPAD=[('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]
def S(t):
    return [Paragraph(t.upper(),sec),Table([['']],colWidths=[W],rowHeights=[1],style=TableStyle([('LINEABOVE',(0,0),(-1,-1),0.6,colors.black)]))]
def row(l,r,font='Helvetica-Bold'):
    st=ParagraphStyle('x',parent=body,fontName=font)
    t=Table([[Paragraph(l,st),Paragraph(r,ParagraphStyle('r',parent=st,alignment=2))]],colWidths=[5.4*inch,2.3*inch])
    t.setStyle(TableStyle(NOPAD)); return t
s=[Paragraph('Hemanjan Reddy Pundla',name),
 Paragraph('Falls Church, VA (open to relocation) | '+(PHONE+' | ' if PHONE else '')+'<a href="mailto:hemanjanreddy@gmail.com" color="blue">hemanjanreddy@gmail.com</a> | <a href="https://linkedin.com/in/hemanjanreddy-p" color="blue">linkedin.com/in/hemanjanreddy-p</a> | <a href="https://github.com/Zap-Hemanjan" color="blue">github.com/Zap-Hemanjan</a>',contact)]
SITES={'Capital One':'https://www.capitalone.com','Neighborly':'https://www.neighborlybrands.com','University of North Texas':'https://www.unt.edu','BrandSafway':'https://www.brandsafway.com'}
def summary(t):
    s.extend(S('Executive Summary')); s.append(Paragraph(t,body))
def expertise(six):
    assert len(six)==6
    s.extend(S('Functional Expertise'))
    cells=[[Paragraph('• '+six[i],body),Paragraph('• '+six[i+3],body)] for i in range(3)]
    t=Table(cells,colWidths=[W/2,W/2]); t.setStyle(TableStyle(NOPAD+[('TOPPADDING',(0,0),(-1,-1),0.5)])); s.append(t)
    global BIG6; BIG6=six
def skills(pairs):
    s.extend(S('Technical Skills'))
    for k,v in pairs: s.append(Paragraph(f'<b>{k}:</b> {v}',body))
def job(c,dates,orgline,title,loc,roleline,items):
    s.append(Spacer(1,3))
    s.append(row(f'<a href="{SITES[c]}" color="black">{c.upper()}</a>',dates))
    s.append(Paragraph(orgline,org))
    s.append(row(title,loc,'Helvetica-BoldOblique'))
    s.append(Paragraph(roleline,body))
    for lab,txt in items:
        assert lab in BIG6, lab
        s.append(Paragraph(f'<b>{lab}:</b> {txt}',bul,bulletText='•'))
def projects(items):
    s.extend(S('Relevant Projects'))
    for n,t in items: s.append(Paragraph(f'<b>{n}:</b> {t}',bul,bulletText='•'))
def education():
    s.extend(S('Education'))
    s.append(row('M.S. in Artificial Intelligence. University of North Texas (Denton, TX)','Aug 2023 – May 2025','Helvetica'))
    s.append(row('B.Tech. in Electronics and Communications Engineering. JNTU Anantapur','2017 – 2021','Helvetica'))
CO='Fortune 500 U.S. bank (NYSE: COF) offering credit cards, consumer banking, and auto lending.'
NB='Home-services franchisor operating 30+ brands such as Molly Maid, Mr. Rooter, and Mr. Electric.'
UNT='Public research university in the Dallas–Fort Worth area.'
BSW='Global provider of scaffolding and industrial access services.'
# TAILORED: Capital One, Senior Business Analyst, Retail Bank Enterprise Payments (R1007729), McLean VA. Posted Dec 15, 2026; ends Dec 25, 2026.
summary('A data and business analytics professional with 5 years of experience across banking, home services, and industrial services, and an M.S. in Artificial Intelligence. A data-first analyst who specializes in SQL analysis, statistical modeling and hypothesis testing, monitoring and anomaly detection for operational processes, and market research and consulting. A proven track record in building analytical tools, dashboards, and ML/GenAI automated decisioning that operations, product, and business partners act on.')
expertise(['SQL &amp; Advanced Analytics','Statistical Modeling &amp; Testing','Monitoring &amp; Anomaly Detection','Analytical Tools &amp; Dashboards','ML/GenAI Automated Decisioning','Insights &amp; Stakeholder Partnership'])
skills([('Analysis &amp; Data','SQL (window functions, CTEs), Google Sheets, Excel (pivot tables, XLOOKUP), Python (pandas, NumPy), Spark, Snowflake, PostgreSQL, AWS Glue ETL; data quality, deduplication, reconciliation'),
 ('Statistics &amp; Modeling','Hypothesis testing, A/B testing (lift, confidence intervals), regression, forecasting, cohort and funnel analysis, KPI design, anomaly detection, fraud detection, risk assessment, data drift detection, scikit-learn, XGBoost'),
 ('Dashboards &amp; Reporting','Tableau, Power BI, Looker, Grafana; executive reporting, data storytelling'),
 ('ML/GenAI Decisioning','Customer decisioning, Amazon Bedrock, multi-agent workflows (LangGraph), RAG, chatbots, LLM-as-a-judge evaluation'),
 ('Consulting &amp; Delivery','Market research, consulting, Google Slides storytelling, requirements gathering, stakeholder presentations, Agile/Scrum sprints, Jira, mentoring')])
s.extend(S('Functional Expertise Demonstrated'))
job('Capital One','Apr 2026 – Present',CO,'Senior Software Engineer, GenAI Platform','McLean, VA (Hybrid)',
 'Build decisioning, data, and GenAI services on Prometheus Financial Core (PFC), a shared platform used across 4 business areas.',[
 ('ML/GenAI Automated Decisioning','Analyze customer credit reports to drive credit-line-increase and customer-validity decisions'),
 ('ML/GenAI Automated Decisioning','Designed a multi-agent system on Amazon Bedrock with classifier, extractor, and validator agents that automates loan-document review, cutting analyst time from ~45 to under 8 minutes per file at 94% field-level accuracy'),
 ('Statistical Modeling &amp; Testing','Created an evaluation framework (golden datasets, LLM-as-judge scoring, A/B tests of prompts and models) that gates every model change with evidence before release and catches quality regressions'),
 ('Monitoring &amp; Anomaly Detection','Monitor latency, cost, and answer quality for ~50K requests/day in Grafana dashboards, led root-cause analysis on 5 incidents, and added response caching that cut token spend ~30%'),
 ('Insights &amp; Stakeholder Partnership','Share results with 4 business areas and mentor a batch of 4 interns')])
job('Neighborly','Nov 2024 – Mar 2026',NB,'Software Development Engineer','Irving, TX',
 'Built analytics, scoring, and data services for the customer service (CSR) lead-management platform.',[
 ('Insights &amp; Stakeholder Partnership','Consulted with call-center operations and product to define lead SLA rules, presented recommendations in Google Slides, and instrumented supervisor dashboards that surface backlogs and friction within 5 minutes across ~40K leads/month in 12 brands'),
 ('Statistical Modeling &amp; Testing','Designed a lead-priority scoring model combining SLA age, recency, and engagement signals to flag at-risk leads, reducing median lead close time by 18%'),
 ('Monitoring &amp; Anomaly Detection','Built review screens that let supervisors filter, triage, and export exception queues, cutting manual review time per case by ~25%')])
job('University of North Texas','Oct 2023 – Jul 2024',UNT,'AI/ML Research Assistant','Denton, TX',
 'Built and evaluated machine learning pipelines for faculty research.',[
 ('Statistical Modeling &amp; Testing','Fine-tuned a BERT classifier on a 50K-document dataset, using error analysis to raise macro-F1 from 0.78 to 0.86 over a logistic regression baseline')])
job('BrandSafway','Apr 2020 – Mar 2023',BSW,'Data Scientist','India',
 'Built internal reporting data and analysis for equipment rental and workforce scheduling.',[
 ('SQL &amp; Advanced Analytics','Optimized SQL queries and indexes on the reporting layer for analytics and forecasting, cutting report latency from ~12s to under 2s'),
 ('Analytical Tools &amp; Dashboards','Built nightly AWS Glue ETL jobs loading equipment and asset data into a star-schema reporting layer, replacing hand-run SQL scripts for month-end reconciliation reports'),
 ('Insights &amp; Stakeholder Partnership','Conducted market research for the equipment rental and workforce scheduling business and presented recommendations in Google Slides')])
projects([('Spend Sentinel – Finance Controls Analytics','Built a Spark pipeline that checks ~1M synthetic purchase-order and invoice records against finance rules, flagging ~3% as exceptions and cutting analyst triage from minutes to seconds per batch')])
education()
SimpleDocTemplate(out,pagesize=letter,leftMargin=0.4*inch,rightMargin=0.4*inch,topMargin=0.25*inch,bottomMargin=0.2*inch).build(s)

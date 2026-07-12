"""
seed_examples.py
A small starter knowledge base of strong resume bullet examples, grouped by
domain. These are retrieved via semantic search (RAG) and given to the LLM
as style/structure exemplars when rewriting a candidate's bullets and when
figuring out which skills are commonly expected for a given job description.

In a production version, replace/extend this with real anonymized examples,
past successful applications, or a company-specific playbook.
"""

SEED_EXAMPLES = [
    # --- Software Engineering ---
    {
        "id": "se-1",
        "domain": "software_engineering",
        "text": "Redesigned the checkout microservice's caching layer, cutting p95 latency from 800ms to 120ms and reducing infra cost by 30% across 4M monthly requests.",
        "skills": ["system design", "caching", "performance optimization", "microservices"],
    },
    {
        "id": "se-2",
        "domain": "software_engineering",
        "text": "Built a CI/CD pipeline with GitHub Actions and Docker that cut deployment time from 45 minutes to 6 minutes for a team of 12 engineers.",
        "skills": ["CI/CD", "Docker", "GitHub Actions", "DevOps"],
    },
    {
        "id": "se-3",
        "domain": "software_engineering",
        "text": "Wrote unit and integration tests that raised backend test coverage from 41% to 88%, catching 15+ regressions before release over one semester.",
        "skills": ["testing", "unit tests", "integration tests", "quality assurance"],
    },
    {
        "id": "se-4",
        "domain": "software_engineering",
        "text": "Implemented a REST API in FastAPI serving real-time inventory data to 3 downstream teams, with OpenAPI docs and 99.9% uptime over 6 months.",
        "skills": ["FastAPI", "REST API", "backend development", "documentation"],
    },
    # --- Data Science / ML ---
    {
        "id": "ds-1",
        "domain": "data_science",
        "text": "Trained a gradient-boosted churn model (XGBoost) that improved prediction AUC from 0.71 to 0.86, enabling a retention campaign that saved an estimated $180K annually.",
        "skills": ["machine learning", "XGBoost", "feature engineering", "model evaluation"],
    },
    {
        "id": "ds-2",
        "domain": "data_science",
        "text": "Built an ETL pipeline in Python/Airflow processing 2TB of daily clickstream data, reducing manual reporting time by 10 hours per week.",
        "skills": ["ETL", "Airflow", "data engineering", "Python"],
    },
    {
        "id": "ds-3",
        "domain": "data_science",
        "text": "Fine-tuned a transformer-based text classifier achieving 94% accuracy on support-ticket routing, deployed via a Flask API used by 3 internal teams.",
        "skills": ["NLP", "transformers", "model deployment", "Flask"],
    },
    # --- Product / PM ---
    {
        "id": "pm-1",
        "domain": "product",
        "text": "Led discovery interviews with 25 users to define an MVP feature set, driving a 22% increase in week-1 retention after launch.",
        "skills": ["user research", "product discovery", "retention", "MVP scoping"],
    },
    {
        "id": "pm-2",
        "domain": "product",
        "text": "Prioritized a backlog of 60+ feature requests using RICE scoring, aligning 3 cross-functional teams on a single quarterly roadmap.",
        "skills": ["prioritization", "roadmapping", "cross-functional collaboration"],
    },
    # --- Data Analysis / Business ---
    {
        "id": "da-1",
        "domain": "business_analytics",
        "text": "Built an interactive Tableau dashboard tracking 12 KPIs for the sales org, cutting weekly reporting prep time from 6 hours to 45 minutes.",
        "skills": ["Tableau", "dashboarding", "KPI tracking", "data visualization"],
    },
    {
        "id": "da-2",
        "domain": "business_analytics",
        "text": "Ran a SQL-based cohort analysis on 500K users that identified a drop-off point in onboarding, leading to a redesign that lifted activation by 14%.",
        "skills": ["SQL", "cohort analysis", "onboarding optimization"],
    },
    # --- Research / Academic ---
    {
        "id": "res-1",
        "domain": "research",
        "text": "Co-authored a peer-reviewed paper on graph neural networks, presenting findings to 100+ attendees at a departmental research symposium.",
        "skills": ["research", "academic writing", "graph neural networks", "public speaking"],
    },
    {
        "id": "res-2",
        "domain": "research",
        "text": "Designed and ran a controlled A/B experiment (n=1,200) testing onboarding copy, using a two-proportion z-test to confirm a statistically significant 9% lift.",
        "skills": ["experimental design", "A/B testing", "statistics"],
    },
    # --- Leadership / Teamwork ---
    {
        "id": "lead-1",
        "domain": "leadership",
        "text": "Mentored 4 junior teammates on code review best practices, shortening average PR review turnaround from 3 days to 1 day.",
        "skills": ["mentorship", "code review", "team leadership"],
    },
    {
        "id": "lead-2",
        "domain": "leadership",
        "text": "Organized and ran weekly sprint planning for a 6-person hackathon team, shipping a working demo in 36 hours that won 'Best Use of AI'.",
        "skills": ["project management", "agile", "team coordination", "hackathon"],
    },
    # --- Marketing / Growth ---
    {
        "id": "mkt-1",
        "domain": "marketing",
        "text": "Ran a multivariate email campaign across 3 audience segments, increasing click-through rate by 18% and generating 400 qualified leads.",
        "skills": ["email marketing", "A/B testing", "lead generation"],
    },
    {
        "id": "mkt-2",
        "domain": "marketing",
        "text": "Grew a student org's Instagram following from 800 to 5,200 in one semester through a content calendar and 3 influencer partnerships.",
        "skills": ["social media", "content strategy", "growth"],
    },
]

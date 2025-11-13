"""
Jobs API Backend - Comprehensive Job Listings with Filters
Provides detailed job information with requirements, skills, and filtering
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import urllib.parse

# Comprehensive job database with detailed information
JOBS_DATABASE = {
    "categories": [
        {
            "id": 1,
            "name": "Software Engineering",
            "field": "STEM",
            "icon": "💻",
            "jobs": [
                {
                    "id": 101,
                    "title": "Frontend Developer",
                    "company": "TechCorp Solutions",
                    "location": "San Francisco, CA",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$90,000 - $130,000",
                    "experience_level": "Entry-Mid Level",
                    "experience_years": "1-3",
                    "degree_required": "Bachelor's",
                    "description": "We're seeking a talented Frontend Developer to build responsive and intuitive user interfaces using modern web technologies.",
                    "responsibilities": [
                        "Develop and maintain web applications using React and TypeScript",
                        "Collaborate with designers to implement pixel-perfect UI",
                        "Optimize application performance and ensure cross-browser compatibility",
                        "Write clean, maintainable code with proper documentation"
                    ],
                    "required_skills": ["JavaScript", "React", "HTML", "CSS", "Git"],
                    "preferred_skills": ["TypeScript", "Redux", "Webpack", "Jest"],
                    "education": "Bachelor's degree in Computer Science or related field",
                    "posted_date": "2024-01-15"
                },
                {
                    "id": 102,
                    "title": "Backend Developer",
                    "company": "DataFlow Inc",
                    "location": "Austin, TX",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$100,000 - $150,000",
                    "experience_level": "Mid-Senior Level",
                    "experience_years": "3-5",
                    "degree_required": "Bachelor's",
                    "description": "Join our team to build scalable backend systems that power millions of users worldwide.",
                    "responsibilities": [
                        "Design and implement RESTful APIs using Node.js",
                        "Optimize database queries and improve system performance",
                        "Implement security best practices and data protection",
                        "Mentor junior developers and conduct code reviews"
                    ],
                    "required_skills": ["Node.js", "Python", "SQL", "REST API", "AWS"],
                    "preferred_skills": ["Docker", "Kubernetes", "GraphQL", "Redis"],
                    "education": "Bachelor's degree in Computer Science, 3+ years experience",
                    "posted_date": "2024-01-14"
                },
                {
                    "id": 103,
                    "title": "Full Stack Engineer",
                    "company": "StartupHub",
                    "location": "New York, NY",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$110,000 - $160,000",
                    "experience_level": "Mid Level",
                    "experience_years": "2-4",
                    "degree_required": "Bachelor's",
                    "description": "Build end-to-end features for our rapidly growing SaaS platform.",
                    "responsibilities": [
                        "Develop full-stack features from database to UI",
                        "Work with React frontend and Node.js backend",
                        "Participate in architecture decisions",
                        "Deploy and monitor applications in production"
                    ],
                    "required_skills": ["JavaScript", "React", "Node.js", "MongoDB", "Git"],
                    "preferred_skills": ["TypeScript", "AWS", "Docker", "CI/CD"],
                    "education": "Bachelor's degree, 2+ years full-stack experience",
                    "posted_date": "2024-01-16"
                },
                {
                    "id": 104,
                    "title": "DevOps Engineer",
                    "company": "CloudScale Systems",
                    "location": "Seattle, WA",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$120,000 - $170,000",
                    "experience_level": "Senior Level",
                    "experience_years": "5-7",
                    "degree_required": "Bachelor's",
                    "description": "Lead our infrastructure automation and CI/CD initiatives.",
                    "responsibilities": [
                        "Design and implement CI/CD pipelines",
                        "Manage Kubernetes clusters and container orchestration",
                        "Automate infrastructure provisioning with Terraform",
                        "Monitor system health and optimize performance"
                    ],
                    "required_skills": ["Kubernetes", "Docker", "Terraform", "AWS", "CI/CD"],
                    "preferred_skills": ["Helm", "Prometheus", "ELK Stack", "Python"],
                    "education": "Bachelor's degree, 5+ years DevOps experience",
                    "posted_date": "2024-01-13"
                },
                {
                    "id": 105,
                    "title": "Mobile App Developer",
                    "company": "AppWorks Studio",
                    "location": "Los Angeles, CA",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$95,000 - $140,000",
                    "experience_level": "Mid Level",
                    "experience_years": "2-4",
                    "degree_required": "Bachelor's",
                    "description": "Create beautiful mobile experiences for iOS and Android platforms.",
                    "responsibilities": [
                        "Develop native mobile applications using React Native",
                        "Integrate with REST APIs and handle data persistence",
                        "Optimize app performance and user experience",
                        "Submit apps to App Store and Google Play"
                    ],
                    "required_skills": ["React Native", "JavaScript", "iOS", "Android", "Git"],
                    "preferred_skills": ["Swift", "Kotlin", "Firebase", "Redux"],
                    "education": "Bachelor's degree, 2+ years mobile development",
                    "posted_date": "2024-01-12"
                },
                {
                    "id": 106,
                    "title": "Software Architect",
                    "company": "Enterprise Solutions Co",
                    "location": "Boston, MA",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$150,000 - $200,000",
                    "experience_level": "Senior Level",
                    "experience_years": "8-10",
                    "degree_required": "Master's",
                    "description": "Lead technical architecture for enterprise-scale applications.",
                    "responsibilities": [
                        "Define technical architecture and design patterns",
                        "Make technology stack decisions",
                        "Lead architectural reviews and documentation",
                        "Mentor development teams on best practices"
                    ],
                    "required_skills": ["System Design", "Microservices", "Cloud Architecture", "Java", "Python"],
                    "preferred_skills": ["Domain-Driven Design", "Event Sourcing", "CQRS"],
                    "education": "Master's degree preferred, 8+ years experience",
                    "posted_date": "2024-01-11"
                },
                {
                    "id": 107,
                    "title": "Site Reliability Engineer",
                    "company": "HighScale Tech",
                    "location": "Remote",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$130,000 - $180,000",
                    "experience_level": "Senior Level",
                    "experience_years": "5-7",
                    "degree_required": "Bachelor's",
                    "description": "Ensure reliability and performance of mission-critical systems.",
                    "responsibilities": [
                        "Monitor and improve system reliability metrics",
                        "Implement automated incident response",
                        "Conduct post-mortem analyses",
                        "Optimize infrastructure costs"
                    ],
                    "required_skills": ["Linux", "Python", "Kubernetes", "Monitoring", "Automation"],
                    "preferred_skills": ["Go", "Terraform", "Prometheus", "Grafana"],
                    "education": "Bachelor's degree, 5+ years SRE experience",
                    "posted_date": "2024-01-10"
                },
                {
                    "id": 108,
                    "title": "Cloud Engineer",
                    "company": "CloudNative Systems",
                    "location": "Denver, CO",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$115,000 - $155,000",
                    "experience_level": "Mid Level",
                    "experience_years": "3-5",
                    "degree_required": "Bachelor's",
                    "description": "Build and maintain cloud infrastructure on AWS/Azure.",
                    "responsibilities": [
                        "Design cloud-native architectures",
                        "Implement infrastructure as code",
                        "Manage multi-cloud deployments",
                        "Optimize cloud costs and performance"
                    ],
                    "required_skills": ["AWS", "Azure", "Terraform", "Python", "Networking"],
                    "preferred_skills": ["CloudFormation", "Lambda", "Serverless"],
                    "education": "Bachelor's degree, 3+ years cloud experience",
                    "posted_date": "2024-01-09"
                },
                {
                    "id": 109,
                    "title": "Platform Engineer",
                    "company": "DevTools Inc",
                    "location": "San Francisco, CA",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$125,000 - $175,000",
                    "experience_level": "Senior Level",
                    "experience_years": "5-8",
                    "degree_required": "Bachelor's",
                    "description": "Build internal developer platforms and tooling.",
                    "responsibilities": [
                        "Develop internal developer platforms",
                        "Create self-service deployment tools",
                        "Improve developer productivity",
                        "Maintain platform documentation"
                    ],
                    "required_skills": ["Kubernetes", "Go", "Python", "API Design", "DevOps"],
                    "preferred_skills": ["Service Mesh", "ArgoCD", "Backstage"],
                    "education": "Bachelor's degree, 5+ years platform engineering",
                    "posted_date": "2024-01-08"
                },
                {
                    "id": 110,
                    "title": "Solutions Engineer",
                    "company": "TechBridge Solutions",
                    "location": "Chicago, IL",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$105,000 - $145,000",
                    "experience_level": "Mid Level",
                    "experience_years": "3-5",
                    "degree_required": "Bachelor's",
                    "description": "Bridge the gap between sales and engineering teams.",
                    "responsibilities": [
                        "Provide technical pre-sales support",
                        "Design custom solutions for clients",
                        "Conduct product demonstrations",
                        "Create technical documentation"
                    ],
                    "required_skills": ["Technical Communication", "API Integration", "Problem Solving", "JavaScript"],
                    "preferred_skills": ["Sales Engineering", "Cloud Platforms", "Docker"],
                    "education": "Bachelor's degree, 3+ years technical experience",
                    "posted_date": "2024-01-07"
                }
            ]
        },
        {
            "id": 2,
            "name": "Data Science & Analytics",
            "field": "STEM",
            "icon": "📊",
            "jobs": [
                {
                    "id": 201,
                    "title": "Data Scientist",
                    "company": "Analytics Pro",
                    "location": "New York, NY",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$110,000 - $160,000",
                    "experience_level": "Mid-Senior Level",
                    "experience_years": "3-5",
                    "degree_required": "Master's",
                    "description": "Apply machine learning and statistical methods to solve business problems.",
                    "responsibilities": [
                        "Build predictive models using Python and R",
                        "Analyze large datasets to extract insights",
                        "Present findings to stakeholders",
                        "Deploy models to production"
                    ],
                    "required_skills": ["Python", "Machine Learning", "SQL", "Statistics", "Pandas"],
                    "preferred_skills": ["TensorFlow", "AWS", "Spark", "Deep Learning"],
                    "education": "Master's degree in Data Science, Statistics, or related field",
                    "posted_date": "2024-01-15"
                },
                {
                    "id": 202,
                    "title": "Data Analyst",
                    "company": "Business Intelligence Corp",
                    "location": "Remote",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$70,000 - $100,000",
                    "experience_level": "Entry-Mid Level",
                    "experience_years": "1-3",
                    "degree_required": "Bachelor's",
                    "description": "Transform data into actionable business insights.",
                    "responsibilities": [
                        "Create dashboards and reports using Tableau",
                        "Perform ad-hoc data analysis",
                        "Write SQL queries to extract data",
                        "Collaborate with business teams"
                    ],
                    "required_skills": ["SQL", "Excel", "Tableau", "Python", "Statistics"],
                    "preferred_skills": ["Power BI", "R", "Data Visualization"],
                    "education": "Bachelor's degree in relevant field",
                    "posted_date": "2024-01-14"
                },
                {
                    "id": 203,
                    "title": "Machine Learning Engineer",
                    "company": "AI Innovations",
                    "location": "San Francisco, CA",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$130,000 - $180,000",
                    "experience_level": "Senior Level",
                    "experience_years": "4-6",
                    "degree_required": "Master's",
                    "description": "Design and deploy ML systems at scale.",
                    "responsibilities": [
                        "Develop ML pipelines and infrastructure",
                        "Train and optimize deep learning models",
                        "Deploy models using MLOps practices",
                        "Research state-of-the-art techniques"
                    ],
                    "required_skills": ["Python", "TensorFlow", "PyTorch", "MLOps", "Docker"],
                    "preferred_skills": ["Kubernetes", "Spark", "AWS SageMaker"],
                    "education": "Master's or PhD in Computer Science/ML",
                    "posted_date": "2024-01-13"
                },
                {
                    "id": 204,
                    "title": "Business Intelligence Analyst",
                    "company": "RetailMetrics Inc",
                    "location": "Atlanta, GA",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$75,000 - $110,000",
                    "experience_level": "Mid Level",
                    "experience_years": "2-4",
                    "degree_required": "Bachelor's",
                    "description": "Drive business decisions through data analysis and reporting.",
                    "responsibilities": [
                        "Design and maintain BI dashboards",
                        "Analyze business metrics and KPIs",
                        "Create automated reporting systems",
                        "Support executive decision-making"
                    ],
                    "required_skills": ["SQL", "Power BI", "Excel", "Data Modeling", "ETL"],
                    "preferred_skills": ["Python", "Azure", "DAX"],
                    "education": "Bachelor's degree, 2+ years BI experience",
                    "posted_date": "2024-01-12"
                },
                {
                    "id": 205,
                    "title": "Data Engineer",
                    "company": "DataPipeline Systems",
                    "location": "Seattle, WA",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$105,000 - $150,000",
                    "experience_level": "Mid Level",
                    "experience_years": "3-5",
                    "degree_required": "Bachelor's",
                    "description": "Build robust data pipelines and infrastructure.",
                    "responsibilities": [
                        "Design and maintain data warehouses",
                        "Build ETL pipelines using Airflow",
                        "Optimize database performance",
                        "Ensure data quality and governance"
                    ],
                    "required_skills": ["SQL", "Python", "Spark", "Airflow", "AWS"],
                    "preferred_skills": ["Snowflake", "dbt", "Kafka", "Terraform"],
                    "education": "Bachelor's degree, 3+ years data engineering",
                    "posted_date": "2024-01-11"
                },
                {
                    "id": 206,
                    "title": "Quantitative Analyst",
                    "company": "FinTech Analytics",
                    "location": "New York, NY",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$120,000 - $170,000",
                    "experience_level": "Senior Level",
                    "experience_years": "4-7",
                    "degree_required": "Master's",
                    "description": "Apply quantitative methods to financial modeling.",
                    "responsibilities": [
                        "Develop trading algorithms and strategies",
                        "Perform statistical analysis on financial data",
                        "Build risk models",
                        "Backtest and optimize strategies"
                    ],
                    "required_skills": ["Python", "Statistics", "Financial Modeling", "R", "Mathematics"],
                    "preferred_skills": ["C++", "Machine Learning", "Options Pricing"],
                    "education": "Master's in Quantitative Finance, Math, or Physics",
                    "posted_date": "2024-01-10"
                },
                {
                    "id": 207,
                    "title": "Analytics Manager",
                    "company": "Growth Metrics",
                    "location": "Austin, TX",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$130,000 - $170,000",
                    "experience_level": "Senior Level",
                    "experience_years": "6-8",
                    "degree_required": "Master's",
                    "description": "Lead analytics team and drive data strategy.",
                    "responsibilities": [
                        "Manage team of data analysts",
                        "Define analytics roadmap and KPIs",
                        "Present insights to executives",
                        "Mentor junior analysts"
                    ],
                    "required_skills": ["Leadership", "SQL", "Analytics", "Strategic Thinking", "Communication"],
                    "preferred_skills": ["Python", "Tableau", "A/B Testing"],
                    "education": "Master's degree, 6+ years analytics experience",
                    "posted_date": "2024-01-09"
                },
                {
                    "id": 208,
                    "title": "Research Scientist",
                    "company": "AI Research Lab",
                    "location": "Boston, MA",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$140,000 - $190,000",
                    "experience_level": "Senior Level",
                    "experience_years": "5-8",
                    "degree_required": "PhD",
                    "description": "Conduct cutting-edge research in machine learning.",
                    "responsibilities": [
                        "Publish research papers in top conferences",
                        "Develop novel ML algorithms",
                        "Collaborate with academic partners",
                        "Mentor PhD interns"
                    ],
                    "required_skills": ["Machine Learning", "Python", "Research", "Deep Learning", "Mathematics"],
                    "preferred_skills": ["NLP", "Computer Vision", "Reinforcement Learning"],
                    "education": "PhD in Computer Science, AI, or related field",
                    "posted_date": "2024-01-08"
                },
                {
                    "id": 209,
                    "title": "AI Research Engineer",
                    "company": "DeepMind Labs",
                    "location": "San Francisco, CA",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$145,000 - $200,000",
                    "experience_level": "Senior Level",
                    "experience_years": "5-7",
                    "degree_required": "PhD",
                    "description": "Push the boundaries of artificial intelligence.",
                    "responsibilities": [
                        "Implement research papers in production code",
                        "Experiment with novel architectures",
                        "Scale models to billions of parameters",
                        "Contribute to open-source projects"
                    ],
                    "required_skills": ["PyTorch", "Deep Learning", "Python", "GPU Programming", "Research"],
                    "preferred_skills": ["Transformers", "Distributed Training", "CUDA"],
                    "education": "PhD preferred, exceptional Master's considered",
                    "posted_date": "2024-01-07"
                },
                {
                    "id": 210,
                    "title": "Big Data Architect",
                    "company": "DataScale Enterprise",
                    "location": "Chicago, IL",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$150,000 - $200,000",
                    "experience_level": "Senior Level",
                    "experience_years": "8-10",
                    "degree_required": "Master's",
                    "description": "Design enterprise-scale data architectures.",
                    "responsibilities": [
                        "Design data lake and warehouse architectures",
                        "Lead technical teams",
                        "Define data governance policies",
                        "Evaluate emerging technologies"
                    ],
                    "required_skills": ["Hadoop", "Spark", "Cloud Architecture", "SQL", "Python"],
                    "preferred_skills": ["Kafka", "Snowflake", "Data Mesh"],
                    "education": "Master's degree, 8+ years experience",
                    "posted_date": "2024-01-06"
                }
            ]
        },
        {
            "id": 3,
            "name": "Marketing",
            "field": "Business",
            "icon": "📢",
            "jobs": [
                {
                    "id": 301,
                    "title": "Digital Marketing Manager",
                    "company": "BrandBoost Agency",
                    "location": "Los Angeles, CA",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$75,000 - $110,000",
                    "experience_level": "Mid Level",
                    "experience_years": "3-5",
                    "degree_required": "Bachelor's",
                    "description": "Drive digital marketing campaigns across multiple channels.",
                    "responsibilities": [
                        "Plan and execute digital marketing strategies",
                        "Manage SEO and SEM campaigns",
                        "Analyze campaign performance metrics",
                        "Manage marketing budget"
                    ],
                    "required_skills": ["SEO", "Google Ads", "Analytics", "Content Marketing", "Social Media"],
                    "preferred_skills": ["Marketing Automation", "A/B Testing", "Email Marketing"],
                    "education": "Bachelor's degree in Marketing or related field",
                    "posted_date": "2024-01-15"
                },
                {
                    "id": 302,
                    "title": "Content Marketing Specialist",
                    "company": "ContentCreators Inc",
                    "location": "Remote",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$60,000 - $85,000",
                    "experience_level": "Entry-Mid Level",
                    "experience_years": "1-3",
                    "degree_required": "Bachelor's",
                    "description": "Create engaging content that drives brand awareness.",
                    "responsibilities": [
                        "Write blog posts and articles",
                        "Develop content strategy",
                        "Manage editorial calendar",
                        "Optimize content for SEO"
                    ],
                    "required_skills": ["Writing", "SEO", "Content Strategy", "WordPress", "Analytics"],
                    "preferred_skills": ["Video Production", "Graphic Design", "Social Media"],
                    "education": "Bachelor's degree in Marketing, English, or Journalism",
                    "posted_date": "2024-01-14"
                },
                {
                    "id": 303,
                    "title": "Social Media Manager",
                    "company": "SocialGrow Marketing",
                    "location": "Miami, FL",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$55,000 - $80,000",
                    "experience_level": "Mid Level",
                    "experience_years": "2-4",
                    "degree_required": "Bachelor's",
                    "description": "Manage social media presence across all platforms.",
                    "responsibilities": [
                        "Create and schedule social media content",
                        "Engage with followers and community",
                        "Run paid social campaigns",
                        "Track and report on metrics"
                    ],
                    "required_skills": ["Social Media", "Content Creation", "Community Management", "Analytics", "Copywriting"],
                    "preferred_skills": ["Graphic Design", "Video Editing", "Influencer Marketing"],
                    "education": "Bachelor's degree, 2+ years social media experience",
                    "posted_date": "2024-01-13"
                },
                {
                    "id": 304,
                    "title": "Brand Manager",
                    "company": "BrandStrategy Co",
                    "location": "New York, NY",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$90,000 - $130,000",
                    "experience_level": "Senior Level",
                    "experience_years": "5-7",
                    "degree_required": "Bachelor's",
                    "description": "Own and develop brand strategy and positioning.",
                    "responsibilities": [
                        "Develop brand strategy and guidelines",
                        "Manage product launches",
                        "Conduct market research",
                        "Collaborate with creative teams"
                    ],
                    "required_skills": ["Brand Strategy", "Marketing", "Project Management", "Analytics", "Leadership"],
                    "preferred_skills": ["MBA", "Market Research", "Consumer Insights"],
                    "education": "Bachelor's degree, MBA preferred, 5+ years experience",
                    "posted_date": "2024-01-12"
                },
                {
                    "id": 305,
                    "title": "Growth Marketing Manager",
                    "company": "GrowthHackers Inc",
                    "location": "San Francisco, CA",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$95,000 - $140,000",
                    "experience_level": "Senior Level",
                    "experience_years": "4-6",
                    "degree_required": "Bachelor's",
                    "description": "Drive user acquisition and revenue growth.",
                    "responsibilities": [
                        "Design and execute growth experiments",
                        "Optimize conversion funnels",
                        "Manage paid acquisition channels",
                        "Build growth models and forecasts"
                    ],
                    "required_skills": ["Growth Marketing", "Analytics", "A/B Testing", "SQL", "Marketing Automation"],
                    "preferred_skills": ["Python", "Statistics", "Product Marketing"],
                    "education": "Bachelor's degree, 4+ years growth marketing",
                    "posted_date": "2024-01-11"
                },
                {
                    "id": 306,
                    "title": "Product Marketing Manager",
                    "company": "SaaS Solutions",
                    "location": "Austin, TX",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$100,000 - $145,000",
                    "experience_level": "Senior Level",
                    "experience_years": "5-7",
                    "degree_required": "Bachelor's",
                    "description": "Lead go-to-market strategy for products.",
                    "responsibilities": [
                        "Develop product positioning and messaging",
                        "Create sales enablement materials",
                        "Conduct competitive analysis",
                        "Launch new products"
                    ],
                    "required_skills": ["Product Marketing", "Go-to-Market Strategy", "Communication", "Analytics", "Sales"],
                    "preferred_skills": ["SaaS Experience", "B2B Marketing", "Technical Writing"],
                    "education": "Bachelor's degree, 5+ years product marketing",
                    "posted_date": "2024-01-10"
                },
                {
                    "id": 307,
                    "title": "Email Marketing Specialist",
                    "company": "EmailPro Marketing",
                    "location": "Remote",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$55,000 - $80,000",
                    "experience_level": "Entry-Mid Level",
                    "experience_years": "1-3",
                    "degree_required": "Bachelor's",
                    "description": "Create and optimize email marketing campaigns.",
                    "responsibilities": [
                        "Design email campaigns and automations",
                        "A/B test subject lines and content",
                        "Segment audiences for targeting",
                        "Analyze email performance metrics"
                    ],
                    "required_skills": ["Email Marketing", "Mailchimp", "Copywriting", "HTML", "Analytics"],
                    "preferred_skills": ["Marketing Automation", "CRM", "Design"],
                    "education": "Bachelor's degree, 1+ years email marketing",
                    "posted_date": "2024-01-09"
                },
                {
                    "id": 308,
                    "title": "SEO Specialist",
                    "company": "SearchRank Solutions",
                    "location": "Remote",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$65,000 - $95,000",
                    "experience_level": "Mid Level",
                    "experience_years": "2-4",
                    "degree_required": "Bachelor's",
                    "description": "Optimize websites for search engine visibility.",
                    "responsibilities": [
                        "Conduct keyword research and analysis",
                        "Optimize on-page and technical SEO",
                        "Build link building strategies",
                        "Monitor rankings and traffic"
                    ],
                    "required_skills": ["SEO", "Google Analytics", "Keyword Research", "Technical SEO", "Content"],
                    "preferred_skills": ["Python", "SEMrush", "Ahrefs", "HTML"],
                    "education": "Bachelor's degree, 2+ years SEO experience",
                    "posted_date": "2024-01-08"
                },
                {
                    "id": 309,
                    "title": "Marketing Automation Manager",
                    "company": "AutoMarketing Systems",
                    "location": "Chicago, IL",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$85,000 - $120,000",
                    "experience_level": "Senior Level",
                    "experience_years": "4-6",
                    "degree_required": "Bachelor's",
                    "description": "Implement and optimize marketing automation systems.",
                    "responsibilities": [
                        "Manage HubSpot/Marketo platforms",
                        "Build automated workflows",
                        "Integrate marketing tools",
                        "Train team on automation"
                    ],
                    "required_skills": ["Marketing Automation", "HubSpot", "Marketo", "Email Marketing", "Analytics"],
                    "preferred_skills": ["Salesforce", "API Integration", "SQL"],
                    "education": "Bachelor's degree, 4+ years automation experience",
                    "posted_date": "2024-01-07"
                },
                {
                    "id": 310,
                    "title": "Marketing Director",
                    "company": "Enterprise Marketing Group",
                    "location": "Boston, MA",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$130,000 - $180,000",
                    "experience_level": "Executive",
                    "experience_years": "8-10",
                    "degree_required": "Master's",
                    "description": "Lead marketing strategy and team.",
                    "responsibilities": [
                        "Develop company-wide marketing strategy",
                        "Manage marketing budget",
                        "Lead team of marketers",
                        "Report to executives on ROI"
                    ],
                    "required_skills": ["Leadership", "Strategy", "Budget Management", "Analytics", "B2B Marketing"],
                    "preferred_skills": ["MBA", "SaaS Experience", "Demand Generation"],
                    "education": "Master's degree preferred, 8+ years experience",
                    "posted_date": "2024-01-06"
                }
            ]
        },
        {
            "id": 4,
            "name": "Finance",
            "field": "Finance",
            "icon": "💰",
            "jobs": [
                {
                    "id": 401,
                    "title": "Financial Analyst",
                    "company": "Capital Advisors",
                    "location": "New York, NY",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$70,000 - $95,000",
                    "experience_level": "Entry-Mid Level",
                    "experience_years": "1-3",
                    "degree_required": "Bachelor's",
                    "description": "Analyze financial data and create reports for management.",
                    "responsibilities": [
                        "Prepare financial models and forecasts",
                        "Analyze company financial statements",
                        "Create presentations for executives",
                        "Monitor industry trends"
                    ],
                    "required_skills": ["Excel", "Financial Modeling", "PowerPoint", "SQL", "Accounting"],
                    "preferred_skills": ["Python", "Tableau", "CFA Level 1"],
                    "education": "Bachelor's in Finance, Accounting, or Economics",
                    "posted_date": "2024-01-15"
                },
                {
                    "id": 402,
                    "title": "Investment Banker",
                    "company": "Goldman Partners",
                    "location": "New York, NY",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$100,000 - $150,000",
                    "experience_level": "Mid Level",
                    "experience_years": "2-4",
                    "degree_required": "Bachelor's",
                    "description": "Advise clients on mergers, acquisitions, and capital raising.",
                    "responsibilities": [
                        "Build financial models for M&A transactions",
                        "Prepare pitch books and presentations",
                        "Conduct due diligence",
                        "Support deal execution"
                    ],
                    "required_skills": ["Financial Modeling", "Excel", "PowerPoint", "Valuation", "M&A"],
                    "preferred_skills": ["MBA", "Series 79", "CFA"],
                    "education": "Bachelor's from top university, MBA preferred",
                    "posted_date": "2024-01-14"
                },
                {
                    "id": 403,
                    "title": "Accountant",
                    "company": "CPA Group",
                    "location": "Chicago, IL",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$55,000 - $75,000",
                    "experience_level": "Entry Level",
                    "experience_years": "0-2",
                    "degree_required": "Bachelor's",
                    "description": "Maintain financial records and prepare tax documents.",
                    "responsibilities": [
                        "Prepare and review financial statements",
                        "Process accounts payable and receivable",
                        "Assist with tax preparation",
                        "Ensure compliance with regulations"
                    ],
                    "required_skills": ["Accounting", "QuickBooks", "Excel", "GAAP", "Tax"],
                    "preferred_skills": ["CPA", "SAP", "Oracle"],
                    "education": "Bachelor's in Accounting",
                    "posted_date": "2024-01-13"
                },
                {
                    "id": 404,
                    "title": "Portfolio Manager",
                    "company": "Wealth Managers Inc",
                    "location": "San Francisco, CA",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$120,000 - $180,000",
                    "experience_level": "Senior Level",
                    "experience_years": "7-10",
                    "degree_required": "Master's",
                    "description": "Manage investment portfolios for high-net-worth clients.",
                    "responsibilities": [
                        "Develop investment strategies",
                        "Monitor portfolio performance",
                        "Communicate with clients",
                        "Conduct market research"
                    ],
                    "required_skills": ["Portfolio Management", "Investment Strategy", "Financial Analysis", "CFA", "Bloomberg"],
                    "preferred_skills": ["Alternative Investments", "Risk Management", "MBA"],
                    "education": "Master's in Finance, CFA required",
                    "posted_date": "2024-01-12"
                },
                {
                    "id": 405,
                    "title": "Tax Consultant",
                    "company": "Tax Solutions LLC",
                    "location": "Dallas, TX",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$65,000 - $90,000",
                    "experience_level": "Mid Level",
                    "experience_years": "3-5",
                    "degree_required": "Bachelor's",
                    "description": "Provide tax planning and compliance services to clients.",
                    "responsibilities": [
                        "Prepare corporate and individual tax returns",
                        "Advise on tax strategies",
                        "Research tax regulations",
                        "Represent clients in audits"
                    ],
                    "required_skills": ["Tax Law", "Tax Preparation", "IRS Regulations", "Excel", "Research"],
                    "preferred_skills": ["CPA", "EA", "Tax Software"],
                    "education": "Bachelor's in Accounting, CPA preferred",
                    "posted_date": "2024-01-11"
                },
                {
                    "id": 406,
                    "title": "Financial Controller",
                    "company": "Manufacturing Corp",
                    "location": "Detroit, MI",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$110,000 - $150,000",
                    "experience_level": "Senior Level",
                    "experience_years": "8-12",
                    "degree_required": "Bachelor's",
                    "description": "Oversee all accounting operations and financial reporting.",
                    "responsibilities": [
                        "Manage accounting team",
                        "Prepare financial statements",
                        "Ensure internal controls",
                        "Coordinate audits"
                    ],
                    "required_skills": ["Accounting", "Financial Reporting", "GAAP", "Leadership", "ERP Systems"],
                    "preferred_skills": ["CPA", "MBA", "Public Accounting"],
                    "education": "Bachelor's in Accounting, CPA required",
                    "posted_date": "2024-01-10"
                },
                {
                    "id": 407,
                    "title": "Risk Analyst",
                    "company": "Global Bank",
                    "location": "New York, NY",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$75,000 - $105,000",
                    "experience_level": "Mid Level",
                    "experience_years": "2-4",
                    "degree_required": "Bachelor's",
                    "description": "Assess and manage financial risks for the organization.",
                    "responsibilities": [
                        "Identify potential risks",
                        "Develop risk mitigation strategies",
                        "Create risk models",
                        "Monitor risk metrics"
                    ],
                    "required_skills": ["Risk Management", "Financial Analysis", "Statistics", "Excel", "Modeling"],
                    "preferred_skills": ["FRM", "Python", "R", "VBA"],
                    "education": "Bachelor's in Finance, Math, or Statistics",
                    "posted_date": "2024-01-09"
                },
                {
                    "id": 408,
                    "title": "Credit Analyst",
                    "company": "Lending Solutions",
                    "location": "Charlotte, NC",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$60,000 - $85,000",
                    "experience_level": "Entry-Mid Level",
                    "experience_years": "1-3",
                    "degree_required": "Bachelor's",
                    "description": "Evaluate creditworthiness of loan applicants.",
                    "responsibilities": [
                        "Analyze financial statements",
                        "Assess credit risk",
                        "Prepare credit reports",
                        "Make lending recommendations"
                    ],
                    "required_skills": ["Credit Analysis", "Financial Statements", "Risk Assessment", "Excel", "Communication"],
                    "preferred_skills": ["Commercial Lending", "Banking", "Moody's"],
                    "education": "Bachelor's in Finance or Accounting",
                    "posted_date": "2024-01-08"
                },
                {
                    "id": 409,
                    "title": "Compliance Officer",
                    "company": "Financial Services Group",
                    "location": "Boston, MA",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$80,000 - $115,000",
                    "experience_level": "Mid-Senior Level",
                    "experience_years": "4-7",
                    "degree_required": "Bachelor's",
                    "description": "Ensure company compliance with financial regulations.",
                    "responsibilities": [
                        "Monitor regulatory changes",
                        "Develop compliance policies",
                        "Conduct compliance audits",
                        "Train staff on regulations"
                    ],
                    "required_skills": ["Compliance", "Financial Regulations", "Risk Management", "Auditing", "Communication"],
                    "preferred_skills": ["CAMS", "Securities", "Banking Law"],
                    "education": "Bachelor's in Finance, Law, or related field",
                    "posted_date": "2024-01-07"
                },
                {
                    "id": 410,
                    "title": "CFO",
                    "company": "Tech Startup",
                    "location": "San Francisco, CA",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$180,000 - $250,000",
                    "experience_level": "Executive",
                    "experience_years": "12-15",
                    "degree_required": "Master's",
                    "description": "Lead all financial operations and strategy for the company.",
                    "responsibilities": [
                        "Develop financial strategy",
                        "Oversee all financial operations",
                        "Manage investor relations",
                        "Lead fundraising efforts"
                    ],
                    "required_skills": ["Financial Strategy", "Leadership", "FP&A", "Fundraising", "M&A"],
                    "preferred_skills": ["CPA", "MBA", "Tech Industry", "IPO Experience"],
                    "education": "MBA or Master's in Finance, CPA preferred",
                    "posted_date": "2024-01-06"
                }
            ]
        },
        {
            "id": 5,
            "name": "Healthcare",
            "field": "Healthcare",
            "icon": "⚕️",
            "jobs": [
                {
                    "id": 501,
                    "title": "Registered Nurse",
                    "company": "City Hospital",
                    "location": "Seattle, WA",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$65,000 - $90,000",
                    "experience_level": "Entry-Mid Level",
                    "experience_years": "0-3",
                    "degree_required": "Bachelor's",
                    "description": "Provide direct patient care in hospital setting.",
                    "responsibilities": [
                        "Administer medications and treatments",
                        "Monitor patient vital signs",
                        "Collaborate with healthcare team",
                        "Document patient care"
                    ],
                    "required_skills": ["Patient Care", "Medical Procedures", "EMR", "Communication", "Critical Thinking"],
                    "preferred_skills": ["ACLS", "BLS", "Specialty Certification"],
                    "education": "BSN required, RN license",
                    "posted_date": "2024-01-15"
                },
                {
                    "id": 502,
                    "title": "Physician Assistant",
                    "company": "Medical Center",
                    "location": "Phoenix, AZ",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$95,000 - $125,000",
                    "experience_level": "Mid Level",
                    "experience_years": "2-5",
                    "degree_required": "Master's",
                    "description": "Provide diagnostic and therapeutic patient care services.",
                    "responsibilities": [
                        "Examine and diagnose patients",
                        "Order and interpret diagnostic tests",
                        "Prescribe medications",
                        "Assist in surgeries"
                    ],
                    "required_skills": ["Clinical Medicine", "Diagnosis", "Patient Care", "Medical Procedures", "EMR"],
                    "preferred_skills": ["Surgical Experience", "Specialty Training"],
                    "education": "Master's in Physician Assistant Studies, PA-C license",
                    "posted_date": "2024-01-14"
                },
                {
                    "id": 503,
                    "title": "Medical Lab Technician",
                    "company": "Diagnostic Labs",
                    "location": "Houston, TX",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$45,000 - $60,000",
                    "experience_level": "Entry Level",
                    "experience_years": "0-2",
                    "degree_required": "Associate's",
                    "description": "Perform laboratory tests and analyze results.",
                    "responsibilities": [
                        "Conduct laboratory tests",
                        "Operate lab equipment",
                        "Prepare specimens",
                        "Maintain quality control"
                    ],
                    "required_skills": ["Lab Procedures", "Medical Equipment", "Attention to Detail", "Safety Protocols", "Computer Skills"],
                    "preferred_skills": ["Microbiology", "Hematology", "Chemistry"],
                    "education": "Associate's degree, MLT certification",
                    "posted_date": "2024-01-13"
                },
                {
                    "id": 504,
                    "title": "Physical Therapist",
                    "company": "Rehab Center",
                    "location": "Denver, CO",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$75,000 - $95,000",
                    "experience_level": "Mid Level",
                    "experience_years": "2-5",
                    "degree_required": "Doctorate",
                    "description": "Help patients recover mobility and manage pain.",
                    "responsibilities": [
                        "Evaluate patient conditions",
                        "Develop treatment plans",
                        "Provide therapeutic exercises",
                        "Track patient progress"
                    ],
                    "required_skills": ["Physical Therapy", "Patient Assessment", "Treatment Planning", "Manual Therapy", "Communication"],
                    "preferred_skills": ["Sports Therapy", "Orthopedics", "Neurology"],
                    "education": "Doctor of Physical Therapy (DPT), state license",
                    "posted_date": "2024-01-12"
                },
                {
                    "id": 505,
                    "title": "Healthcare Administrator",
                    "company": "Regional Health System",
                    "location": "Atlanta, GA",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$70,000 - $100,000",
                    "experience_level": "Mid-Senior Level",
                    "experience_years": "4-7",
                    "degree_required": "Master's",
                    "description": "Oversee operations of healthcare facility or department.",
                    "responsibilities": [
                        "Manage facility operations",
                        "Develop policies and procedures",
                        "Oversee budgets",
                        "Ensure regulatory compliance"
                    ],
                    "required_skills": ["Healthcare Management", "Leadership", "Budget Management", "Compliance", "Operations"],
                    "preferred_skills": ["MHA", "Six Sigma", "Project Management"],
                    "education": "Master's in Healthcare Administration or MBA",
                    "posted_date": "2024-01-11"
                },
                {
                    "id": 506,
                    "title": "Pharmacist",
                    "company": "Community Pharmacy",
                    "location": "Portland, OR",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$110,000 - $140,000",
                    "experience_level": "Mid Level",
                    "experience_years": "2-5",
                    "degree_required": "Doctorate",
                    "description": "Dispense medications and provide pharmaceutical care.",
                    "responsibilities": [
                        "Review and fill prescriptions",
                        "Counsel patients on medications",
                        "Monitor drug interactions",
                        "Manage pharmacy inventory"
                    ],
                    "required_skills": ["Pharmacy", "Pharmacology", "Patient Counseling", "Drug Interactions", "Regulations"],
                    "preferred_skills": ["Clinical Pharmacy", "Immunization", "MTM"],
                    "education": "Doctor of Pharmacy (PharmD), state license",
                    "posted_date": "2024-01-10"
                },
                {
                    "id": 507,
                    "title": "Medical Billing Specialist",
                    "company": "Healthcare Billing Services",
                    "location": "Remote",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$40,000 - $55,000",
                    "experience_level": "Entry-Mid Level",
                    "experience_years": "1-3",
                    "degree_required": "Associate's",
                    "description": "Process medical insurance claims and billing.",
                    "responsibilities": [
                        "Submit insurance claims",
                        "Process payments",
                        "Follow up on denied claims",
                        "Verify insurance coverage"
                    ],
                    "required_skills": ["Medical Billing", "ICD-10", "CPT Codes", "Insurance", "Attention to Detail"],
                    "preferred_skills": ["CPC", "EMR Systems", "Collections"],
                    "education": "Associate's degree or certification",
                    "posted_date": "2024-01-09"
                },
                {
                    "id": 508,
                    "title": "Radiologic Technologist",
                    "company": "Imaging Center",
                    "location": "Miami, FL",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$55,000 - $75,000",
                    "experience_level": "Entry-Mid Level",
                    "experience_years": "1-4",
                    "degree_required": "Associate's",
                    "description": "Perform diagnostic imaging examinations.",
                    "responsibilities": [
                        "Operate X-ray equipment",
                        "Position patients for imaging",
                        "Ensure image quality",
                        "Maintain equipment"
                    ],
                    "required_skills": ["Radiography", "Medical Imaging", "Patient Care", "Safety Protocols", "Technical Skills"],
                    "preferred_skills": ["CT", "MRI", "Mammography"],
                    "education": "Associate's degree, ARRT certification",
                    "posted_date": "2024-01-08"
                },
                {
                    "id": 509,
                    "title": "Clinical Research Coordinator",
                    "company": "Research Institute",
                    "location": "Boston, MA",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$50,000 - $70,000",
                    "experience_level": "Entry-Mid Level",
                    "experience_years": "1-3",
                    "degree_required": "Bachelor's",
                    "description": "Coordinate clinical trials and research studies.",
                    "responsibilities": [
                        "Recruit and screen participants",
                        "Collect and manage data",
                        "Ensure protocol compliance",
                        "Coordinate with research team"
                    ],
                    "required_skills": ["Clinical Research", "Data Collection", "Regulatory Compliance", "Organization", "Communication"],
                    "preferred_skills": ["GCP Certification", "IRB", "EDC Systems"],
                    "education": "Bachelor's in Life Sciences or related field",
                    "posted_date": "2024-01-07"
                },
                {
                    "id": 510,
                    "title": "Nurse Practitioner",
                    "company": "Primary Care Clinic",
                    "location": "Nashville, TN",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$95,000 - $125,000",
                    "experience_level": "Mid-Senior Level",
                    "experience_years": "3-7",
                    "degree_required": "Master's",
                    "description": "Provide primary and specialty healthcare services.",
                    "responsibilities": [
                        "Diagnose and treat illnesses",
                        "Order and interpret tests",
                        "Prescribe medications",
                        "Provide patient education"
                    ],
                    "required_skills": ["Advanced Practice Nursing", "Diagnosis", "Prescribing", "Patient Care", "EMR"],
                    "preferred_skills": ["Family Practice", "Specialty Certification"],
                    "education": "Master's or DNP, NP license",
                    "posted_date": "2024-01-06"
                }
            ]
        },
        {
            "id": 6,
            "name": "Design",
            "field": "Arts",
            "icon": "🎨",
            "jobs": [
                {
                    "id": 601,
                    "title": "Graphic Designer",
                    "company": "Creative Agency",
                    "location": "Los Angeles, CA",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$50,000 - $75,000",
                    "experience_level": "Entry-Mid Level",
                    "experience_years": "1-3",
                    "degree_required": "Bachelor's",
                    "description": "Create visual content for digital and print media.",
                    "responsibilities": [
                        "Design marketing materials",
                        "Create brand assets",
                        "Collaborate with marketing team",
                        "Maintain brand consistency"
                    ],
                    "required_skills": ["Adobe Creative Suite", "Graphic Design", "Typography", "Layout", "Branding"],
                    "preferred_skills": ["Illustration", "Motion Graphics", "UI Design"],
                    "education": "Bachelor's in Graphic Design or related field",
                    "posted_date": "2024-01-15"
                },
                {
                    "id": 602,
                    "title": "UX Designer",
                    "company": "Tech Innovators",
                    "location": "San Francisco, CA",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$80,000 - $120,000",
                    "experience_level": "Mid Level",
                    "experience_years": "3-5",
                    "degree_required": "Bachelor's",
                    "description": "Design user-centered digital experiences.",
                    "responsibilities": [
                        "Conduct user research",
                        "Create wireframes and prototypes",
                        "Design user flows",
                        "Test and iterate designs"
                    ],
                    "required_skills": ["UX Design", "Figma", "User Research", "Wireframing", "Prototyping"],
                    "preferred_skills": ["UI Design", "HTML/CSS", "Sketch"],
                    "education": "Bachelor's in Design, HCI, or related field",
                    "posted_date": "2024-01-14"
                },
                {
                    "id": 603,
                    "title": "UI Designer",
                    "company": "Digital Products Co",
                    "location": "Austin, TX",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$70,000 - $100,000",
                    "experience_level": "Mid Level",
                    "experience_years": "2-4",
                    "degree_required": "Bachelor's",
                    "description": "Design beautiful and functional user interfaces.",
                    "responsibilities": [
                        "Create UI designs for web and mobile",
                        "Design component libraries",
                        "Collaborate with developers",
                        "Maintain design systems"
                    ],
                    "required_skills": ["UI Design", "Figma", "Design Systems", "Visual Design", "CSS"],
                    "preferred_skills": ["Animation", "Interaction Design", "React"],
                    "education": "Bachelor's in Design or related field",
                    "posted_date": "2024-01-13"
                },
                {
                    "id": 604,
                    "title": "Art Director",
                    "company": "Advertising Firm",
                    "location": "New York, NY",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$90,000 - $130,000",
                    "experience_level": "Senior Level",
                    "experience_years": "6-9",
                    "degree_required": "Bachelor's",
                    "description": "Lead creative direction for advertising campaigns.",
                    "responsibilities": [
                        "Develop creative concepts",
                        "Lead design team",
                        "Present to clients",
                        "Oversee campaign execution"
                    ],
                    "required_skills": ["Creative Direction", "Leadership", "Branding", "Advertising", "Design"],
                    "preferred_skills": ["Copywriting", "Photography", "Video"],
                    "education": "Bachelor's in Advertising or Design",
                    "posted_date": "2024-01-12"
                },
                {
                    "id": 605,
                    "title": "Motion Graphics Designer",
                    "company": "Media Production Studio",
                    "location": "Los Angeles, CA",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$65,000 - $95,000",
                    "experience_level": "Mid Level",
                    "experience_years": "3-5",
                    "degree_required": "Bachelor's",
                    "description": "Create animated graphics for video and digital media.",
                    "responsibilities": [
                        "Design motion graphics",
                        "Create animations",
                        "Edit video content",
                        "Collaborate with video team"
                    ],
                    "required_skills": ["After Effects", "Motion Graphics", "Animation", "Video Editing", "Cinema 4D"],
                    "preferred_skills": ["3D Animation", "Illustration", "Sound Design"],
                    "education": "Bachelor's in Motion Graphics or Animation",
                    "posted_date": "2024-01-11"
                },
                {
                    "id": 606,
                    "title": "Web Designer",
                    "company": "Web Solutions",
                    "location": "Remote",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$55,000 - $80,000",
                    "experience_level": "Entry-Mid Level",
                    "experience_years": "1-3",
                    "degree_required": "Bachelor's",
                    "description": "Design and build responsive websites.",
                    "responsibilities": [
                        "Design website layouts",
                        "Create mockups and prototypes",
                        "Code HTML/CSS",
                        "Optimize for responsive design"
                    ],
                    "required_skills": ["Web Design", "HTML", "CSS", "Figma", "Responsive Design"],
                    "preferred_skills": ["JavaScript", "WordPress", "SEO"],
                    "education": "Bachelor's in Web Design or related field",
                    "posted_date": "2024-01-10"
                },
                {
                    "id": 607,
                    "title": "Brand Designer",
                    "company": "Branding Studio",
                    "location": "Chicago, IL",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$60,000 - $90,000",
                    "experience_level": "Mid Level",
                    "experience_years": "3-5",
                    "degree_required": "Bachelor's",
                    "description": "Create and maintain brand identities.",
                    "responsibilities": [
                        "Design brand identities",
                        "Create brand guidelines",
                        "Design marketing collateral",
                        "Ensure brand consistency"
                    ],
                    "required_skills": ["Branding", "Adobe Creative Suite", "Typography", "Logo Design", "Identity Design"],
                    "preferred_skills": ["Packaging", "Illustration", "Strategy"],
                    "education": "Bachelor's in Graphic Design",
                    "posted_date": "2024-01-09"
                },
                {
                    "id": 608,
                    "title": "3D Designer",
                    "company": "Gaming Studio",
                    "location": "Seattle, WA",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$70,000 - $105,000",
                    "experience_level": "Mid Level",
                    "experience_years": "3-6",
                    "degree_required": "Bachelor's",
                    "description": "Create 3D models and environments for games.",
                    "responsibilities": [
                        "Model 3D assets",
                        "Create textures",
                        "Optimize for game engines",
                        "Collaborate with game team"
                    ],
                    "required_skills": ["3D Modeling", "Maya", "Blender", "Texturing", "UV Mapping"],
                    "preferred_skills": ["Substance Painter", "ZBrush", "Unity"],
                    "education": "Bachelor's in 3D Design or Game Art",
                    "posted_date": "2024-01-08"
                },
                {
                    "id": 609,
                    "title": "Product Designer",
                    "company": "SaaS Company",
                    "location": "San Francisco, CA",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$95,000 - $140,000",
                    "experience_level": "Mid-Senior Level",
                    "experience_years": "4-7",
                    "degree_required": "Bachelor's",
                    "description": "Design end-to-end product experiences.",
                    "responsibilities": [
                        "Lead product design projects",
                        "Conduct user research",
                        "Create design systems",
                        "Collaborate with product team"
                    ],
                    "required_skills": ["Product Design", "UX/UI", "Figma", "User Research", "Design Systems"],
                    "preferred_skills": ["Prototyping", "Analytics", "HTML/CSS"],
                    "education": "Bachelor's in Design or HCI",
                    "posted_date": "2024-01-07"
                },
                {
                    "id": 610,
                    "title": "Creative Director",
                    "company": "Marketing Agency",
                    "location": "New York, NY",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$110,000 - $160,000",
                    "experience_level": "Senior Level",
                    "experience_years": "8-12",
                    "degree_required": "Bachelor's",
                    "description": "Lead creative vision and strategy for agency.",
                    "responsibilities": [
                        "Set creative direction",
                        "Lead creative team",
                        "Present to clients",
                        "Develop brand strategies"
                    ],
                    "required_skills": ["Creative Direction", "Leadership", "Strategy", "Design", "Presentation"],
                    "preferred_skills": ["Advertising", "Copywriting", "Business Development"],
                    "education": "Bachelor's in Design, Advertising, or Fine Arts",
                    "posted_date": "2024-01-06"
                }
            ]
        },
        {
            "id": 7,
            "name": "Education",
            "field": "Education",
            "icon": "📚",
            "jobs": [
                {
                    "id": 701,
                    "title": "Elementary Teacher",
                    "company": "Public School District",
                    "location": "Phoenix, AZ",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$45,000 - $60,000",
                    "experience_level": "Entry-Mid Level",
                    "experience_years": "0-3",
                    "degree_required": "Bachelor's",
                    "description": "Teach elementary school students across multiple subjects.",
                    "responsibilities": [
                        "Plan and deliver lessons",
                        "Assess student progress",
                        "Manage classroom",
                        "Communicate with parents"
                    ],
                    "required_skills": ["Teaching", "Curriculum Development", "Classroom Management", "Communication", "Patience"],
                    "preferred_skills": ["ESL", "Special Education", "Technology Integration"],
                    "education": "Bachelor's in Education with teaching certificate",
                    "posted_date": "2024-01-15"
                },
                {
                    "id": 702,
                    "title": "High School Math Teacher",
                    "company": "Academy High School",
                    "location": "Dallas, TX",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$50,000 - $70,000",
                    "experience_level": "Mid Level",
                    "experience_years": "2-5",
                    "degree_required": "Bachelor's",
                    "description": "Teach mathematics to high school students.",
                    "responsibilities": [
                        "Teach algebra and calculus",
                        "Prepare students for exams",
                        "Grade assignments",
                        "Provide extra help"
                    ],
                    "required_skills": ["Mathematics", "Teaching", "Curriculum Planning", "Assessment", "Technology"],
                    "preferred_skills": ["AP Calculus", "Statistics", "Tutoring"],
                    "education": "Bachelor's in Math Education with teaching certificate",
                    "posted_date": "2024-01-14"
                },
                {
                    "id": 703,
                    "title": "Special Education Teacher",
                    "company": "Inclusive Learning Center",
                    "location": "Portland, OR",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$48,000 - $68,000",
                    "experience_level": "Mid Level",
                    "experience_years": "2-5",
                    "degree_required": "Bachelor's",
                    "description": "Provide specialized instruction to students with disabilities.",
                    "responsibilities": [
                        "Develop IEPs",
                        "Adapt curriculum",
                        "Work with support staff",
                        "Monitor student progress"
                    ],
                    "required_skills": ["Special Education", "IEP Development", "Differentiated Instruction", "Behavior Management", "Patience"],
                    "preferred_skills": ["ABA", "Autism Spectrum", "Assistive Technology"],
                    "education": "Bachelor's in Special Education with certification",
                    "posted_date": "2024-01-13"
                },
                {
                    "id": 704,
                    "title": "University Professor",
                    "company": "State University",
                    "location": "Ann Arbor, MI",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$70,000 - $110,000",
                    "experience_level": "Senior Level",
                    "experience_years": "5-10",
                    "degree_required": "PhD",
                    "description": "Teach undergraduate and graduate courses.",
                    "responsibilities": [
                        "Teach courses",
                        "Conduct research",
                        "Publish academic papers",
                        "Advise students"
                    ],
                    "required_skills": ["Teaching", "Research", "Academic Writing", "Curriculum Development", "Mentoring"],
                    "preferred_skills": ["Grant Writing", "Public Speaking", "Service"],
                    "education": "PhD in relevant field",
                    "posted_date": "2024-01-12"
                },
                {
                    "id": 705,
                    "title": "Instructional Designer",
                    "company": "Online Learning Platform",
                    "location": "Remote",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$60,000 - $85,000",
                    "experience_level": "Mid Level",
                    "experience_years": "3-5",
                    "degree_required": "Master's",
                    "description": "Design engaging online learning experiences.",
                    "responsibilities": [
                        "Design course content",
                        "Create learning assessments",
                        "Use LMS platforms",
                        "Collaborate with subject experts"
                    ],
                    "required_skills": ["Instructional Design", "E-Learning", "LMS", "Articulate", "Assessment Design"],
                    "preferred_skills": ["Video Production", "Graphic Design", "ADDIE"],
                    "education": "Master's in Instructional Design or Education",
                    "posted_date": "2024-01-11"
                },
                {
                    "id": 706,
                    "title": "School Principal",
                    "company": "Charter School Network",
                    "location": "Denver, CO",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$85,000 - $120,000",
                    "experience_level": "Senior Level",
                    "experience_years": "8-12",
                    "degree_required": "Master's",
                    "description": "Lead school operations and instructional programs.",
                    "responsibilities": [
                        "Lead school staff",
                        "Manage budget",
                        "Ensure academic standards",
                        "Engage with community"
                    ],
                    "required_skills": ["Leadership", "School Administration", "Budget Management", "Curriculum", "Communication"],
                    "preferred_skills": ["Data Analysis", "Change Management", "Policy"],
                    "education": "Master's in Educational Leadership with admin license",
                    "posted_date": "2024-01-10"
                },
                {
                    "id": 707,
                    "title": "Academic Advisor",
                    "company": "Community College",
                    "location": "San Diego, CA",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$45,000 - $60,000",
                    "experience_level": "Entry-Mid Level",
                    "experience_years": "1-3",
                    "degree_required": "Bachelor's",
                    "description": "Guide students through academic planning and career decisions.",
                    "responsibilities": [
                        "Advise students on courses",
                        "Develop academic plans",
                        "Monitor student progress",
                        "Provide career guidance"
                    ],
                    "required_skills": ["Advising", "Communication", "Counseling", "Student Services", "Organization"],
                    "preferred_skills": ["Career Counseling", "Transfer Advising", "CRM"],
                    "education": "Bachelor's degree, Master's preferred",
                    "posted_date": "2024-01-09"
                },
                {
                    "id": 708,
                    "title": "ESL Teacher",
                    "company": "Language Institute",
                    "location": "Miami, FL",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$42,000 - $58,000",
                    "experience_level": "Entry-Mid Level",
                    "experience_years": "1-3",
                    "degree_required": "Bachelor's",
                    "description": "Teach English to non-native speakers.",
                    "responsibilities": [
                        "Teach English language skills",
                        "Assess language proficiency",
                        "Create lesson plans",
                        "Support cultural adaptation"
                    ],
                    "required_skills": ["ESL Teaching", "TESOL", "Language Assessment", "Curriculum Development", "Cultural Sensitivity"],
                    "preferred_skills": ["Bilingual", "CELTA", "Online Teaching"],
                    "education": "Bachelor's degree with TESOL/TEFL certification",
                    "posted_date": "2024-01-08"
                },
                {
                    "id": 709,
                    "title": "Education Consultant",
                    "company": "EdTech Consulting",
                    "location": "Remote",
                    "type": "Full-time",
                    "remote": True,
                    "salary": "$65,000 - $95,000",
                    "experience_level": "Mid-Senior Level",
                    "experience_years": "5-8",
                    "degree_required": "Master's",
                    "description": "Advise schools and districts on educational improvement.",
                    "responsibilities": [
                        "Conduct needs assessments",
                        "Develop improvement plans",
                        "Provide professional development",
                        "Evaluate programs"
                    ],
                    "required_skills": ["Educational Consulting", "Data Analysis", "Professional Development", "Curriculum", "Communication"],
                    "preferred_skills": ["Grant Writing", "Assessment", "Technology Integration"],
                    "education": "Master's in Education or related field",
                    "posted_date": "2024-01-07"
                },
                {
                    "id": 710,
                    "title": "Curriculum Specialist",
                    "company": "School District Office",
                    "location": "Charlotte, NC",
                    "type": "Full-time",
                    "remote": False,
                    "salary": "$60,000 - $80,000",
                    "experience_level": "Mid-Senior Level",
                    "experience_years": "5-8",
                    "degree_required": "Master's",
                    "description": "Develop and align curriculum across schools.",
                    "responsibilities": [
                        "Design curriculum frameworks",
                        "Align with standards",
                        "Train teachers",
                        "Evaluate effectiveness"
                    ],
                    "required_skills": ["Curriculum Development", "Standards Alignment", "Instructional Design", "Training", "Assessment"],
                    "preferred_skills": ["Educational Technology", "Data Analysis", "Leadership"],
                    "education": "Master's in Curriculum & Instruction",
                    "posted_date": "2024-01-06"
                }
            ]
        }
        # More categories will be added...
    ]
}


class JobsAPIHandler(BaseHTTPRequestHandler):

    # --- Helper to write JSON with proper headers/CORS ---
    def _write_json(self, payload, status=200):
        self.send_response(status)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(payload, ensure_ascii=False).encode('utf-8'))

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_GET(self):
        # Parse URL and query parameters
        parsed_path = urllib.parse.urlparse(self.path)
        path = parsed_path.path
        query_params = urllib.parse.parse_qs(parsed_path.query)

        # Health check
        if path == '/api/jobs/health':
            response = {
                "status": "healthy",
                "message": "Jobs API running",
                "total_categories": len(JOBS_DATABASE["categories"]),
                "total_jobs": sum(len(cat["jobs"]) for cat in JOBS_DATABASE["categories"])
            }
            return self._write_json(response, 200)

        # Get all categories (summary)
        if path == '/api/jobs/categories':
            categories_summary = [
                {
                    "id": cat["id"],
                    "name": cat["name"],
                    "field": cat["field"],
                    "icon": cat["icon"],
                    "job_count": len(cat["jobs"])
                }
                for cat in JOBS_DATABASE["categories"]
            ]
            return self._write_json(categories_summary, 200)

        # Get all jobs with filters
        if path == '/api/jobs':
            # Extract filter parameters with safe defaults
            filters = {
                "search":   query_params.get('search', [''])[0].lower(),
                "field":    query_params.get('field', ['all'])[0],
                "category": query_params.get('category', ['all'])[0],
                "experience": query_params.get('experience', ['all'])[0],
                "degree":     query_params.get('degree', ['all'])[0],
                "remote":     query_params.get('remote', ['all'])[0],
                "skills":     query_params.get('skills', [''])[0].lower()
            }

            filtered_jobs = []
            for category in JOBS_DATABASE["categories"]:
                # Field filter (respect "all")
                if filters["field"] != "all" and category["field"] != filters["field"]:
                    continue

                # Category name filter (respect "all")
                if filters["category"] != "all" and category["name"] != filters["category"]:
                    continue

                for job in category["jobs"]:
                    # Search filter (title/description/required skills)
                    if filters["search"]:
                        searchable = f"{job['title']} {job['description']} {' '.join(job['required_skills'])}".lower()
                        if filters["search"] not in searchable:
                            continue

                    # Experience level (respect "all")
                    if filters["experience"] != "all" and filters["experience"] != job["experience_level"]:
                        continue

                    # Degree (respect "all")
                    if filters["degree"] != "all" and filters["degree"] != job["degree_required"]:
                        continue

                    # Remote: only apply if explicitly "true" or "false"
                    remote_param = filters["remote"].lower()
                    if remote_param in ("true", "false"):
                        want_remote = (remote_param == "true")
                        if job["remote"] != want_remote:
                            continue

                    # Skills (substring match across required + preferred)
                    if filters["skills"]:
                        job_skills = " ".join(job["required_skills"] + job["preferred_skills"]).lower()
                        if filters["skills"] not in job_skills:
                            continue

                    # Add category info to job
                    job_with_category = job.copy()
                    job_with_category["category"] = category["name"]
                    job_with_category["field"] = category["field"]
                    filtered_jobs.append(job_with_category)

            response = {
                "total": len(filtered_jobs),
                "jobs": filtered_jobs
            }
            return self._write_json(response, 200)

        # Get single job by ID
        if path.startswith('/api/jobs/'):
            try:
                job_id = int(path.split('/')[-1])

                for category in JOBS_DATABASE["categories"]:
                    for job in category["jobs"]:
                        if job["id"] == job_id:
                            job_with_category = job.copy()
                            job_with_category["category"] = category["name"]
                            job_with_category["field"] = category["field"]
                            return self._write_json(job_with_category, 200)

                # Job not found
                return self._write_json({"error": "Job not found"}, 404)

            except ValueError:
                # Not an integer id
                return self._write_json({"error": "Invalid job id"}, 400)

        # Not found
        return self._write_json({"error": "Endpoint not found"}, 404)

    def log_message(self, format, *args):
        # Custom logging
        print(f"📡 {self.command} {self.path}")


def run_server(port=5051):
    server_address = ('', port)
    httpd = HTTPServer(server_address, JobsAPIHandler)

    print("\n" + "="*60)
    print("💼 JOBS API SERVER")
    print("="*60)
    print(f"📊 Server: http://localhost:{port}")
    print(f"🔗 API Endpoints:")
    print(f"   • GET  /api/jobs/health")
    print(f"   • GET  /api/jobs/categories")
    print(f"   • GET  /api/jobs")
    print(f"   • GET  /api/jobs/{{id}}")
    print("="*60)
    print(f"📌 Features:")
    print(f"   • {sum(len(cat['jobs']) for cat in JOBS_DATABASE['categories'])} jobs across {len(JOBS_DATABASE['categories'])} categories")
    print(f"   • Advanced filtering (field, experience, degree, remote, skills)")
    print(f"   • Detailed job descriptions with requirements")
    print(f"   • Search functionality")
    print("="*60)
    print("\n✅ Ready to serve job listings!")
    print("Press Ctrl+C to stop\n")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down...")
        httpd.shutdown()
        print("✅ Stopped\n")


if __name__ == '__main__':
    run_server(5051)

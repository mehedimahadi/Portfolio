"""
ALL PORTFOLIO CONTENT LIVES HERE. Edit this file, commit, and Vercel redeploys.
Anything left as "" or [] is simply hidden on the page.
Nothing below invents dates, achievements or project facts: fill those in yourself.
"""

PROFILE = {
    "name": "Md. Mehedi Hasan",
    "title": "Software Quality Assurance Engineer",
    "subtitle": "Project Management · Product Quality",
    "tagline": "Bridging Software Quality, Technology, and Project Delivery.",
    "headline": "Building better software through quality, strategy and execution.",
    "intro": "Software Quality Assurance Engineer with a passion for product quality, automation, and effective project delivery.",
    "available": True,  # set False to hide the availability badge
    "availability_text": "Open to new opportunities",
    "email": "mehedimahadi8@gmail.com",      
    "cv_file": "cv/Mehedi_Hasan_CV.pdf",    # put your PDF in static/cv/
    "photo": "photo/Mehedi-Formal.jpg",                            # e.g. "img/mehedi.jpg" inside static/
}

SOCIALS = [
    {"label": "LinkedIn", "icon": "linkedin", "url": "https://www.linkedin.com/in/mdmehedihasanmahadi/"},
    {"label": "GitHub", "icon": "github", "url": "https://github.com/mehedimahadi"},
    {"label": "Email", "icon": "mail", "url": "mailto:mehedimahadi8@gmail.com"},
    {"label": "Codeforces", "icon": "code", "url": "https://codeforces.com/profile/MdMehediHasan"},

]

ABOUT = {
    "title": "From finding defects to shaping delivery.",
    "paragraphs": [
        "I'm a Software Quality Assurance Engineer with 3+ years of experience testing web, mobile and enterprise applications. My work covers manual testing, API testing, automation testing, test planning and defect management.",
        "Along the way, QA pulled me closer to the whole product: clarifying requirements, planning sprints, talking to stakeholders and supporting delivery from first idea to release.",
        "I focus on reliable software by combining technical testing, analytical thinking and clear project coordination.",
    ],
    "highlights": [
        {"icon": "badge-check", "text": "3+ years in software quality assurance"},
        {"icon": "building-2", "text": "Enterprise application testing"},
        {"icon": "flask-conical", "text": "Manual, API and automation testing"},
        {"icon": "users", "text": "Cross-functional team collaboration"},
        {"icon": "file-text", "text": "Requirement analysis and documentation"},
        {"icon": "refresh-cw", "text": "Agile project environments"},
    ],
}

# Add verified numbers to show animated counters, e.g. {"value": 30, "suffix": "+", "label": "Test cycles"}
STATS = [
    {"value": 3, "suffix": "+", "label": "Years in QA", "decimals": 1},
]

# Newest first. Add "period": "Jan 2024 - Present" and "achievements": [...] when you want them shown.
TIMELINE = [
    {
        "company": "Ontenet Digital Limited",
        "role": "Software Quality Assurance Engineer",
        "period": "",
        "current": True,
        "logo": "",
        "thumbnail": "",
        "summary": "Current role, working on product development with developers and product teams.",
        "responsibilities": [
            "Product development collaboration",
            "Software testing and quality assurance",
            "Test planning and execution",
            "Defect identification and reporting",
            "Collaboration with developers and product teams",
        ],
        "achievements": [],
    },
    {
        "company": "Wafi Solutions",
        "role": "Software Quality Assurance / Project Coordination",
        "period": "",
        "current": False,
        "logo": "",
        "thumbnail": "",
        "summary": "QA combined with project coordination.",
        "responsibilities": [
            "QA activities",
            "Project coordination",
            "Requirement clarification",
            "Sprint planning and collaboration",
            "Product quality management",
        ],
        "achievements": [],
    },
    {
        "company": "PlayOn24",
        "role": "SQA Engineer & Project Coordination",
        "period": "",
        "current": False,
        "logo": "",
        "thumbnail": "",
        "summary": "Hands-on testing across manual, automation and API work, plus coordination.",
        "responsibilities": [
            "Manual testing",
            "Automation testing",
            "API testing",
            "Functional testing",
            "Project coordination",
            "Agile collaboration",
        ],
        "achievements": [],
    },
    {
        "company": "D-SAI",
        "role": "Software Quality Assurance Engineer",
        "period": "",
        "current": False,
        "logo": "",
        "thumbnail": "",
        "summary": "Web application testing, including ScanRoster-related product work.",
        "responsibilities": [
            "Web application testing",
            "Functional and regression testing",
            "API validation",
            "Database validation",
            "ScanRoster-related product testing",
            "Product feedback and issue reporting",
        ],
        "achievements": [],
    },
]

# Set "show": False on any project you do not have permission to display publicly.
# Add "image": "img/projects/name.png" (inside static/) for a screenshot.
PROJECT_CATEGORIES = [
    {
        "name": "ERP & Business Management",
        "icon": "briefcase-business",
        "projects": [
            {"name": "AgroERP", "company": "", "industry": "Agriculture / ERP", "description": "", "role": "", "responsibilities": [], "scope": [], "tools": [], "contributions": [], "image": "", "show": True},
            {"name": "Custom ERP solutions", "company": "", "industry": "Business management", "description": "", "role": "", "responsibilities": [], "scope": [], "tools": [], "contributions": [], "image": "", "show": True},
            {"name": "Accounting & business management systems", "company": "", "industry": "Finance / Business", "description": "", "role": "", "responsibilities": [], "scope": [], "tools": [], "contributions": [], "image": "", "show": True},
        ],
    },
    {
        "name": "HRM & Workforce",
        "icon": "users-round",
        "projects": [
            {"name": "HRM24", "company": "", "industry": "Human resources", "description": "", "role": "", "responsibilities": [], "scope": [], "tools": [], "contributions": [], "image": "", "show": True},
            {"name": "ScanRoster", "company": "D-SAI", "industry": "Workforce management", "description": "", "role": "Software Quality Assurance Engineer", "responsibilities": ["Web application testing", "Functional and regression testing", "API and database validation", "Product feedback and issue reporting"], "scope": [], "tools": [], "contributions": [], "image": "", "show": True},
        ],
    },
    {
        "name": "E-Commerce & SaaS",
        "icon": "shopping-cart",
        "projects": [
            {"name": "E-commerce platforms", "company": "", "industry": "Retail", "description": "", "role": "", "responsibilities": [], "scope": [], "tools": [], "contributions": [], "image": "", "show": True},
            {"name": "SaaS applications", "company": "", "industry": "Software", "description": "", "role": "", "responsibilities": [], "scope": [], "tools": [], "contributions": [], "image": "", "show": True},
            {"name": "POS & business solutions", "company": "", "industry": "Retail / POS", "description": "", "role": "", "responsibilities": [], "scope": [], "tools": [], "contributions": [], "image": "", "show": True},
        ],
    },
    {
        "name": "Hospitality & Property",
        "icon": "hotel",
        "projects": [
            {"name": "PMS solutions", "company": "", "industry": "Hospitality", "description": "", "role": "", "responsibilities": [], "scope": [], "tools": [], "contributions": [], "image": "", "show": True},
            {"name": "Hotel management applications", "company": "", "industry": "Hospitality", "description": "", "role": "", "responsibilities": [], "scope": [], "tools": [], "contributions": [], "image": "", "show": True},
            {"name": "Guest management systems", "company": "", "industry": "Hospitality", "description": "", "role": "", "responsibilities": [], "scope": [], "tools": [], "contributions": [], "image": "", "show": True},
        ],
    },
    {
        "name": "IoT & Smart Solutions",
        "icon": "cpu",
        "projects": [
            {"name": "Smart parking solutions", "company": "", "industry": "IoT", "description": "", "role": "", "responsibilities": [], "scope": [], "tools": [], "contributions": [], "image": "", "show": True},
            {"name": "IoT-integrated applications", "company": "", "industry": "IoT", "description": "", "role": "", "responsibilities": [], "scope": [], "tools": [], "contributions": [], "image": "", "show": True},
        ],
    },
]

RESPONSIBILITIES = {
    "note": "Two complementary areas of experience that I've practised side by side, not separate full-time positions.",
    "areas": [
        {
            "title": "Software Quality Assurance",
            "icon": "shield-check",
            "items": [
                ("Requirement Analysis", "clipboard-list"), ("Test Planning", "map"),
                ("Test Case Design", "list-checks"), ("Test Execution", "play"),
                ("Functional Testing", "toggle-right"), ("Regression Testing", "repeat"),
                ("API Testing", "plug-zap"), ("Automation Testing", "bot"),
                ("Cross-browser Testing", "globe"), ("Database Validation", "database"),
                ("Performance Testing", "gauge"), ("Defect Reporting", "bug"),
                ("Quality Documentation", "file-text"), ("Release Validation", "rocket"),
            ],
        },
        {
            "title": "Project Management & Coordination",
            "icon": "kanban",
            "items": [
                ("Requirement Gathering", "search"), ("Requirement Clarification", "message-circle-question"),
                ("Sprint Planning", "calendar-range"), ("Daily Scrum", "sun"),
                ("Sprint Review", "presentation"), ("Sprint Retrospective", "rotate-ccw"),
                ("Task Coordination", "git-merge"), ("Stakeholder Communication", "messages-square"),
                ("Cross-functional Collaboration", "users"), ("Progress Monitoring", "activity"),
                ("Product Delivery Support", "package-check"), ("Project Documentation", "notebook-pen"),
            ],
        },
    ],
}

SKILLS = [
    {"group": "Testing", "icon": "flask-conical", "items": ["Manual Testing", "Functional Testing", "Regression Testing", "API Testing", "Automation Testing", "Performance Testing"]},
    {"group": "Automation & Programming", "icon": "code-xml", "items": ["Selenium", "Python", "Appium", "SQL"]},
    {"group": "API & Development Tools", "icon": "wrench", "items": ["Postman", "Swagger UI", "JIRA", "Git"]},
    {"group": "Project Management", "icon": "kanban", "items": ["Agile", "Scrum", "Sprint Planning", "Requirement Analysis", "Project Coordination", "Documentation"]},
]

QA_STEPS = [
    ("Requirement Analysis", "clipboard-list", "Read requirements closely and raise gaps before anything is built."),
    ("Test Planning", "map", "Decide scope, risks, environments and what done looks like."),
    ("Test Case Design", "list-checks", "Turn requirements into clear, repeatable test cases."),
    ("Test Execution", "play", "Run the tests on the right builds, devices and browsers."),
    ("Defect Reporting", "bug", "Report issues with steps, evidence and severity so they can be fixed fast."),
    ("Retesting", "check-check", "Confirm each fix actually solves the problem."),
    ("Regression Testing", "repeat", "Make sure the fix hasn't broken anything that worked before."),
    ("Release Validation", "rocket", "Final checks before the product reaches users."),
]

PM_STEPS = [
    ("Requirement Gathering", "search", "Understand what stakeholders and users need."),
    ("Backlog Preparation", "list-ordered", "Shape needs into clear, prioritised work items."),
    ("Sprint Planning", "calendar-range", "Agree on what the team will deliver this sprint."),
    ("Development Coordination", "git-merge", "Keep developers, designers and product aligned."),
    ("QA Execution", "shield-check", "Test continuously so quality is built in, not bolted on."),
    ("Sprint Review", "presentation", "Show the work, collect feedback, adjust."),
    ("Delivery", "package-check", "Release with confidence and clear documentation."),
]

GOALS = {
    "title": "Where quality meets product leadership.",
    "text": "I want to keep growing on the technical side of quality while taking on more ownership of how products are planned and delivered.",
    "items": [
        ("Advanced Software Quality Engineering", "award"),
        ("QA Automation Engineering", "bot"),
        ("AI-powered Software Testing", "sparkles"),
        ("CI/CD and Continuous Testing", "infinity"),
        ("Technical Project Management", "kanban"),
        ("Product Management", "compass"),
        ("End-to-end Software Delivery", "route"),
    ],
    "footer": "These are learning goals and directions, not claims of current expertise.",
}

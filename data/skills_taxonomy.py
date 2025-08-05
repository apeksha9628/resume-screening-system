"""
Skills taxonomy for resume and job description analysis
"""

# Technical Skills Categories
TECHNICAL_SKILLS = {
    'programming_languages': [
        'python', 'java', 'javascript', 'typescript', 'c++', 'c#', 'go', 'rust',
        'swift', 'kotlin', 'scala', 'r', 'matlab', 'sql', 'html', 'css', 'php',
        'ruby', 'perl', 'shell', 'bash', 'powershell', 'vb.net', 'objective-c',
        'dart', 'elixir', 'clojure', 'haskell', 'lua', 'groovy', 'cobol', 'fortran','pyspark'

    ],
    
    'web_frameworks': [
        'react', 'angular', 'vue.js', 'svelte', 'ember.js', 'backbone.js',
        'django', 'flask', 'fastapi', 'pyramid', 'tornado', 'bottle',
        'spring', 'spring boot', 'struts', 'jsf', 'play framework',
        'express.js', 'koa.js', 'nest.js', 'hapi.js', 'meteor.js',
        'laravel', 'symphony', 'codeigniter', 'zend', 'yii',
        'rails', 'sinatra', 'hanami', 'grape',
        'asp.net', 'asp.net core', 'mvc', 'web api', 'blazor'
    ],
    
    'mobile_frameworks': [
        'react native', 'flutter', 'ionic', 'xamarin', 'cordova', 'phonegap',
        'native script', 'unity', 'unreal engine', 'android sdk', 'ios sdk',
        'swift ui', 'jetpack compose', 'kotlin multiplatform'
    ],
    
    'databases': [
        'mysql', 'postgresql', 'sqlite', 'oracle', 'sql server', 'mariadb',
        'mongodb', 'cassandra', 'dynamodb', 'couchdb', 'neo4j', 'redis',
        'elasticsearch', 'solr', 'influxdb', 'timescaledb', 'clickhouse',
        'firebase', 'cosmos db', 'aurora', 'bigquery', 'snowflake'
    ],
    
    'cloud_platforms': [
        'aws', 'azure', 'google cloud platform', 'gcp', 'ibm cloud',
        'oracle cloud', 'alibaba cloud', 'digitalocean', 'linode',
        'heroku', 'vercel', 'netlify', 'cloudflare', 'firebase'
    ],
    
    'aws_services': [
        'ec2', 'lambda', 's3', 'rds', 'dynamodb', 'cloudformation',
        'cloudwatch', 'iam', 'vpc', 'api gateway', 'sqs', 'sns',
        'elasticbeanstalk', 'ecs', 'eks', 'fargate', 'cloudfront',
        'route 53', 'elastic load balancer', 'auto scaling'
    ],
    
    'azure_services': [
        'azure functions', 'azure app service', 'azure sql database',
        'cosmos db', 'azure storage', 'azure virtual machines',
        'azure kubernetes service', 'azure devops', 'azure active directory',
        'azure monitor', 'azure resource manager', 'azure cognitive services'
    ],
    
    'devops_tools': [
        'docker', 'kubernetes', 'jenkins', 'gitlab ci', 'github actions',
        'azure devops', 'terraform', 'ansible', 'puppet', 'chef',
        'vagrant', 'helm', 'istio', 'prometheus', 'grafana', 'elk stack',
        'splunk', 'datadog', 'new relic', 'nagios', 'zabbix'
    ],
    
    'version_control': [
        'git', 'github', 'gitlab', 'bitbucket', 'subversion', 'svn',
        'mercurial', 'perforce', 'tfs', 'azure repos'
    ],
    
    'data_science_ml': [
        'machine learning', 'deep learning', 'artificial intelligence',
        'natural language processing', 'nlp', 'computer vision',
        'data science', 'data analysis', 'statistics', 'big data',
        'tensorflow', 'pytorch', 'keras', 'scikit-learn', 'pandas',
        'numpy', 'matplotlib', 'seaborn', 'plotly', 'jupyter',
        'apache spark', 'hadoop', 'kafka', 'airflow', 'mlflow'
    ],
    
    'testing_frameworks': [
        'jest', 'mocha', 'jasmine', 'cypress', 'selenium', 'puppeteer',
        'junit', 'testng', 'mockito', 'pytest', 'unittest', 'nose',
        'rspec', 'minitest', 'nunit', 'xunit', 'mstest'
    ],
    
    'development_tools': [
        'visual studio code', 'intellij idea', 'eclipse', 'sublime text',
        'atom', 'vim', 'emacs', 'notepad++', 'webstorm', 'pycharm',
        'android studio', 'xcode', 'visual studio', 'netbeans'
    ],
    
    'operating_systems': [
        'linux', 'ubuntu', 'centos', 'red hat', 'debian', 'fedora',
        'windows', 'windows server', 'macos', 'unix', 'freebsd'
    ],
    
    'networking_security': [
        'tcp/ip', 'http/https', 'dns', 'ssl/tls', 'vpn', 'firewall',
        'load balancing', 'reverse proxy', 'oauth', 'jwt', 'saml',
        'kerberos', 'ldap', 'penetration testing', 'vulnerability assessment',
        'encryption', 'cybersecurity', 'information security'
    ]
}

# Soft Skills Categories
SOFT_SKILLS = {
    'leadership': [
        'leadership', 'team leadership', 'project leadership', 'people management',
        'team management', 'coaching', 'mentoring', 'delegation', 'motivation',
        'strategic thinking', 'vision', 'decision making', 'conflict resolution'
    ],
    
    'communication': [
        'communication', 'verbal communication', 'written communication',
        'presentation skills', 'public speaking', 'interpersonal skills',
        'active listening', 'negotiation', 'persuasion', 'storytelling',
        'documentation', 'technical writing', 'cross-cultural communication'
    ],
    
    'collaboration': [
        'teamwork', 'collaboration', 'cross-functional collaboration',
        'partnership', 'relationship building', 'networking', 'facilitation',
        'consensus building', 'stakeholder management', 'client relations'
    ],
    
    'problem_solving': [
        'problem solving', 'analytical thinking', 'critical thinking',
        'troubleshooting', 'debugging', 'root cause analysis',
        'creative thinking', 'innovation', 'research', 'investigation'
    ],
    
    'project_management': [
        'project management', 'program management', 'agile', 'scrum',
        'kanban', 'waterfall', 'pmp', 'planning', 'scheduling',
        'resource management', 'risk management', 'quality assurance',
        'process improvement', 'change management'
    ],
    
    'adaptability': [
        'adaptability', 'flexibility', 'agility', 'resilience',
        'change management', 'continuous learning', 'growth mindset',
        'open-mindedness', 'cultural adaptability', 'stress management'
    ],
    
    'time_management': [
        'time management', 'prioritization', 'organization',
        'multitasking', 'deadline management', 'efficiency',
        'productivity', 'task management', 'workflow optimization'
    ],
    
    'customer_focus': [
        'customer service', 'customer focus', 'client management',
        'user experience', 'customer satisfaction', 'service orientation',
        'empathy', 'patience', 'customer support', 'account management'
    ]
}

# Industry-Specific Skills
INDUSTRY_SKILLS = {
    'fintech': [
        'financial modeling', 'risk management', 'compliance', 'regulatory',
        'trading systems', 'payment processing', 'blockchain', 'cryptocurrency',
        'quantitative analysis', 'derivatives', 'portfolio management',
        'fraud detection', 'kyc', 'aml', 'gdpr', 'sox', 'basel'
    ],
    
    'healthcare': [
        'hipaa', 'hl7', 'fhir', 'emr', 'ehr', 'medical devices',
        'clinical trials', 'fda', 'gmp', 'clinical data management',
        'telemedicine', 'health informatics', 'medical imaging',
        'pharmacovigilance', 'regulatory affairs'
    ],
    
    'ecommerce': [
        'shopify', 'magento', 'woocommerce', 'payment gateways',
        'inventory management', 'order management', 'shipping',
        'logistics', 'supply chain', 'merchandising', 'pricing',
        'conversion optimization', 'a/b testing', 'personalization'
    ],
    
    'gaming': [
        'unity', 'unreal engine', 'game development', 'game design',
        'graphics programming', 'shader programming', 'physics simulation',
        'ai for games', 'multiplayer systems', 'game monetization',
        'user acquisition', 'game analytics', 'playtesting'
    ],
    
    'automotive': [
        'automotive', 'can bus', 'autosar', 'functional safety',
        'iso 26262', 'embedded systems', 'real-time systems',
        'adas', 'autonomous driving', 'computer vision', 'lidar',
        'radar', 'vehicle dynamics', 'calibration', 'testing'
    ]
}

# Experience Levels
EXPERIENCE_LEVELS = {
    'entry_level': ['entry level', 'junior', 'graduate', 'trainee', 'intern', 'associate', '0-2 years'],
    'mid_level': ['mid level', 'intermediate', 'experienced', 'professional', '2-5 years', '3-7 years'],
    'senior_level': ['senior', 'lead', 'principal', 'expert', '5+ years', '7+ years', '10+ years'],
    'executive': ['director', 'vp', 'cto', 'ceo', 'head of', 'chief', 'executive']
}

# Education Requirements
EDUCATION_REQUIREMENTS = {
    'degrees': [
        'bachelor', 'bachelors', 'b.s.', 'b.a.', 'b.tech', 'b.eng',
        'master', 'masters', 'm.s.', 'm.a.', 'm.tech', 'm.eng', 'mba',
        'phd', 'doctorate', 'doctoral', 'ph.d.'
    ],
    
    'fields': [
        'computer science', 'software engineering', 'information technology',
        'electrical engineering', 'mechanical engineering', 'mathematics',
        'statistics', 'physics', 'data science', 'information systems',
        'cybersecurity', 'artificial intelligence', 'machine learning'
    ],
    
    'certifications': [
        'aws certified', 'azure certified', 'google cloud certified',
        'cisco certified', 'microsoft certified', 'oracle certified',
        'comptia', 'cissp', 'cism', 'cisa', 'pmp', 'scrum master',
        'product owner', 'six sigma', 'itil', 'togaf'
    ]
}

# Job Role Categories
JOB_ROLES = {
    'software_development': [
        'software engineer', 'software developer', 'full stack developer',
        'frontend developer', 'backend developer', 'web developer',
        'mobile developer', 'application developer', 'systems developer'
    ],
    
    'data_roles': [
        'data scientist', 'data analyst', 'data engineer', 'machine learning engineer',
        'ai engineer', 'research scientist', 'quantitative analyst',
        'business intelligence analyst', 'data architect'
    ],
    
    'management_roles': [
        'engineering manager', 'technical lead', 'team lead', 'project manager',
        'product manager', 'program manager', 'development manager',
        'director of engineering', 'vp of engineering', 'cto'
    ],
    
    'devops_sre': [
        'devops engineer', 'site reliability engineer', 'platform engineer',
        'infrastructure engineer', 'cloud engineer', 'systems administrator',
        'network engineer', 'security engineer'
    ],
    
    'qa_testing': [
        'qa engineer', 'test engineer', 'automation engineer',
        'quality assurance analyst', 'software tester', 'test architect',
        'performance engineer', 'security tester'
    ],
    
    'design_ux': [
        'ux designer', 'ui designer', 'product designer', 'graphic designer',
        'interaction designer', 'user researcher', 'design lead',
        'creative director', 'visual designer'
    ]
}

# Company Types and Sizes
COMPANY_TYPES = {
    'startup': ['startup', 'early stage', 'seed stage', 'series a', 'growing company'],
    'enterprise': ['enterprise', 'fortune 500', 'large corporation', 'multinational'],
    'consulting': ['consulting', 'consultancy', 'professional services', 'advisory'],
    'agency': ['agency', 'digital agency', 'marketing agency', 'creative agency'],
    'nonprofit': ['nonprofit', 'non-profit', 'ngo', 'foundation', 'charity']
}

# Work Arrangements
WORK_ARRANGEMENTS = {
    'remote': ['remote', 'work from home', 'distributed', 'telecommute'],
    'hybrid': ['hybrid', 'flexible', 'part remote', 'mixed'],
    'onsite': ['onsite', 'in-person', 'office-based', 'on-premise']
}

def get_all_technical_skills():
    """Get all technical skills as a flat list"""
    all_skills = []
    for category, skills in TECHNICAL_SKILLS.items():
        all_skills.extend(skills)
    return all_skills

def get_all_soft_skills():
    """Get all soft skills as a flat list"""
    all_skills = []
    for category, skills in SOFT_SKILLS.items():
        all_skills.extend(skills)
    return all_skills

def get_skills_by_category(category):
    """Get skills for a specific category"""
    return TECHNICAL_SKILLS.get(category, []) + SOFT_SKILLS.get(category, [])

def get_industry_skills(industry):
    """Get skills for a specific industry"""
    return INDUSTRY_SKILLS.get(industry, [])

def categorize_skill(skill):
    """Categorize a skill into technical or soft skill category"""
    skill_lower = skill.lower()
    
    # Check technical skills
    for category, skills in TECHNICAL_SKILLS.items():
        if skill_lower in [s.lower() for s in skills]:
            return 'technical', category
    
    # Check soft skills
    for category, skills in SOFT_SKILLS.items():
        if skill_lower in [s.lower() for s in skills]:
            return 'soft', category
    
    return 'unknown', 'unknown'

def get_skill_synonyms():
    """Get common synonyms for skills"""
    return {
        'javascript': ['js', 'ecmascript', 'node.js', 'nodejs'],
        'machine learning': ['ml', 'artificial intelligence', 'ai'],
        'databases': ['db', 'data storage', 'persistence'],
        'user interface': ['ui', 'frontend', 'front-end'],
        'user experience': ['ux', 'usability', 'user-centered design'],
        'continuous integration': ['ci', 'build automation'],
        'continuous deployment': ['cd', 'deployment automation']
    }

def expand_skill_search(skill):
    """Expand skill search to include synonyms"""
    synonyms = get_skill_synonyms()
    skill_lower = skill.lower()
    
    expanded_skills = [skill_lower]
    
    # Add direct synonyms
    if skill_lower in synonyms:
        expanded_skills.extend(synonyms[skill_lower])
    
    # Add reverse synonyms
    for main_skill, synonym_list in synonyms.items():
        if skill_lower in [s.lower() for s in synonym_list]:
            expanded_skills.append(main_skill)
            expanded_skills.extend(synonym_list)
    
    return list(set(expanded_skills))

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import Job, Application, SavedJob
from django.contrib.auth.models import User


class StaticJob:
    def __init__(self, id, title, company, location, job_type, salary, description, requirements):
        self.id = id
        self.pk = id
        self.title = title
        self.company = company
        self.location = location
        self.job_type = job_type
        self.salary = salary
        self.description = description
        self.requirements = requirements
        self.posted_on = '2025-01-01'


STATIC_JOBS = [
    # FULL-TIME (40 jobs)
    StaticJob(1, 'Python Developer', 'TechSoft Solutions', 'Bangalore, India', 'Full-Time', '₹4,00,000 - ₹6,00,000', 'Build scalable web applications using Python and Django framework.', 'Python, Django, REST API, SQL, Git'),
    StaticJob(2, 'Full Stack Developer', 'TCS', 'Pune, India', 'Full-Time', '₹6,00,000 - ₹10,00,000', 'Work on both frontend and backend technologies for enterprise clients.', 'Django, Python, JavaScript, Bootstrap, MySQL, Git'),
    StaticJob(3, 'Django Backend Developer', 'Wipro', 'Hyderabad, India', 'Full-Time', '₹5,00,000 - ₹8,00,000', 'Develop and maintain Django-based web applications for large-scale systems.', 'Django, Python, PostgreSQL, REST API, Git'),
    StaticJob(4, 'Data Analyst', 'Accenture', 'Bangalore, India', 'Full-Time', '₹5,00,000 - ₹8,00,000', 'Analyze large datasets and provide actionable insights for business decisions.', 'Python, Pandas, NumPy, Excel, SQL, Power BI'),
    StaticJob(5, 'UI/UX Designer', 'Flipkart', 'Bangalore, India', 'Full-Time', '₹4,00,000 - ₹7,00,000', 'Design beautiful and intuitive user interfaces for e-commerce platform.', 'Figma, Adobe XD, HTML, CSS, User Research'),
    StaticJob(6, 'Machine Learning Engineer', 'Zoho', 'Chennai, India', 'Full-Time', '₹7,00,000 - ₹12,00,000', 'Build and deploy machine learning models for real-world applications.', 'Python, Scikit-learn, TensorFlow, SQL, Statistics'),
    StaticJob(7, 'React Developer', 'Swiggy', 'Bangalore, India', 'Full-Time', '₹5,00,000 - ₹9,00,000', 'Build fast and responsive frontend applications using React.js.', 'React.js, JavaScript, HTML, CSS, REST API'),
    StaticJob(8, 'Android Developer', 'Ola', 'Bangalore, India', 'Full-Time', '₹6,00,000 - ₹10,00,000', 'Develop and maintain Android applications for millions of users.', 'Java, Kotlin, Android Studio, REST API, Firebase'),
    StaticJob(9, 'Database Administrator', 'HCL', 'Noida, India', 'Full-Time', '₹4,50,000 - ₹7,00,000', 'Manage and optimize databases to ensure high performance and reliability.', 'MySQL, PostgreSQL, MongoDB, SQL, Backup & Recovery'),
    StaticJob(10, 'Cybersecurity Analyst', 'Tech Mahindra', 'Pune, India', 'Full-Time', '₹6,00,000 - ₹10,00,000', 'Protect company systems and networks from cyber threats.', 'Network Security, Ethical Hacking, Python, Firewalls, SIEM'),
    StaticJob(11, 'Java Developer', 'Infosys', 'Mysore, India', 'Full-Time', '₹4,00,000 - ₹7,00,000', 'Design and develop Java-based enterprise applications.', 'Java, Spring Boot, Hibernate, SQL, Maven'),
    StaticJob(12, 'Cloud Engineer', 'Microsoft', 'Hyderabad, India', 'Full-Time', '₹10,00,000 - ₹18,00,000', 'Design and manage cloud infrastructure on Azure platform.', 'Azure, Docker, Kubernetes, Linux, Terraform'),
    StaticJob(13, 'iOS Developer', 'Paytm', 'Noida, India', 'Full-Time', '₹7,00,000 - ₹12,00,000', 'Build and maintain iOS applications for payment and fintech services.', 'Swift, Xcode, REST API, Core Data, Firebase'),
    StaticJob(14, 'Data Engineer', 'Amazon', 'Bangalore, India', 'Full-Time', '₹12,00,000 - ₹20,00,000', 'Build data pipelines and manage large-scale data infrastructure.', 'Python, Spark, Hadoop, AWS, SQL, Airflow'),
    StaticJob(15, 'QA Engineer', 'Capgemini', 'Mumbai, India', 'Full-Time', '₹3,50,000 - ₹6,00,000', 'Test and ensure quality of web and mobile applications.', 'Manual Testing, Selenium, JIRA, SQL, Agile'),
    StaticJob(16, 'Business Analyst', 'Deloitte', 'Bangalore, India', 'Full-Time', '₹6,00,000 - ₹10,00,000', 'Bridge the gap between business needs and technical solutions.', 'Excel, SQL, Power BI, Communication, Agile'),
    StaticJob(17, 'Node.js Developer', 'Razorpay', 'Bangalore, India', 'Full-Time', '₹6,00,000 - ₹11,00,000', 'Build scalable backend services using Node.js and Express.', 'Node.js, Express, MongoDB, REST API, JavaScript'),
    StaticJob(18, 'Embedded Systems Engineer', 'Bosch', 'Coimbatore, India', 'Full-Time', '₹5,00,000 - ₹9,00,000', 'Develop firmware and embedded software for automotive systems.', 'C, C++, RTOS, Microcontrollers, CAN Protocol'),
    StaticJob(19, 'Network Engineer', 'Airtel', 'Delhi, India', 'Full-Time', '₹4,00,000 - ₹7,00,000', 'Configure and maintain network infrastructure for telecom operations.', 'Cisco, Networking, Linux, TCP/IP, Firewalls'),
    StaticJob(20, 'SAP Consultant', 'IBM', 'Pune, India', 'Full-Time', '₹8,00,000 - ₹14,00,000', 'Implement and customize SAP modules for enterprise clients.', 'SAP, ABAP, Business Analysis, ERP, SQL'),
    StaticJob(21, 'Angular Developer', 'Mindtree', 'Bangalore, India', 'Full-Time', '₹5,00,000 - ₹8,00,000', 'Develop enterprise web applications using Angular framework.', 'Angular, TypeScript, HTML, CSS, REST API'),
    StaticJob(22, 'Flutter Developer', 'PhonePe', 'Bangalore, India', 'Full-Time', '₹6,00,000 - ₹10,00,000', 'Build cross-platform mobile apps using Flutter for fintech services.', 'Flutter, Dart, Firebase, REST API, Android/iOS'),
    StaticJob(23, 'Blockchain Developer', 'Polygon', 'Remote', 'Full-Time', '₹15,00,000 - ₹25,00,000', 'Develop smart contracts and decentralized applications on blockchain.', 'Solidity, Ethereum, Web3.js, JavaScript, Python'),
    StaticJob(24, 'Product Manager', 'Meesho', 'Bangalore, India', 'Full-Time', '₹12,00,000 - ₹20,00,000', 'Define product roadmap and work with engineering teams to ship features.', 'Product Thinking, Agile, SQL, Communication, Figma'),
    StaticJob(25, 'Salesforce Developer', 'Cognizant', 'Chennai, India', 'Full-Time', '₹6,00,000 - ₹10,00,000', 'Develop and customize Salesforce CRM solutions for enterprise clients.', 'Salesforce, Apex, SOQL, Lightning, CRM'),
    StaticJob(26, 'Power BI Developer', 'Genpact', 'Hyderabad, India', 'Full-Time', '₹5,00,000 - ₹8,00,000', 'Build interactive dashboards and reports using Power BI for business insights.', 'Power BI, DAX, SQL, Excel, Data Modeling'),
    StaticJob(27, 'Scrum Master', 'Mphasis', 'Bangalore, India', 'Full-Time', '₹8,00,000 - ₹13,00,000', 'Facilitate agile ceremonies and remove blockers for development teams.', 'Agile, Scrum, JIRA, Communication, Leadership'),
    StaticJob(28, 'ETL Developer', 'Hexaware', 'Mumbai, India', 'Full-Time', '₹5,00,000 - ₹8,00,000', 'Design and develop ETL pipelines for data warehousing projects.', 'Informatica, SQL, Python, Data Warehouse, ETL'),
    StaticJob(29, 'Game Developer', 'Nazara Games', 'Mumbai, India', 'Full-Time', '₹5,00,000 - ₹9,00,000', 'Design and develop mobile and PC games using Unity engine.', 'Unity, C#, Game Design, 3D Modeling, Physics'),
    StaticJob(30, 'AR/VR Developer', 'Accenture', 'Pune, India', 'Full-Time', '₹8,00,000 - ₹14,00,000', 'Build immersive AR and VR experiences for enterprise clients.', 'Unity, Unreal Engine, C#, 3D Modeling, AR/VR SDKs'),
    StaticJob(31, 'RPA Developer', 'EY', 'Bangalore, India', 'Full-Time', '₹6,00,000 - ₹10,00,000', 'Automate business processes using RPA tools like UiPath and Automation Anywhere.', 'UiPath, Automation Anywhere, Python, RPA, Excel'),
    StaticJob(32, 'Technical Support Engineer', 'Freshworks', 'Chennai, India', 'Full-Time', '₹3,50,000 - ₹6,00,000', 'Provide technical support to enterprise customers using SaaS products.', 'Communication, SQL, Networking, Linux, CRM'),
    StaticJob(33, 'Site Reliability Engineer', 'Uber', 'Hyderabad, India', 'Full-Time', '₹15,00,000 - ₹25,00,000', 'Ensure reliability and scalability of Uber services worldwide.', 'Linux, Python, Kubernetes, Docker, Monitoring Tools'),
    StaticJob(34, 'NLP Engineer', 'Sarvam AI', 'Bangalore, India', 'Full-Time', '₹10,00,000 - ₹18,00,000', 'Build natural language processing models for Indian language applications.', 'Python, NLP, Transformers, PyTorch, Linguistics'),
    StaticJob(35, 'Computer Vision Engineer', 'Ather Energy', 'Bangalore, India', 'Full-Time', '₹8,00,000 - ₹14,00,000', 'Develop computer vision systems for smart electric vehicle features.', 'Python, OpenCV, TensorFlow, Deep Learning, C++'),
    StaticJob(36, 'Web Security Engineer', 'Zerodha', 'Bangalore, India', 'Full-Time', '₹10,00,000 - ₹16,00,000', 'Identify and fix security vulnerabilities in trading platform.', 'Penetration Testing, OWASP, Python, Burp Suite, Linux'),
    StaticJob(37, 'API Developer', 'CRED', 'Bangalore, India', 'Full-Time', '₹8,00,000 - ₹13,00,000', 'Design and build robust REST and GraphQL APIs for fintech platform.', 'Python, FastAPI, GraphQL, PostgreSQL, Docker'),
    StaticJob(38, 'Robotics Engineer', 'Addverb Technologies', 'Noida, India', 'Full-Time', '₹6,00,000 - ₹11,00,000', 'Design and program autonomous robots for warehouse automation.', 'ROS, Python, C++, Robotics, Computer Vision'),
    StaticJob(39, 'ERP Consultant', 'Oracle', 'Hyderabad, India', 'Full-Time', '₹9,00,000 - ₹15,00,000', 'Implement Oracle ERP solutions for large enterprise clients.', 'Oracle ERP, SQL, Business Analysis, PL/SQL, ERP'),
    StaticJob(40, 'Digital Marketing Manager', 'Nykaa', 'Mumbai, India', 'Full-Time', '₹6,00,000 - ₹10,00,000', 'Lead digital marketing campaigns across SEO, SEM, and social media.', 'SEO, Google Ads, Social Media, Analytics, Content Strategy'),

    # INTERNSHIP (20 jobs)
    StaticJob(41, 'Web Developer Intern', 'Digisnare Technologies', 'Gulbarga, India', 'Internship', '₹5,000/month', 'Work on real-world web development projects using Django and Python.', 'HTML, CSS, JavaScript, Basic Django'),
    StaticJob(42, 'Software Engineer Intern', 'Google', 'Hyderabad, India', 'Internship', '₹80,000/month', 'Work on real Google products and contribute to large-scale systems.', 'Data Structures, Algorithms, Python or Java'),
    StaticJob(43, 'Data Science Intern', 'Mu Sigma', 'Bangalore, India', 'Internship', '₹15,000/month', 'Assist data science team in building analytical models and reports.', 'Python, Pandas, Statistics, Excel, SQL'),
    StaticJob(44, 'UI/UX Design Intern', 'Myntra', 'Bangalore, India', 'Internship', '₹12,000/month', 'Create wireframes and prototypes for fashion e-commerce features.', 'Figma, Adobe XD, HTML, CSS, Creativity'),
    StaticJob(45, 'Android Development Intern', 'Zomato', 'Gurgaon, India', 'Internship', '₹20,000/month', 'Build features for the Zomato Android app used by millions.', 'Java, Android Studio, XML, REST API'),
    StaticJob(46, 'Machine Learning Intern', 'NVIDIA', 'Pune, India', 'Internship', '₹40,000/month', 'Research and implement deep learning models for computer vision.', 'Python, TensorFlow, NumPy, Linear Algebra'),
    StaticJob(47, 'Content Writing Intern', 'Times Internet', 'Remote', 'Internship', '₹8,000/month', 'Write engaging tech articles and blog posts for digital platforms.', 'Writing, Research, SEO, MS Word, Creativity'),
    StaticJob(48, 'Marketing Intern', 'Unacademy', 'Bangalore, India', 'Internship', '₹10,000/month', 'Assist marketing team with social media campaigns and analytics.', 'Social Media, Canva, Excel, Communication'),
    StaticJob(49, 'Cybersecurity Intern', 'KPMG', 'Mumbai, India', 'Internship', '₹25,000/month', 'Learn and assist in vulnerability assessments and security audits.', 'Networking, Linux, Ethical Hacking Basics, Python'),
    StaticJob(50, 'Cloud Computing Intern', 'AWS', 'Hyderabad, India', 'Internship', '₹50,000/month', 'Work with AWS services and help build cloud-native applications.', 'AWS, Linux, Python, Networking Basics'),
    StaticJob(51, 'React Intern', 'Razorpay', 'Bangalore, India', 'Internship', '₹25,000/month', 'Build UI components for payment dashboard using React.js.', 'React.js, JavaScript, HTML, CSS, Git'),
    StaticJob(52, 'Python Intern', 'Freshworks', 'Chennai, India', 'Internship', '₹18,000/month', 'Develop automation scripts and assist backend team.', 'Python, Django, SQL, Git, REST API'),
    StaticJob(53, 'HR Intern', 'Infosys BPM', 'Mysore, India', 'Internship', '₹8,000/month', 'Assist HR team in recruitment, onboarding and employee engagement.', 'Communication, MS Office, Excel, HR Basics'),
    StaticJob(54, 'Finance Intern', 'HDFC Bank', 'Mumbai, India', 'Internship', '₹12,000/month', 'Support finance team in preparing reports and financial analysis.', 'Excel, Accounting, Tally, Finance Basics, Communication'),
    StaticJob(55, 'Game Dev Intern', 'Nazara Games', 'Mumbai, India', 'Internship', '₹15,000/month', 'Assist in developing mobile game features and fixing bugs.', 'Unity, C#, Game Design Basics, Git'),
    StaticJob(56, 'Blockchain Intern', 'WazirX', 'Remote', 'Internship', '₹20,000/month', 'Learn and contribute to blockchain development for crypto exchange.', 'Solidity, JavaScript, Web3.js, Blockchain Basics'),
    StaticJob(57, 'IoT Intern', 'Bosch', 'Coimbatore, India', 'Internship', '₹15,000/month', 'Work on IoT sensor integration and data collection systems.', 'Arduino, Python, C, IoT Protocols, Electronics'),
    StaticJob(58, 'Testing Intern', 'Capgemini', 'Pune, India', 'Internship', '₹10,000/month', 'Assist QA team in manual and automated testing of web applications.', 'Manual Testing, Selenium Basics, JIRA, Excel'),
    StaticJob(59, 'Video Editing Intern', 'Unacademy', 'Bangalore, India', 'Internship', '₹8,000/month', 'Edit educational video content for online learning platform.', 'Premiere Pro, After Effects, Creativity, Storytelling'),
    StaticJob(60, 'Operations Intern', 'Delhivery', 'Delhi, India', 'Internship', '₹10,000/month', 'Support logistics operations team in tracking and reporting.', 'Excel, Communication, Logistics Basics, Attention to Detail'),

    # REMOTE (20 jobs)
    StaticJob(61, 'Frontend Developer', 'Startup', 'Remote', 'Remote', '₹3,50,000 - ₹5,00,000', 'Build responsive and modern UI for enterprise web applications.', 'HTML, CSS, JavaScript, Bootstrap, React basics'),
    StaticJob(62, 'DevOps Engineer', 'Amazon', 'Remote', 'Remote', '₹10,00,000 - ₹15,00,000', 'Manage cloud infrastructure, CI/CD pipelines and deployments.', 'AWS, Docker, Kubernetes, Linux, Jenkins, Git'),
    StaticJob(63, 'WordPress Developer', 'Freelance', 'Remote', 'Remote', '₹20,000 - ₹40,000/month', 'Design and develop WordPress websites for international clients.', 'WordPress, PHP, HTML, CSS, WooCommerce'),
    StaticJob(64, 'Technical Writer', 'Atlassian', 'Remote', 'Remote', '₹6,00,000 - ₹9,00,000', 'Create clear and concise technical documentation for software products.', 'Writing, Markdown, Git, Confluence, Communication'),
    StaticJob(65, 'Python Automation Engineer', 'Testlio', 'Remote', 'Remote', '₹7,00,000 - ₹11,00,000', 'Automate testing workflows using Python scripts and frameworks.', 'Python, Selenium, Pytest, REST API, Git'),
    StaticJob(66, 'Shopify Developer', 'Freelance', 'Remote', 'Remote', '₹25,000 - ₹50,000/month', 'Build and customize Shopify stores for e-commerce businesses worldwide.', 'Shopify, Liquid, HTML, CSS, JavaScript'),
    StaticJob(67, 'Social Media Manager', 'Startup', 'Remote', 'Remote', '₹3,00,000 - ₹5,00,000', 'Manage and grow social media presence across multiple platforms.', 'Social Media, Canva, Analytics, Content Creation'),
    StaticJob(68, 'Graphic Designer', 'Agency', 'Remote', 'Remote', '₹3,00,000 - ₹6,00,000', 'Create stunning visual designs for digital and print media.', 'Photoshop, Illustrator, Canva, Creativity, Branding'),
    StaticJob(69, 'Virtual Assistant', 'International Client', 'Remote', 'Remote', '₹15,000 - ₹30,000/month', 'Provide administrative and technical support to international clients.', 'Communication, MS Office, Email, Organization'),
    StaticJob(70, 'Online Tutor - Programming', 'Vedantu', 'Remote', 'Remote', '₹20,000 - ₹40,000/month', 'Teach programming concepts to students from Class 8 to college level.', 'Python, Java, C++, Teaching, Communication'),
    StaticJob(71, 'Django Developer', 'US Startup', 'Remote', 'Remote', '₹8,00,000 - ₹14,00,000', 'Build and maintain Django REST APIs for SaaS platform.', 'Django, Python, REST API, PostgreSQL, Docker'),
    StaticJob(72, 'SEO Specialist', 'Digital Agency', 'Remote', 'Remote', '₹3,00,000 - ₹5,00,000', 'Optimize websites for search engines and improve organic traffic.', 'SEO, Google Analytics, WordPress, Content Writing, Ahrefs'),
    StaticJob(73, 'Data Entry Specialist', 'BPO', 'Remote', 'Remote', '₹12,000 - ₹18,000/month', 'Accurately enter and manage large volumes of data for clients.', 'MS Excel, Typing Speed, Attention to Detail, Internet'),
    StaticJob(74, 'Customer Support Lead', 'E-Commerce', 'Remote', 'Remote', '₹3,00,000 - ₹5,00,000', 'Lead customer support team and handle escalations via chat and email.', 'Communication, CRM, Leadership, Problem Solving'),
    StaticJob(75, 'React Native Developer', 'Fintech Startup', 'Remote', 'Remote', '₹7,00,000 - ₹12,00,000', 'Build cross-platform mobile apps for financial services.', 'React Native, JavaScript, REST API, Firebase, Git'),
    StaticJob(76, 'Email Marketing Specialist', 'Agency', 'Remote', 'Remote', '₹3,00,000 - ₹5,00,000', 'Design and execute email marketing campaigns for B2B clients.', 'Mailchimp, HTML, Copywriting, Analytics, CRM'),
    StaticJob(77, 'Product Designer', 'SaaS Startup', 'Remote', 'Remote', '₹6,00,000 - ₹10,00,000', 'Design end-to-end product experiences from wireframe to final UI.', 'Figma, UX Research, Prototyping, Design Systems'),
    StaticJob(78, 'Backend Developer - Go', 'Fintech', 'Remote', 'Remote', '₹10,00,000 - ₹18,00,000', 'Build high-performance backend microservices using Go.', 'Go, Microservices, Docker, Kubernetes, PostgreSQL'),
    StaticJob(79, 'Content Strategist', 'Ed-Tech', 'Remote', 'Remote', '₹4,00,000 - ₹7,00,000', 'Plan and execute content strategy for online education platform.', 'Content Writing, SEO, Social Media, Analytics, Research'),
    StaticJob(80, 'AI Prompt Engineer', 'AI Startup', 'Remote', 'Remote', '₹6,00,000 - ₹10,00,000', 'Design and optimize prompts for large language model applications.', 'Python, NLP, LLMs, Communication, Analytical Thinking'),

    # PART-TIME (20 jobs)
    StaticJob(81, 'Part-Time Web Designer', 'Local Agency', 'Gulbarga, India', 'Part-Time', '₹15,000/month', 'Design websites for local businesses on a part-time basis.', 'HTML, CSS, JavaScript, Figma, WordPress'),
    StaticJob(82, 'Freelance Python Developer', 'Self-Employed', 'Remote', 'Part-Time', '₹20,000 - ₹35,000/month', 'Develop Python scripts and automation tools for various clients.', 'Python, Django, Flask, REST API, SQL'),
    StaticJob(83, 'Part-Time Data Entry Operator', 'BPO Company', 'Hyderabad, India', 'Part-Time', '₹8,000 - ₹12,000/month', 'Accurately enter and manage data in company databases.', 'MS Excel, Typing Speed, Attention to Detail'),
    StaticJob(84, 'Weekend Coding Instructor', 'Coding Academy', 'Bangalore, India', 'Part-Time', '₹500 - ₹1000/hour', 'Teach coding to kids and beginners on weekends.', 'Python, JavaScript, Teaching, Patience, Communication'),
    StaticJob(85, 'Part-Time SEO Specialist', 'Digital Agency', 'Remote', 'Part-Time', '₹12,000 - ₹20,000/month', 'Optimize website content and structure for better search engine rankings.', 'SEO, Google Analytics, WordPress, Content Writing'),
    StaticJob(86, 'Part-Time Accountant', 'CA Firm', 'Gulbarga, India', 'Part-Time', '₹10,000 - ₹15,000/month', 'Assist with bookkeeping, billing and tax filing for small businesses.', 'Tally, MS Excel, GST, Accounting Basics'),
    StaticJob(87, 'Part-Time Customer Support', 'E-Commerce Startup', 'Remote', 'Part-Time', '₹10,000 - ₹15,000/month', 'Handle customer queries and complaints via chat and email.', 'Communication, MS Office, CRM Tools, Patience'),
    StaticJob(88, 'Photography Assistant', 'Studio', 'Gulbarga, India', 'Part-Time', '₹8,000 - ₹12,000/month', 'Assist photographer during shoots and manage photo editing.', 'Photography, Lightroom, Photoshop, Creativity'),
    StaticJob(89, 'Part-Time Graphic Designer', 'Print Shop', 'Gulbarga, India', 'Part-Time', '₹10,000 - ₹18,000/month', 'Design banners, brochures and marketing materials for clients.', 'Photoshop, Illustrator, CorelDraw, Creativity'),
    StaticJob(90, 'Tiffin Service Manager', 'Home Business', 'Gulbarga, India', 'Part-Time', '₹8,000 - ₹15,000/month', 'Manage orders, delivery and customer relations for home tiffin service.', 'Communication, MS Excel, Time Management'),
    StaticJob(91, 'Part-Time Yoga Instructor', 'Wellness Studio', 'Bangalore, India', 'Part-Time', '₹15,000 - ₹25,000/month', 'Conduct yoga and wellness classes on weekday mornings.', 'Yoga Certification, Communication, Fitness, Patience'),
    StaticJob(92, 'Tuition Teacher - Maths', 'Home Tuition', 'Gulbarga, India', 'Part-Time', '₹8,000 - ₹15,000/month', 'Teach Mathematics to school students from Class 8 to 12.', 'Mathematics, Teaching, Patience, Communication'),
    StaticJob(93, 'Part-Time Video Editor', 'YouTube Channel', 'Remote', 'Part-Time', '₹10,000 - ₹20,000/month', 'Edit and produce video content for a growing YouTube channel.', 'Premiere Pro, After Effects, Creativity, Storytelling'),
    StaticJob(94, 'Freelance Translator', 'Language Agency', 'Remote', 'Part-Time', '₹500 - ₹800/page', 'Translate documents between English, Kannada and Hindi.', 'English, Kannada, Hindi, Attention to Detail, Writing'),
    StaticJob(95, 'Event Coordinator', 'Event Management', 'Gulbarga, India', 'Part-Time', '₹10,000 - ₹20,000/month', 'Coordinate and manage local events, weddings and corporate functions.', 'Communication, Organization, MS Office, Leadership'),
    StaticJob(96, 'Part-Time Social Media Handler', 'Local Business', 'Remote', 'Part-Time', '₹8,000 - ₹12,000/month', 'Manage Instagram and Facebook pages for local businesses.', 'Social Media, Canva, Content Writing, Photography'),
    StaticJob(97, 'Freelance Logo Designer', 'Self-Employed', 'Remote', 'Part-Time', '₹2,000 - ₹5,000/logo', 'Create professional logos and brand identity for startups.', 'Illustrator, Photoshop, Canva, Creativity, Branding'),
    StaticJob(98, 'Part-Time Delivery Executive', 'Dunzo', 'Gulbarga, India', 'Part-Time', '₹10,000 - ₹18,000/month', 'Deliver orders to customers within the city on a flexible schedule.', 'Driving License, Smartphone, Navigation, Punctuality'),
    StaticJob(99, 'Home Baker & Sales', 'Self-Employed', 'Gulbarga, India', 'Part-Time', '₹15,000 - ₹30,000/month', 'Bake and sell homemade cakes, cookies and snacks via social media.', 'Baking, Social Media, Communication, Packaging'),
    StaticJob(100, 'Part-Time Research Assistant', 'Sharanabasva University', 'Gulbarga, India', 'Part-Time', '₹8,000 - ₹12,000/month', 'Assist professors in research work, data collection and report writing.', 'Research, MS Word, Excel, Writing, Analytical Thinking'),
]


def home(request):
    if not request.user.is_authenticated:
        return redirect('login')
    db_jobs = list(Job.objects.all().order_by('-posted_on'))
    query = request.GET.get('q', '')
    job_type = request.GET.get('type', '')
    jobs = db_jobs if db_jobs else STATIC_JOBS
    if query:
        jobs = [j for j in jobs if query.lower() in j.title.lower() or query.lower() in j.company.lower()]
    if job_type:
        jobs = [j for j in jobs if j.job_type == job_type]
    # get saved job ids for current user
    saved_ids = list(SavedJob.objects.filter(user=request.user).values_list('job_id', flat=True))
    return render(request, 'jobs/home.html', {'jobs': jobs, 'query': query, 'job_type': job_type, 'saved_ids': saved_ids})


def job_detail(request, pk):
    try:
        job = Job.objects.get(pk=pk)
    except Job.DoesNotExist:
        job = next((j for j in STATIC_JOBS if j.id == pk), None)
        if not job:
            from django.http import Http404
            raise Http404
    saved = SavedJob.objects.filter(user=request.user, job_id=pk).exists() if request.user.is_authenticated else False
    return render(request, 'jobs/job_detail.html', {'job': job, 'saved': saved})


@login_required
def apply(request, pk):
    try:
        job = Job.objects.get(pk=pk)
        is_static = False
    except Job.DoesNotExist:
        job = next((j for j in STATIC_JOBS if j.id == pk), None)
        is_static = True
        if not job:
            from django.http import Http404
            raise Http404
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        cover_letter = request.POST.get('cover_letter')
        resume = request.FILES.get('resume')
        if is_static:
            # For static jobs, create a real Job entry in DB first so we can link the application
            db_job, _ = Job.objects.get_or_create(
                id=job.id,
                defaults={
                    'title': job.title,
                    'company': job.company,
                    'location': job.location,
                    'job_type': job.job_type,
                    'salary': job.salary,
                    'description': job.description,
                    'requirements': job.requirements,
                }
            )
            Application.objects.create(
                job=db_job, applicant=request.user,
                name=name, email=email, phone=phone,
                cover_letter=cover_letter, resume=resume,
            )
        else:
            Application.objects.create(
                job=job, applicant=request.user,
                name=name, email=email, phone=phone,
                cover_letter=cover_letter, resume=resume,
            )
        # Send confirmation email
        try:
            send_mail(
                subject=f'Application Received - {job.title} at {job.company}',
                message=f'Hi {name},\n\nYour application for "{job.title}" at {job.company} has been received successfully!\n\nWe will review your application and get back to you soon.\n\nBest regards,\nJobPortal Team',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=True,
            )
        except Exception:
            pass
        return redirect('apply_success')
    return render(request, 'jobs/apply.html', {'job': job})


def apply_success(request):
    return render(request, 'jobs/success.html')


@login_required
def save_job(request, pk):
    job = next((j for j in STATIC_JOBS if j.id == pk), None)
    if not job:
        try:
            job = Job.objects.get(pk=pk)
        except Job.DoesNotExist:
            from django.http import Http404
            raise Http404
    SavedJob.objects.get_or_create(
        user=request.user, job_id=pk,
        defaults={
            'job_title': job.title, 'company': job.company,
            'location': job.location, 'job_type': job.job_type,
            'salary': job.salary,
        }
    )
    messages.success(request, f'"{job.title}" saved to bookmarks!')
    return redirect(request.META.get('HTTP_REFERER', '/'))


@login_required
def unsave_job(request, pk):
    SavedJob.objects.filter(user=request.user, job_id=pk).delete()
    messages.info(request, 'Job removed from bookmarks.')
    return redirect(request.META.get('HTTP_REFERER', '/'))


@login_required
def saved_jobs(request):
    saved = SavedJob.objects.filter(user=request.user).order_by('-saved_on')
    return render(request, 'jobs/saved_jobs.html', {'saved_jobs': saved})


@login_required
def my_applications(request):
    applications = Application.objects.filter(applicant=request.user).order_by('-applied_on')
    return render(request, 'jobs/my_applications.html', {'applications': applications})


@login_required
def profile(request):
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name', '')
        user.last_name = request.POST.get('last_name', '')
        user.email = request.POST.get('email', '')
        user.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')
    applications = Application.objects.filter(applicant=request.user).count()
    saved = SavedJob.objects.filter(user=request.user).count()
    return render(request, 'jobs/profile.html', {
        'applications_count': applications,
        'saved_count': saved,
    })


@login_required
def notifications(request):
    applications = Application.objects.filter(applicant=request.user).order_by('-applied_on')
    return render(request, 'jobs/notifications.html', {'applications': applications})


@login_required
def employer_dashboard(request):
    jobs = Job.objects.filter(posted_by=request.user).order_by('-posted_on')
    return render(request, 'jobs/employer_dashboard.html', {'jobs': jobs})


@login_required
def post_job(request):
    if request.method == 'POST':
        Job.objects.create(
            title=request.POST['title'],
            company=request.POST['company'],
            location=request.POST['location'],
            job_type=request.POST['job_type'],
            salary=request.POST.get('salary', ''),
            description=request.POST['description'],
            requirements=request.POST['requirements'],
            posted_by=request.user,
        )
        messages.success(request, 'Job posted successfully!')
        return redirect('employer_dashboard')
    return render(request, 'jobs/post_job.html')


@login_required
def job_applications(request, pk):
    job = get_object_or_404(Job, pk=pk, posted_by=request.user)
    applications = job.applications.all().order_by('-applied_on')
    return render(request, 'jobs/job_applications.html', {'job': job, 'applications': applications})


@login_required
def update_status(request, pk):
    application = get_object_or_404(Application, pk=pk)
    if request.method == 'POST':
        application.status = request.POST['status']
        application.save()
        messages.success(request, f'Status updated to {application.status}')
    return redirect(request.META.get('HTTP_REFERER', '/'))


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, f"Welcome back, {form.get_user().username}!")
            return redirect(request.POST.get('next') or 'home')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'jobs/login.html', {'form': form, 'next': request.GET.get('next', '')})


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = UserCreationForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Account created! Welcome, {user.username}!")
            return redirect('home')
    return render(request, 'jobs/register.html', {'form': form})
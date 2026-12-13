# Site content. Edit text here; run build.py to regenerate every page.

SITE = {
    "name": "Vishal Sudhan",
    "role": "AI-first digital transformation consultant",
    "city": "Doha, Qatar",
    "phone": "+974 7121 1903",
    "phone_wa": "97471211903",
    "email": "connect@vishalsudhan.com",
    # Final website address (used for Google, sitemaps and AI search). Change when the domain is confirmed.
    "url": "https://vishalsudhan.com",
    "linkedin": "https://www.linkedin.com/in/vishalsudhan/",
    "calendly": "https://calendly.com/vishalsudhan",
    "ga_id": "G-Z5QGTLED85",
}

# Search-friendly names for service pages (used in page titles)
SEO_NAMES = {
    "websites": "Website Development & Implementation",
    "mobile-apps": "Mobile App Development & Implementation",
    "e-commerce": "E-Commerce Development & Implementation",
    "seo": "SEO Strategy & Consulting",
    "aeo": "AEO Strategy (Answer Engine Optimisation)",
    "geo": "GEO Strategy (Generative Engine Optimisation)",
    "ai-agents": "AI Calling & WhatsApp Agents",
    "bi-dashboards": "BI Dashboards & Reporting",
}

# Level 1 > Level 2 > Level 3 (detail pages)
SKILLS = ["Digital Transformation", "Tech Advisory", "Business Analysis", "Scope Phasing", "Project Planning", "System Audits", "Process Optimization", "AI Automation", "Search Strategy"]

_OLD_EXPERTISE = [
  {"slug": "systems-audits", "title": "Systems & Audits",
   "tagline": "Know exactly where your business, systems and software stand before you spend on anything new.",
   "steps": ["Discovery workshops with your team", "Review of systems, data and processes", "Findings scored by impact and effort", "A prioritised roadmap you own"],
   "groups": [
     {"title": "Business Analysis & System Study", "items": [
       {"slug": "system-study", "title": "System Study",
        "tagline": "A clear map of how your business really runs today: people, processes, systems and data.",
        "intro": "Before automating or replacing anything, you need an honest picture of the current state. I document how work flows across teams and tools, and where it breaks.",
        "signs": ["Nobody can explain the full process end to end", "Data is re-typed between systems", "You are about to buy new software and are not sure what it must do"],
        "get": ["Current-state process maps", "System and integration inventory", "Pain points ranked by business impact", "Recommendations report and presentation"]},
       {"slug": "process-optimization", "title": "Process Improvement",
        "tagline": "Remove the steps, approvals and hand-offs that slow your team down.",
        "intro": "Most delays come from process, not people. I redesign workflows so work moves faster with fewer errors, and make them ready for automation.",
        "signs": ["Approvals take days instead of hours", "Customers wait because of internal hand-offs", "The same mistakes repeat every month"],
        "get": ["Future-state process designs", "Quick wins you can apply immediately", "Automation candidates identified", "KPIs to track the improvement"]},
       {"slug": "gap-analysis", "title": "Gap Analysis",
        "tagline": "See the distance between where your business is and where it needs to be.",
        "intro": "I compare your current capabilities with your goals, your competitors and good practice in your industry, then show what must change to close the gap.",
        "signs": ["Competitors are moving faster online", "Growth plans depend on systems you do not have", "Leadership disagrees on priorities"],
        "get": ["Capability assessment", "Gap matrix across people, process and technology", "Investment priorities", "Phased action plan"]},
       {"slug": "rfp-advisory", "title": "RFP Advisory",
        "tagline": "Write the right requirements and choose the right vendor the first time.",
        "intro": "A weak RFP leads to the wrong vendor and a costly project. I help you define requirements, run the selection and evaluate proposals objectively.",
        "signs": ["You are buying an ERP, CRM, app or website", "Vendor quotes vary wildly", "You are unsure how to compare proposals"],
        "get": ["Requirements document and RFP", "Vendor shortlist", "Scoring model and proposal evaluation", "Contract and scope review"]},
     ]},
     {"title": "Software & Platform Audits", "items": [
       {"slug": "software-audits", "title": "Software Audits",
        "tagline": "An independent check of the software your business depends on.",
        "intro": "I review functionality, usability, performance, security basics and vendor dependence, so you know whether to keep, fix or replace.",
        "signs": ["Staff work around the software instead of with it", "Vendor support is slow or costly", "You are unsure what you actually own"],
        "get": ["Functional and usability review", "Risk and dependency assessment", "Keep, fix or replace recommendation", "Cost-of-ownership view"]},
       {"slug": "e-commerce-audits", "title": "E-Commerce Audits",
        "tagline": "Find out why visitors browse but do not buy.",
        "intro": "I review your store from first visit to repeat order: product pages, checkout, payments, speed, search visibility and tracking.",
        "signs": ["Traffic is steady but sales are flat", "High cart abandonment", "Marketing spend is not converting"],
        "get": ["Conversion funnel review", "Checkout and payment review", "Speed and SEO checks", "Prioritised fix list"]},
       {"slug": "web-audits", "title": "Website Audits",
        "tagline": "Make your website work as your best salesperson.",
        "intro": "A full review of user experience, content, speed, mobile behaviour, search and AI-search visibility, and lead capture.",
        "signs": ["The site looks dated or is hard to update", "Few enquiries come from the website", "You do not appear in Google or AI answers"],
        "get": ["UX and content review", "Performance and mobile checks", "SEO, AEO and GEO findings", "Redesign or improvement roadmap"]},
       {"slug": "app-audits", "title": "Mobile App Audits",
        "tagline": "Understand why users install, struggle and leave.",
        "intro": "I review your mobile app's journeys, ratings, stability signals, onboarding and store presence, and benchmark it against competitors.",
        "signs": ["Low ratings or poor reviews", "Users drop off after onboarding", "The app costs more than it returns"],
        "get": ["Journey and usability review", "Store listing and review analysis", "Competitor benchmark", "Improvement roadmap"]},
       {"slug": "legacy-audits", "title": "Legacy Audits",
        "tagline": "Decide what to do with old systems safely.",
        "intro": "Legacy systems often hold critical data and knowledge. I assess risk, integration options and migration paths so modernisation does not break the business.",
        "signs": ["Only one person understands the system", "It cannot connect to newer tools", "Vendor support has ended"],
        "get": ["Risk and dependency report", "Data and integration review", "Modernise, wrap or replace options", "Migration plan outline"]},
     ]},
   ]},
  {"slug": "automation-data", "title": "Automation & Data",
   "tagline": "Put AI and automation to work on real business problems, and see the results in your numbers.",
   "steps": ["Find the highest-value use cases", "Pilot quickly on one process", "Measure hours, response times and revenue", "Scale what works"],
   "groups": [
     {"title": "AI & Business Automation", "items": [
       {"slug": "ai-implementation", "title": "AI Implementation",
        "tagline": "Turn an AI plan into working tools, integrated with your systems and adopted by your team.",
        "intro": "I identify where AI can save time or grow revenue in your business, what it will cost, and how to adopt it safely with your team.",
        "signs": ["Leadership wants an AI plan", "Teams are experimenting without direction", "You worry about data privacy and risk"],
        "get": ["AI opportunity assessment", "Prioritised use-case roadmap", "Tool and vendor recommendations", "Governance and data guidelines"]},
       {"slug": "business-process-automation", "title": "Business Process Automation",
        "tagline": "Let software handle the repetitive work between your tools.",
        "intro": "I automate hand-offs between WhatsApp, email, forms, spreadsheets, CRM and accounting, so data moves once and correctly.",
        "signs": ["Staff copy data between systems", "Follow-ups are missed", "Reports take days to compile"],
        "get": ["Automated workflows and integrations", "Error handling and alerts", "Documentation and training", "Time-saved tracking"]},
       {"slug": "ai-agents", "title": "AI Calling & WhatsApp Agents",
        "tagline": "AI agents that answer calls and messages around the clock, in English and Arabic.",
        "intro": "Voice and WhatsApp agents that handle enquiries, bookings, quotes and follow-ups in your tone, and hand over to your team with full context.",
        "signs": ["Calls go unanswered after hours", "Staff answer the same questions all day", "Leads wait too long for a reply"],
        "get": ["Agent design, script and knowledge base", "Phone and WhatsApp deployment", "CRM and booking integration", "Monthly performance review"]},
     ]},
     {"title": "Business Intelligence & Data", "items": [
       {"slug": "bi-dashboards", "title": "BI Dashboards",
        "tagline": "One live view of sales, operations and customers.",
        "intro": "I connect your data sources and build dashboards managers actually use, with the few numbers that drive decisions.",
        "signs": ["Reports are built by hand in Excel", "Different teams quote different numbers", "Managers cannot see performance in real time"],
        "get": ["KPI definition workshop", "Connected data sources", "Live dashboards for each role", "Training and handover"]},
       {"slug": "data-strategy", "title": "Data Strategy",
        "tagline": "Treat your data as an asset, ready for reporting and AI.",
        "intro": "I define what data you need, where it lives, who owns it and how it should be governed, so reporting and AI projects rest on solid ground.",
        "signs": ["Data is scattered across tools", "Quality issues block reporting", "AI projects stall on data"],
        "get": ["Data inventory and quality review", "Target data architecture", "Governance and ownership model", "Roadmap for reporting and AI"]},
     ]},
   ]},
  {"slug": "platforms-growth", "title": "Platforms & Growth",
   "tagline": "Choose, implement and grow the platforms that run and sell for your business.",
   "steps": ["Define requirements and success measures", "Select or design the right platform", "Deliver in phases with your team", "Optimise for growth after launch"],
   "groups": [
     {"title": "Enterprise & Digital Platforms", "items": [
       {"slug": "erp-implementation", "title": "ERP Implementation",
        "tagline": "An ERP your team adopts, delivered without the usual chaos.",
        "intro": "From requirements and vendor selection to configuration, data migration and training, I lead ERP projects with business outcomes first.",
        "signs": ["Finance and operations run on spreadsheets", "Inventory and accounts never match", "A previous ERP project failed"],
        "get": ["Requirements and vendor selection", "Implementation oversight", "Data migration plan", "Training and adoption support"]},
       {"slug": "crm-implementation", "title": "CRM Implementation",
        "tagline": "Every lead, customer and conversation in one place.",
        "intro": "I design and implement CRM around your sales process, connected to WhatsApp, email, your website and your AI agents.",
        "signs": ["Leads live in phones and notebooks", "No view of the sales pipeline", "Follow-ups depend on memory"],
        "get": ["Sales process design", "CRM setup and integrations", "Pipeline and activity dashboards", "Team training"]},
       {"slug": "e-commerce", "title": "E-Commerce Implementation",
        "tagline": "Online stores planned, delivered and launched to sell in the GCC.",
        "intro": "I define what your store must do, choose the right platform and delivery team, and oversee the build through to launch: local payments, delivery integrations, Arabic and English content, and the analytics to grow.",
        "signs": ["You are launching online sales", "Your current store is slow or hard to manage", "You need marketplace, payment or delivery integrations"],
        "get": ["Requirements and platform selection", "Delivery team selection and project oversight", "Payment and delivery integrations", "Launch and growth plan"]},
       {"slug": "mobile-apps", "title": "Mobile App Implementation",
        "tagline": "Apps your customers keep on their home screen, delivered without the usual risk.",
        "intro": "From loyalty and booking apps to field-team tools, I define the product, select the right development team, oversee the iOS and Android build and plan the launch.",
        "signs": ["Customers ask for an app", "Repeat business needs a loyalty channel", "Field teams work on paper"],
        "get": ["Product definition and UX direction", "Development team selection and oversight", "App store launch", "Analytics and product roadmap"]},
       {"slug": "websites", "title": "Website Implementation",
        "tagline": "Fast websites that generate enquiries, delivered on time.",
        "intro": "I define what your website must do, choose the right platform and team, oversee the build and make sure it launches on time: bilingual-ready, easy for your team to update, connected to WhatsApp and CRM, and built for search and AI answers.",
        "signs": ["Your site is outdated", "Few leads come from the website", "Updating content needs a developer"],
        "get": ["Requirements, content and UX direction", "Platform and team selection", "Build oversight and quality checks", "SEO-ready launch with lead capture"]},
     ]},
     {"title": "Search & AI Visibility", "items": [
       {"slug": "seo", "title": "SEO Strategy",
        "tagline": "A search strategy that gets you found on Google by the customers who buy.",
        "intro": "Technical fixes, content and local search work that bring qualified visitors, measured by enquiries, not just rankings.",
        "signs": ["Competitors outrank you", "Your Google Business Profile is neglected", "Organic traffic is flat"],
        "get": ["Technical SEO audit and priorities", "Keyword and content strategy", "Local SEO and Google Business Profile plan", "Measurement and monthly reporting"]},
       {"slug": "aeo", "title": "AEO Strategy",
        "tagline": "An answer engine optimisation strategy: become the answer, not just a link.",
        "intro": "Structure your content so search engines and voice assistants can quote it directly for the questions your customers ask.",
        "signs": ["Featured answers go to competitors", "Your FAQs are thin or missing", "Content is not structured"],
        "get": ["Question research", "FAQ and answer content", "Structured data markup", "Answer visibility tracking"]},
       {"slug": "geo", "title": "GEO Strategy",
        "tagline": "A generative engine optimisation strategy to get recommended by ChatGPT, Gemini and other AI assistants.",
        "intro": "More buyers ask AI assistants for recommendations. I make sure your business is described accurately and appears in those answers.",
        "signs": ["AI assistants do not mention you", "They describe your business incorrectly", "Your category is getting crowded"],
        "get": ["AI visibility audit", "Entity and content improvements", "Citation and reputation building", "Ongoing AI answer monitoring"]},
     ]},
   ]},
]

FAQ = [
  ("Do you work only in Qatar?", "No. I am based in Doha and work with clients across Qatar and the GCC, Europe, the US, Canada, Australia and Asia. Most work runs remotely, with calls scheduled around your time zone and on-site workshops where they help. My delivery partner, WebCastle, serves clients in more than 20 countries."),
  ("Who delivers the build work?", "My usual delivery partner is WebCastle, where I am Director for Qatar and the GCC, so you get an experienced engineering team with me as your single point of contact. If you already have a vendor, or another team is a better fit for your project, I am happy to work with them instead. My recommendation is always based on what is right for your business."),
  ("Can your AI agents speak Arabic?", "Yes. Voice and WhatsApp agents can work in Arabic and English, and switch based on the customer."),
  ("How do engagements usually start?", "With a short call, then a fixed-scope audit or system study. That gives you a clear plan before any larger investment."),
  ("What is a Fractional AI Consultant?", "A senior AI and digital lead who works inside your business for 90 days to plan, build and roll out AI and automation, without the cost of a full-time executive."),
]

INSIGHTS = [
  ("AI agents", "What an AI calling agent can and cannot do for a GCC business"),
  ("Audits", "Seven signs your website is costing you leads"),
  ("Strategy", "How to write an ERP RFP that vendors cannot misread"),
  ("Search", "GEO explained: getting your business into AI answers"),
  ("Data", "The five numbers every SME owner should see each morning"),
  ("Automation", "WhatsApp automation: where to start and what to avoid"),
]

# Related services for internal linking (cross-category). Each service links to these four.
RELATED = {
    "process-optimization": ["business-process-automation", "ai-implementation", "system-study"],
    "project-planning": ["rfp-advisory", "erp-implementation", "websites"],
    "system-study": ["process-optimization", "gap-analysis", "business-process-automation", "erp-implementation"],
    "gap-analysis": ["system-study", "rfp-advisory", "ai-implementation", "data-strategy"],
    "rfp-advisory": ["gap-analysis", "erp-implementation", "crm-implementation", "software-audits"],
    "software-audits": ["legacy-audits", "app-audits", "e-commerce-audits", "rfp-advisory"],
    "e-commerce-audits": ["e-commerce", "web-audits", "seo", "bi-dashboards"],
    "web-audits": ["websites", "seo", "e-commerce-audits", "geo"],
    "app-audits": ["mobile-apps", "software-audits", "web-audits", "bi-dashboards"],
    "legacy-audits": ["software-audits", "data-strategy", "erp-implementation", "system-study"],
    "ai-implementation": ["ai-agents", "business-process-automation", "data-strategy", "gap-analysis"],
    "business-process-automation": ["ai-agents", "process-optimization", "crm-implementation", "bi-dashboards"],
    "ai-agents": ["business-process-automation", "crm-implementation", "ai-implementation", "websites"],
    "bi-dashboards": ["data-strategy", "erp-implementation", "crm-implementation", "business-process-automation"],
    "data-strategy": ["bi-dashboards", "ai-implementation", "legacy-audits", "system-study"],
    "erp-implementation": ["rfp-advisory", "system-study", "bi-dashboards", "legacy-audits"],
    "crm-implementation": ["ai-agents", "business-process-automation", "bi-dashboards", "websites"],
    "e-commerce": ["e-commerce-audits", "seo", "mobile-apps", "business-process-automation"],
    "mobile-apps": ["app-audits", "websites", "e-commerce", "crm-implementation"],
    "websites": ["web-audits", "seo", "geo", "ai-agents"],
    "seo": ["aeo", "geo", "web-audits", "websites"],
    "aeo": ["seo", "geo", "websites", "web-audits"],
    "geo": ["seo", "aeo", "web-audits", "ai-implementation"],
}

# Testimonials. Replace the samples with real client words before launch.
# photo: file in assets/testimonials/ (square, at least 200px) or "" to show initials
# audio: file in assets/testimonials/ (.mp3) or "" for a written-only testimonial
# sample: True shows a "Sample" label and keeps the card off the homepage
TESTIMONIALS = [
    {"name": "Arianit Kastrati", "role": "Project Development Manager", "company": "PRO-DON CM",
     "quote": "I met Vishal few months back for a software idea I had and needed to be developed, and Vishal and his team were very professional and eager to help me finalize the idea and come up with a solution. Vishal is a great team player and forward thinking professional. Can't wait to finalize the software with him and WebCastle team!",
     "photo": "arianit-kastrati.jpg", "audio": ""},
    {"name": "Mr. Shihab", "role": "Co-Founder", "company": "Difit Lifestyle", "quote": "The WebCastle team, especially Mr. Vishal, has done an amazing job. What we appreciate most is their understanding of project requirements, their ability to identify risks, provide effective strategies, and accommodate our ideas and interests throughout the development process. We are extremely happy with their services and the work delivered for the Difit Lifestyle application. We highly recommend WebCastle to others, as they are among the best in GCC.", "photo": "shihab-difit.jpg", "audio": ""},
]

# Industry landing pages. "keyword" is the main search phrase each page targets.
INDUSTRY_PAGES = [
  {"slug": "exchange-remittance", "name": "Exchange & Remittance", "tag": "Exchange & Remittance",
   "keyword": "Digital transformation for exchange houses in Qatar",
   "title": "Digital Transformation for Exchange Houses in Qatar | Vishal Sudhan",
   "h1": "Digital transformation for exchange houses and remittance companies",
   "intro": "Exchange houses compete on speed, trust and convenience. I help remittance and money exchange businesses in Qatar and the GCC answer customers instantly, digitise branch processes and grow their app and online channels.",
   "challenges": ["High call and WhatsApp volumes asking for rates, transfer status and branch hours", "Branch processes that rely on paper, spreadsheets and re-keying", "Apps and websites that customers download but rarely use", "Pressure to stay compliant while moving faster"],
   "solutions": [("ai-agents", "Answer rate, transfer status and branch questions 24/7 in Arabic and English."), ("business-process-automation", "Connect branch, CRM and back-office steps so data is entered once."), ("app-audits", "Find why customers drop off in your remittance app and fix the journey."), ("bi-dashboards", "Live views of transactions, corridors and branch performance."), ("system-study", "Map current processes before investing in new core systems.")],
   "faq": [("Can an AI agent share live exchange rates?", "Yes, when it is connected to your rate source or core system. Without that connection it can share how to check rates and hand over to staff."),
           ("Is AI safe for a regulated remittance business?", "It can be, with the right design: clear limits on what the agent can say, no handling of sensitive data without proper controls, and human handover for anything compliance-related."),
           ("Where should an exchange house start?", "Usually with customer conversations: an AI agent on WhatsApp or phone for common questions, plus a system study of branch processes.")]},
  {"slug": "healthcare", "name": "Healthcare & Clinics", "tag": "Healthcare",
   "keyword": "Digital transformation for clinics in Qatar",
   "title": "Digital Transformation & AI for Clinics and Healthcare in Qatar",
   "h1": "Digital transformation for clinics and healthcare providers",
   "intro": "Clinics and medical centres lose patients when phones go unanswered and booking is slow. I help healthcare providers in Qatar automate appointments, reduce front-desk load and improve their online presence.",
   "challenges": ["Front desks overwhelmed with booking and rescheduling calls", "Missed appointments and manual reminder calls", "Patient questions repeated all day on phone and WhatsApp", "Low visibility on Google and AI assistants for local searches"],
   "solutions": [("ai-agents", "Book, confirm and reschedule appointments by phone and WhatsApp, in Arabic and English."), ("business-process-automation", "Automatic reminders, follow-ups and feedback requests."), ("websites", "Clear service and doctor pages that convert visitors into bookings."), ("geo", "Help AI assistants describe and recommend your clinic accurately."), ("bi-dashboards", "Track appointment fill rates, no-shows and enquiry sources.")],
   "faq": [("Can an AI agent book clinic appointments?", "Yes. Connected to your booking system or calendar, it can offer available slots, confirm and send reminders, and pass medical questions to your staff."),
           ("Does the AI give medical advice?", "No. A well-designed agent handles administration only, such as bookings, directions and general information, and transfers anything clinical to qualified staff."),
           ("Which services matter most for a new clinic?", "A fast website with clear service pages, a strong Google Business Profile and an easy booking route on WhatsApp.")]},
  {"slug": "retail-ecommerce", "name": "Retail & E-commerce", "tag": "Retail & E-commerce",
   "keyword": "E-commerce and retail digital transformation in Qatar",
   "title": "Retail & E-commerce Digital Transformation in Qatar | AI & Automation",
   "h1": "Digital transformation for retail and e-commerce businesses",
   "intro": "Retailers in the GCC sell across stores, websites, marketplaces and WhatsApp. I help retail and e-commerce businesses connect these channels, convert more visitors and see their numbers clearly.",
   "challenges": ["Online traffic that does not turn into orders", "Order and stock data split across store, website and marketplaces", "Customer questions on WhatsApp handled manually", "No single view of sales by channel and product"],
   "solutions": [("e-commerce-audits", "Find where shoppers drop off between product page and payment."), ("e-commerce", "Stores built for local payments, delivery and Arabic and English content."), ("ai-agents", "Answer product and order questions instantly on WhatsApp."), ("bi-dashboards", "Daily sales, stock and channel performance in one view."), ("seo", "Rank for the products and categories your customers search for.")],
   "faq": [("Why do people visit my online store but not buy?", "Common causes are slow pages, unclear delivery costs, a long checkout and missing local payment options. An e-commerce audit shows which apply to your store."),
           ("Can WhatsApp be connected to my online store?", "Yes. Through the WhatsApp Business API you can send order updates, answer product questions and recover abandoned carts."),
           ("Which platform should I use for my store?", "It depends on catalogue size, integrations and budget. I recommend a platform after reviewing your requirements, not before.")]},
  {"slug": "real-estate", "name": "Real Estate & Property", "tag": "Real Estate",
   "keyword": "Real estate and property management digital solutions in Qatar",
   "title": "Digital Solutions for Real Estate & Property Management in Qatar",
   "h1": "Digital transformation for real estate and property management",
   "intro": "Landlords, developers and property managers juggle leads, tenants, maintenance and rent collection. I help real estate businesses in Qatar automate enquiries, organise tenant operations and report clearly to owners.",
   "challenges": ["Property enquiries arriving from many portals and WhatsApp", "Slow follow-up on viewing requests", "Tenant requests and maintenance tracked on paper or in chats", "Rent collection and vacancy reporting done by hand"],
   "solutions": [("crm-implementation", "Every lead from portals, website and WhatsApp in one pipeline."), ("ai-agents", "Qualify enquiries and book viewings around the clock."), ("business-process-automation", "Automate tenant requests, reminders and maintenance hand-offs."), ("bi-dashboards", "Occupancy, overdue rent and lead sources at a glance."), ("websites", "Listing pages that load fast and capture enquiries.")],
   "faq": [("Can AI agents handle property enquiries?", "Yes. An agent can answer questions about available units, collect requirements and book viewings, then hand qualified leads to your sales team."),
           ("Do I need property management software?", "If you manage many units, yes. A system study first clarifies which processes the software must cover and how it connects to finance."),
           ("How can I track where my best leads come from?", "Connect your portals, website and WhatsApp to a CRM, then report on leads, viewings and contracts by source.")]},
  {"slug": "hospitality", "name": "Hospitality & Services", "tag": "Hospitality",
   "keyword": "Hospitality digital transformation and automation in Qatar",
   "title": "Hospitality & Service Business Digital Transformation in Qatar",
   "h1": "Digital transformation for hospitality and service businesses",
   "intro": "Restaurants, hotels, florists, car rentals and service businesses win on fast, friendly responses. I help hospitality and service businesses in Qatar capture every booking and order, and be found by customers and AI assistants.",
   "challenges": ["Bookings and orders lost when phones are busy or after hours", "The same questions answered all day on WhatsApp", "Reviews and online reputation not actively managed", "Customers asking AI assistants for recommendations that do not include you"],
   "solutions": [("ai-agents", "Take bookings and orders and answer questions any time of day."), ("geo", "Appear accurately when customers ask AI assistants for recommendations."), ("seo", "Strong local search presence and Google Business Profile."), ("business-process-automation", "Automatic confirmations, reminders and feedback requests."), ("websites", "Fast websites with clear menus, prices and booking options.")],
   "faq": [("Can an AI agent take restaurant or hotel bookings?", "Yes. Connected to your booking system, it can check availability, confirm bookings and send reminders by WhatsApp."),
           ("How do I get recommended by ChatGPT or Google AI?", "Clear website content, consistent business listings, structured data and genuine reviews all help AI assistants describe and recommend your business."),
           ("What is the quickest win for a service business?", "Usually answering every enquiry quickly, through WhatsApp automation or an AI agent, and tidying your Google Business Profile.")]},
  {"slug": "trading-distribution", "name": "Trading & Distribution", "tag": "Trading & Distribution",
   "keyword": "ERP and digital transformation for trading companies in Qatar",
   "title": "ERP & Digital Transformation for Trading Companies in Qatar",
   "h1": "Digital transformation for trading and distribution companies",
   "intro": "Trading and distribution companies run on stock, orders and cash flow. I help them choose and implement the right ERP and CRM, automate order handling and see their business in real time.",
   "challenges": ["Inventory, sales and accounts that never quite match", "Orders taken by phone and WhatsApp and re-typed into systems", "Old systems that cannot connect to newer tools", "No live view of margins, stock and receivables"],
   "solutions": [("rfp-advisory", "Clear requirements and objective vendor selection for ERP and CRM."), ("erp-implementation", "ERP projects led with business outcomes first."), ("legacy-audits", "Safe options for modernising older systems."), ("business-process-automation", "Orders from WhatsApp and email flowing straight into your system."), ("bi-dashboards", "Stock, margins and receivables updated every day.")],
   "faq": [("Which ERP is right for a trading company in Qatar?", "It depends on your volumes, branches, integrations and budget. A short requirements study and structured RFP give you a clear, comparable choice."),
           ("How long does an ERP implementation take?", "It varies with scope and data quality. A phased plan agreed during selection gives realistic timelines before you commit."),
           ("Can orders from WhatsApp go straight into our ERP?", "Yes, with the WhatsApp Business API and an integration, orders can be captured and created in your system without re-typing.")]},
]

# ---------- Fractional AI Consultant (90-day programme) ----------
CDO_FAQ = [
    ("What is a Fractional AI Consultant?", "A Fractional AI Consultant is a senior AI and digital lead who works inside your business part-time, for a fixed period, to plan, build and roll out AI and automation. You get the experience of a C-suite technology leader without hiring one full-time."),
    ("What happens in the 90 days?", "The first 30 days are spent understanding how your business works and agreeing a ranked AI plan. Days 31 to 60 are spent building two or three automations that save the most time or bring in the most revenue. The last 30 days are spent training your team, measuring results and handing over."),
    ("How is this different from AI Consulting & Strategy?", "AI Consulting & Strategy gives you a clear plan. The Fractional AI Consultant programme goes further: I stay with you for 90 days, lead the build with WebCastle's engineering team and make sure the automations are working and used by your team before I step back."),
    ("How much does it cost?", "The programme is priced as a fixed fee agreed before we start, based on the size of your business and how many processes are in scope. It costs a fraction of a full-time senior hire. Pricing is shared after a short call."),
    ("What do you need from our side?", "A senior sponsor who can make decisions, access to the people who run the processes we are improving, and access to the systems involved. In most businesses this means a few hours a week from the sponsor and short workshops with each team."),
    ("What happens after the 90 days?", "Your team runs the new automations on its own. Many clients then keep me on a light monthly arrangement to add new automations, review results and guide the next steps. This is optional."),
    ("Is this the same as a Fractional CDO?", "It is the same idea with a sharper focus. A Fractional CDO, or part-time Chief Digital Officer, owns digital direction in general. The Fractional AI Consultant programme focuses that senior leadership on AI and automation, with a fixed 90-day plan and measurable results."),
    ("Do you work on-site or remotely?", "Both. I am based in Doha, so workshops and leadership meetings in Qatar can be held at your office. Clients across the GCC and worldwide are supported remotely, with on-site visits where they add value."),
]

# ---------- Expertise overview ----------
NEEDS = [
    ("Calls and WhatsApp messages go unanswered", "ai-agents"),
    ("Staff re-type data between systems", "business-process-automation"),
    ("You are about to buy an ERP, CRM or new software", "rfp-advisory"),
    ("Nobody can explain the full process end to end", "system-study"),
    ("Managers cannot see live numbers", "bi-dashboards"),
    ("Your website brings few enquiries", "web-audits"),
    ("Competitors appear in Google and AI answers, you do not", "geo"),
    ("Old systems hold you back", "legacy-audits"),
]
EXPERTISE_FAQ = [
    ("What does digital transformation mean for an SME?", "Using technology to remove manual work, serve customers faster and make better decisions. For most SMEs it starts with understanding current processes, then automating the most painful ones."),
    ("Where should a business start?", "With a system study or audit. It shows where time and money are being lost, so investment goes to the changes that matter most."),
    ("Who delivers the build work?", "My usual delivery partner is WebCastle, where I am Director for Qatar and the GCC, so you get an experienced engineering team with me as your single point of contact. If you already have a vendor, or another team is a better fit for your project, I am happy to work with them instead. My recommendation is always based on what is right for your business."),
    ("Do you work outside Qatar?", "Yes. I am based in Doha and work with clients across Qatar and the GCC, Europe, the US, Canada, Australia and Asia. Most work runs remotely, with calls scheduled around your time zone and on-site workshops where they help. My delivery partner, WebCastle, serves clients in more than 20 countries."),
    ("How long does a typical engagement take?", "Audits and system studies are short, fixed-scope pieces of work. Larger implementations run in phases agreed in the roadmap, so you see results early."),
    ("How do we get started?", "Start with a free 30-minute call. If there is a fit, you receive a fixed-scope proposal with timeline and cost before any work begins."),
]

# ---------- About ----------
BIO = ("Vishal Sudhan is an AI-first digital transformation consultant based in Doha, Qatar, and Director for Qatar and the GCC at WebCastle. "
       "He has consulted for more than 250 brands globally, and helps business owners and managing directors in Qatar and the GCC analyse their systems, automate manual work with AI and build the platforms that grow their business. "
       "He also designs and launches SaaS products using an AI-first workflow.")
# Career timeline: (period, role, organisation, note). Replace the bracketed placeholders with real details.
TIMELINE = [
    ("2026 – Present", "Director – Qatar & GCC", "WebCastle", "Leading regional growth and digital transformation across Qatar and the GCC, advising leadership teams on system studies, platform roadmaps and end-to-end delivery."),
    ("2023 – 2026", "Vice President – Sales & Partnerships", "", "Drove enterprise client acquisition, strategic partnerships and commercial solution scoping across the Middle East."),
    ("2020 – 2023", "Senior Business Analyst", "", "Led requirements gathering, scope phasing and delivery planning across custom software, e-commerce and mobile app initiatives."),
    ("2018 – 2020", "Business Analyst", "", "Mapped operational workflows, identified process bottlenecks and translated business needs into functional specifications."),
]
TOOLS = ["Claude", "Replit", "Google Antigravity", "Vercel", "Render", "WhatsApp Business API"]
CREDENTIALS = []
MEDIA = [("Speaking at a WebCastle event", "Talk on digital transformation and AI for businesses", "assets/vishal-speaking.jpg")]

# ---------- Case studies ----------
# Add real projects here. Each becomes its own page under /case-studies/.
# {"slug": "exchange-house-ai-agent", "client": "A Qatar exchange house", "industry": "Exchange & Remittance",
#  "services": ["ai-agents", "business-process-automation"], "timeline": "6 weeks", "result": "One-line headline result",
#  "challenge": "...", "approach": "...", "solution": "...", "results": ["Result 1", "Result 2"], "quote": "", "quote_by": ""}
CASE_STUDIES = [
    {
        "slug": "qatar-facility-management-app-cafm",
        "client": "A leading real estate brand of a Qatari conglomerate",
        "industry": "Real Estate & Facility Management",
        "location": "Doha, Qatar",
        "seo_title": "Facility Management App & CAFM Integration: Qatar Case Study",
        "meta": "How a leading Qatar real estate brand brought maintenance requests, facility bookings, events and updates into one app connected to its CAFM system.",
        "result": "One tap for residents. Full control for facility teams.",
        "timeline": "System study to launch · Native iOS and Android apps",
        "delivery": "WebCastle",
        "services": ["requirement-analysis", "process-digitization", "workflow-automation"],
        "summary": "A leading real estate brand, part of an established Qatari conglomerate, wanted residents to request services in seconds and its facility teams to manage every job in one place. I led the system study, requirements and integration planning for a facility management app connected to the group's CAFM system. WebCastle delivered it as native iOS and Android apps with a web admin panel.",
        "challenge": "The brand manages residential properties across Qatar, and its residents and guests rely on the facility team every day for maintenance, housekeeping and guest services. Requests, follow-ups and updates had no single home, so each job depended on people passing it along and chasing it up. Residents also needed a simple way to see the status of a request, book shared facilities, and keep up with events and offers in their community. The goal was clear: one easy channel for residents, and one connected workflow for the operations and facility management teams.",
        "approach": "I started where every good digital project should: with the people doing the work. Through a full [system study and requirements gathering](svc:requirement-analysis) with the operations and facility management teams, we mapped each type of request from the moment a resident asks for help to the moment the job is closed. We then made the key [technology and integration decisions](svc:process-digitization), including how the app would talk to the CAFM (computer-aided facility management) system the teams already used. Finally, we agreed a phased roadmap that launched the highest-value features first, following a clear MVP (minimum viable product) plan.",
        "solution": "The finished product is an end-to-end facility management platform with three connected parts: native iOS and Android apps for residents, a web admin panel for the property team, and a live integration with the CAFM system. What residents and staff can do:",
        "solution_points": [
            "Raise maintenance, housekeeping and guest service requests, with a photo and a preferred date and time",
            "Book shared facilities and check availability before they go",
            "See events, offers and announcements for their own property",
            "Follow every request with status updates sent as push notifications",
            "Turn each request into a CAFM ticket, so the facility team can assign, track and complete the work in one system",
            "Manage events, banners, the community directory and resident messages from one admin panel",
        ],
        "results": [
            "Residents now request, book and track services from one app, without needing to call or follow up",
            "Every request flows into the CAFM system as a ticket, giving the facility team one tracked [workflow](svc:workflow-automation) from request to completion",
            "Bookings, availability, events and offers are always up to date and targeted to each resident's property",
            "A digital transformation that eased day-to-day operations, built on a proper system study rather than guesswork",
        ],
        "faq": [
            ("What is a CAFM system?", "CAFM stands for computer-aided facility management. It is the software facility teams use to log, assign, schedule and track maintenance work. Connecting a resident app to it means every request lands directly where the work is managed, with no re-typing."),
            ("How does a facility management app help residents in Qatar?", "It gives residents one place to request maintenance, housekeeping and guest services, book shared facilities, check availability and follow the status of each request. For property owners, it means faster responses and a clear record of every job."),
            ("Why start with a system study instead of building straight away?", "Because the app is only as good as the process behind it. Mapping how requests really move through the operations and facility teams showed exactly what to build first, and how the app had to fit with the CAFM system the teams already relied on."),
            ("Can the same approach work for other property types?", "Yes. The same model fits residential compounds, residential towers, serviced apartments, commercial buildings and mixed-use developments: anywhere people need services and a team needs to deliver them."),
            ("Who delivers projects like this?", "I lead the consulting: system study, requirements, integration planning and roadmap. Build and delivery are usually handled by WebCastle, where I am Director for Qatar and the GCC, or by your existing technology partner."),
        ],
        "related": "Planning a similar project? See how the [Fractional AI Consultant](fractional-ai-consultant.html) programme takes a business from first study to working automation in 90 days.",
    },
    {
        "slug": "private-aviation-premium-brand-lead-generation",
        "client": "A private jet charter operator in India",
        "industry": "Private Aviation",
        "location": "India",
        "seo_title": "Private Aviation Case Study: Premium Brand & Lead Generation",
        "meta": "How a private jet charter operator went from an established name to the premium choice, with a new brand and a website built to generate enquiries.",
        "result": "First-class brand. First-class enquiries.",
        "timeline": "Rebrand and website delivered · Advisory ongoing",
        "services": ["go-to-market-strategy", "ui-ux-audits", "conversion-rate-optimization", "ai-search-seo"],
        "summary": "A private jet charter operator with an established name was not getting enough quality enquiries. Working directly with the managing director, I repositioned the brand as the premium choice in a niche market, guided a new premium logo and website, and turned the site into a lead-generation engine. The advisory work is still ongoing.",
        "challenge": "The company already had an established name in private jet and helicopter charter, a niche market with only a handful of serious operators. But its brand and website were not bringing in the quality of enquiries the service deserved. In a market this small, clients compare every operator before they call, and how premium a brand looks is part of what they are buying. The managing director wanted more enquiries from the corporate and VIP travellers the business was built to serve.",
        "approach": "I worked directly with the managing director, starting with [positioning and go-to-market](svc:go-to-market-strategy) rather than design. We looked at how the few competitors present themselves, what a high-value charter client needs to see before they enquire, and where the old brand and website were losing that trust. From there we set one goal for both brand and website: look like the premium choice in the category, and turn interest into an enquiry at every step. That shaped the [user experience](svc:ui-ux-audits) of every page.",
        "solution": "First came the brand: a new premium logo designed to stand apart from every competitor in the market. Then the website was rebuilt as a premium experience and a lead-generation engine:",
        "solution_points": [
            "The full range of aircraft the company can offer, from light jets to heavy long-range jets, showcased so clients see the choice before they call",
            "Deep internal linking, so services, fleet, destinations and guides all lead to each other and to an enquiry, which also helps the site's [search and AI visibility](svc:ai-search-seo)",
            "A quick flight-quote form and a WhatsApp enquiry option on every key page, following [conversion best practice](svc:conversion-rate-optimization)",
        ],
        "results": [
            "A premium brand identity that sets the company apart in a market with very few competitors",
            "A website that works as a lead-generation engine, with every page leading to a quote request or a WhatsApp enquiry",
            "The full fleet, from light jets to heavy long-range aircraft, presented in a way that builds trust before the first call",
            "An ongoing advisory relationship with the managing director on new lead sources and the customer experience",
        ],
        "related": "Want your website to bring in better enquiries? See my [AI search and SEO](svc:ai-search-seo) work, or how the [Fractional AI Consultant](fractional-ai-consultant.html) programme puts AI to work across your business.",
    },
]

# ---------- Main expertise pages (hubs, /expertise/<slug>.html); restructured below ----------
AREAS = [
  {"slug": "digital-transformation", "title": "Digital Transformation",
   "h1": "Digital Transformation Consulting in Qatar",
   "tagline": "A practical, phased plan to modernise how your business sells, operates and decides, without betting the company on one big project.",
   "intro": ["Digital transformation is not buying new software. It is changing how work gets done so your team spends less time on manual tasks and more time on customers, using systems, data and AI where they genuinely pay back.",
             "I start with an honest view of where you are today, agree the outcomes that matter to the owner or managing director, and turn them into a roadmap of small, measurable steps. Each step stands on its own, so you see value early and keep control of cost."],
   "signs": ["You have several systems but still run the business on spreadsheets and WhatsApp", "Growth is adding headcount faster than revenue", "Competitors look more modern online and respond faster", "Past technology projects ran over budget or were never fully used"],
   "approach": [("Assess", "Interviews, system review and a short readiness check to see where you really stand."), ("Prioritise", "Opportunities scored by impact, effort and risk, agreed with leadership."), ("Roadmap", "A phased 6 to 18 month plan with budgets, owners and success measures."), ("Deliver and measure", "Quick wins first, then larger initiatives, each tracked against its number.")],
   "get": ["Digital maturity assessment", "Prioritised transformation roadmap", "Business case and budget by phase", "KPIs and governance to track progress"],
   "services": ["system-study", "gap-analysis", "ai-implementation", "data-strategy"],
   "related": ["tech-advisory", "scope-phasing", "ai-automation"],
   "faq": [("Is digital transformation only for large companies?", "No. Most of my clients are owner-led and mid-sized businesses in Qatar and the GCC. The approach scales down: fewer systems, smaller steps, the same discipline.")]},
  {"slug": "tech-advisory", "title": "Tech Advisory",
   "h1": "Technology Advisory for Business Owners in Qatar",
   "tagline": "An independent, senior technology voice in your corner when you choose platforms, vendors and budgets.",
   "intro": ["Many owners in the GCC make large technology decisions with advice only from the vendors selling to them. Tech advisory gives you someone who sits on your side of the table, explains the options in plain language and tells you what you do not need.",
             "I help you choose between build and buy, compare vendors, check proposals and contracts, and sense-check what your team or agency recommends, so every riyal spent on technology has a clear reason."],
   "signs": ["You are about to sign a large software, app or website contract", "Vendor quotes for the same project differ by multiples", "You do not have a CTO or senior IT lead", "You are unsure whether your current tools are worth keeping"],
   "approach": [("Understand", "Your goals, constraints, current tools and the decision in front of you."), ("Options", "Realistic options with costs, risks and trade-offs, in plain language."), ("Recommend", "A clear recommendation and the questions to ask vendors."), ("Stay close", "Ongoing advice as the project moves, on call or monthly.")],
   "get": ["Build-versus-buy and platform recommendations", "Vendor and proposal reviews", "Technology budget guidance", "On-call senior advice when decisions come up"],
   "services": ["rfp-advisory", "software-audits", "erp-implementation", "crm-implementation"],
   "related": ["digital-transformation", "system-audits", "project-planning"],
   "faq": [("How is tech advisory different from the Fractional CDO service?", "Tech advisory is usually focused on a specific decision or project. The Fractional CDO is an ongoing monthly role that covers your whole digital agenda. Many clients start with advisory and move to the Fractional CDO later."),
           ("Do you take commissions from vendors?", "No. My recommendations are independent. Where WebCastle is a suitable delivery partner I say so openly, and you are always free to choose another vendor.")]},
  {"slug": "business-analysis", "title": "Business Analysis",
   "h1": "Business Analysis Consulting in Qatar",
   "tagline": "Turn what your business needs into clear, testable requirements before a single line of code is written.",
   "intro": ["Most failed software projects fail at the requirements stage: the business described one thing, the vendor built another. Business analysis closes that gap.",
             "I work with your team to understand how work actually happens, capture the real needs behind each request, and write them up as requirements, user stories and process maps that vendors can price accurately and build correctly."],
   "signs": ["Teams describe the same process in different ways", "Vendors keep asking questions you cannot answer", "A previous system did not do what the business expected", "You need an RFP or scope document for a new platform"],
   "approach": [("Discover", "Workshops and interviews with the people who do the work."), ("Model", "Current and future process maps, data flows and pain points."), ("Specify", "Requirements, user stories and acceptance criteria."), ("Validate", "Walkthroughs with your team and vendors so nothing is lost.")],
   "get": ["Current and future process maps", "Business requirements document", "User stories with acceptance criteria", "Requirements traceability for vendors"],
   "services": ["system-study", "gap-analysis", "rfp-advisory", "process-optimization"],
   "related": ["scope-phasing", "process-optimization", "system-audits"],
   "faq": [("What does a business analyst deliver?", "A clear written picture of how your business works today, how it should work, and exactly what a system must do to get there, in a format both your team and a vendor can sign off."),
           ("Can you work with our existing vendor?", "Yes. I often sit between the business and the vendor, translating needs into requirements and checking that what is delivered matches what was agreed.")]},
  {"slug": "scope-phasing", "title": "Scope Phasing",
   "h1": "Scope Phasing for Software and Digital Projects",
   "tagline": "Split big ideas into phases that launch sooner, cost less up front and prove value before the next investment.",
   "intro": ["A project that tries to do everything at once is the most common reason budgets explode and launches slip. Scope phasing breaks the work into a lean first release and clear follow-on phases.",
             "I help you decide what must be in version one, what can wait, and what should be dropped, so you launch in weeks rather than months and fund later phases from real results instead of assumptions."],
   "signs": ["Your feature list keeps growing and the launch date keeps moving", "The quote is far above budget", "Stakeholders disagree on what matters most", "You want to test an idea before committing fully"],
   "approach": [("List", "Every feature and request captured in one place."), ("Score", "Each item rated by value, effort, risk and dependency."), ("Phase", "A minimum viable first release and logical follow-on phases."), ("Price", "Budget and timeline per phase, with decision points between them.")],
   "get": ["Prioritised feature backlog", "Phase 1 (MVP) definition", "Phase-by-phase budget and timeline", "Decision gates and success measures per phase"],
   "services": ["mobile-apps", "websites", "e-commerce", "rfp-advisory"],
   "related": ["project-planning", "business-analysis", "tech-advisory"],
   "faq": [("What is an MVP?", "A minimum viable product is the smallest version of your system that real users can use and that proves the idea works. It launches faster and costs less, and its results shape what you build next."),
           ("Will phasing make the total project more expensive?", "Rarely. It usually reduces total cost, because features that turn out not to be needed are never built, and each phase is priced on real information.")]},
  {"slug": "project-planning", "title": "Project Planning",
   "h1": "Digital Project Planning and Roadmaps in Qatar",
   "tagline": "Realistic plans, budgets and milestones that keep digital projects on time and out of trouble.",
   "intro": ["Good projects are decided before they start. Project planning sets the timeline, budget, team, risks and milestones so everyone knows what will happen, when, and who is responsible.",
             "I build plans that reflect how GCC businesses actually work, including approvals, Ramadan and summer slowdowns, government integrations and vendor lead times, and I set up simple reporting so you always know where the project stands."],
   "signs": ["Previous projects ran late or over budget", "There is no single owner for the project", "You need to present a plan to partners or a board", "Several vendors must work together"],
   "approach": [("Define", "Goals, scope, constraints and success measures agreed up front."), ("Plan", "Milestones, dependencies, resources and a realistic timeline."), ("Budget", "Cost estimates with contingency and payment milestones."), ("Govern", "Risk register, status reporting and steering check-ins.")],
   "get": ["Project charter and scope", "Milestone plan and timeline", "Budget with payment milestones", "Risk register and reporting rhythm"],
   "services": ["erp-implementation", "crm-implementation", "mobile-apps", "websites"],
   "related": ["scope-phasing", "digital-transformation", "tech-advisory"],
   "faq": [("Do you also manage the project after planning?", "Yes. I can stay on as your single point of contact and oversee delivery, whether WebCastle or another vendor is building it."),
           ("How detailed is the plan?", "Detailed enough to run the project: milestones, owners, dependencies and budget, kept on one page for leadership with the working detail underneath.")]},
  {"slug": "system-audits", "title": "System Audits",
   "h1": "System Audits for Businesses in Qatar",
   "tagline": "An independent health check of your software, website, apps and data, with a clear keep, fix or replace verdict.",
   "intro": ["Over time, businesses collect systems that overlap, do not talk to each other, or depend on a single vendor or employee. A system audit shows what you actually have, what it costs and where the risks are.",
             "I review your ERP, CRM, website, apps, e-commerce and integrations for fit, usability, performance, security basics and vendor dependence, then give you a prioritised list of what to keep, fix or replace."],
   "signs": ["Staff work around the software instead of with it", "You pay for tools nobody uses", "One vendor or employee holds all the knowledge", "You are planning a replacement and need a baseline"],
   "approach": [("Inventory", "Every system, licence, integration and owner listed."), ("Review", "Fit, usability, performance, security basics and data quality."), ("Score", "Each system rated by risk, cost and business value."), ("Recommend", "Keep, fix or replace, with a prioritised action plan.")],
   "get": ["System and licence inventory", "Risk and dependency assessment", "Keep, fix or replace recommendations", "Prioritised action plan with costs"],
   "services": ["software-audits", "web-audits", "app-audits", "legacy-audits"],
   "related": ["business-analysis", "tech-advisory", "process-optimization"],
   "faq": [("How long does a system audit take?", "Most audits take two to four weeks depending on how many systems are involved. You receive a written report and a presentation for leadership."),
           ("Will the audit disrupt my team?", "Very little. It needs a few short interviews and read-only access to systems. Day-to-day work continues as normal.")]},
  {"slug": "process-optimization", "title": "Process Optimization",
   "h1": "Business Process Optimization in Qatar",
   "tagline": "Remove the delays, duplicate work and hand-offs that slow your team and frustrate your customers.",
   "intro": ["Most delays in a business come from process, not people: too many approvals, information re-typed between systems, and hand-offs where work waits. Process optimization fixes the workflow first, so any technology you add speeds up something that already works.",
             "I map how key processes run today, measure where time and money are lost, and redesign them with your team. The result is a faster, simpler process that is ready for automation where it makes sense."],
   "signs": ["Approvals take days instead of hours", "The same data is entered in several places", "Customers wait because of internal hand-offs", "The same mistakes repeat every month"],
   "approach": [("Map", "Current processes mapped with the people who run them."), ("Measure", "Time, cost, errors and waiting points quantified."), ("Redesign", "A simpler future process with fewer steps and clear owners."), ("Automate", "The right steps handed to software or AI, then measured.")],
   "get": ["Current and future process maps", "Time and cost savings estimate", "Quick wins you can apply immediately", "Automation candidates with expected return"],
   "services": ["process-optimization", "business-process-automation", "system-study", "bi-dashboards"],
   "related": ["ai-automation", "business-analysis", "system-audits"],
   "faq": [("Should we optimise processes before automating them?", "Yes. Automating a broken process only makes the mistakes happen faster. A short optimisation step first usually makes automation cheaper and more effective."),
           ("Which processes should we start with?", "Usually the ones that touch customers or cash: enquiries, quotations, orders, collections and approvals. They show results quickly and are easy to measure.")]},
  {"slug": "ai-automation", "title": "AI Automation",
   "h1": "AI Automation Consulting in Qatar",
   "tagline": "Put AI to work on calls, WhatsApp, documents and repetitive tasks, where it saves real hours and wins real customers.",
   "intro": ["AI is most valuable when it takes over repetitive, high-volume work: answering common enquiries, qualifying leads, booking appointments, reading documents and moving data between systems. It is least valuable when it is added for its own sake.",
             "I identify where AI will pay back in your business, design the workflows and guardrails, and oversee build and rollout, from AI calling and WhatsApp agents to back-office automation, in English and Arabic."],
   "signs": ["Calls and WhatsApp messages go unanswered after hours", "Staff spend hours on copy-paste and data entry", "Leads are not followed up quickly enough", "You want to use AI but do not know where to start"],
   "approach": [("Find", "Use cases ranked by hours saved, revenue impact and risk."), ("Design", "Workflows, prompts, integrations and human hand-off rules."), ("Pilot", "A focused pilot on one process with clear success measures."), ("Scale", "Roll out what works, monitor quality and improve monthly.")],
   "get": ["AI opportunity assessment", "Automation and agent designs", "Pilot with measured results", "Rollout plan with monitoring and guardrails"],
   "services": ["ai-agents", "business-process-automation", "ai-implementation", "bi-dashboards"],
   "related": ["process-optimization", "digital-transformation", "search-strategy"],
   "faq": [("Can AI agents handle Arabic and English?", "Yes. AI calling and WhatsApp agents can work in both languages and hand over to a person whenever a customer asks or a conversation needs judgement."),
           ("Is our customer data safe with AI tools?", "Data handling is designed in from the start: what the AI can see, where data is stored and who can access it. Sensitive steps stay with your team.")]},
  {"slug": "search-strategy", "title": "Search Strategy",
   "h1": "Search Strategy: SEO, AEO and GEO in Qatar",
   "tagline": "Be found when customers search on Google and when they ask ChatGPT, Gemini or Perplexity for a recommendation.",
   "intro": ["Customers now find businesses in two ways: classic search results and answers from AI assistants. A modern search strategy covers both, combining SEO for Google, AEO for direct answers and featured snippets, and GEO for generative AI engines.",
             "I audit how visible you are today, find the questions your customers actually ask, and set out a content, technical and local plan so your business is the one that gets named, in Qatar and across the GCC."],
   "signs": ["Competitors appear in Google and AI answers, but you do not", "Your website gets traffic but few enquiries", "You rely entirely on paid ads for leads", "You have never checked what AI assistants say about your business"],
   "approach": [("Audit", "Rankings, technical health, local presence and AI-answer visibility."), ("Research", "The questions and keywords your customers use, in English and Arabic."), ("Plan", "Content, structured data, technical fixes and local listings."), ("Track", "Monthly reporting on rankings, AI mentions and enquiries.")],
   "get": ["Search and AI visibility audit", "Keyword and question map", "Content and technical roadmap", "Monthly visibility and enquiry reporting"],
   "services": ["seo", "aeo", "geo", "web-audits"],
   "related": ["ai-automation", "digital-transformation", "system-audits"],
   "faq": [("What is the difference between SEO, AEO and GEO?", "SEO helps you rank in search results, AEO helps you become the direct answer to a question, and GEO helps AI tools such as ChatGPT and Gemini mention and recommend your business. A good strategy covers all three."),
           ("How long does search strategy take to show results?", "Technical and local fixes can show results within weeks. Content-led growth in rankings and AI mentions usually builds over three to six months.")]},
]

# =====================================================================
# Site structure (Dec 2026): 3 groups (Analyse / Automate / Grow)
#   -> 9 main expertise pages (hubs) -> specific services underneath.
# Hub pages live at expertise/<hub>.html, services at expertise/<service>.html.
# =====================================================================
_IT = {it["slug"]: it for l1 in _OLD_EXPERTISE for g in l1["groups"] for it in g["items"] if it["title"] != "Process Improvement"}
_IT["ai-implementation"].update(
    intro="I take AI from idea to working tools: choosing the right models and vendors, integrating them with your CRM, ERP, WhatsApp and documents, and making sure your team actually uses them.",
    signs=["You have AI ideas but nothing in production", "Pilots stalled after the demo", "AI tools are not connected to your systems or data"],
    get=["Implementation plan and architecture", "Integrations with your existing systems", "Pilot rollout and team training", "Usage, quality and cost monitoring"])

_A = {a["slug"]: a for a in AREAS}
DT_OVERVIEW = _A.pop("digital-transformation")     # becomes the Expertise overview page content
SCOPE_PHASING = _A.pop("scope-phasing")            # becomes a section on Project Planning

_A["data-bi"] = {"slug": "data-bi", "title": "Data & BI",
   "h1": "Data & Business Intelligence Consulting in Qatar",
   "tagline": "Turn scattered data into one trusted view of your business, ready for reporting, decisions and AI.",
   "intro": ["Most businesses have more data than they use. It sits in the ERP, the CRM, the POS, spreadsheets and WhatsApp, and every report means someone copying and pasting for a day.",
             "I help you agree on the numbers that matter, connect the sources behind them, and put them in front of the people who decide, as live dashboards and simple daily summaries. The same clean data then becomes the foundation for automation and AI."],
   "signs": ["Monthly reports take days to compile", "Different teams quote different numbers", "Leadership cannot see live sales or operations", "You want AI but your data is not ready"],
   "approach": [("Define", "The few numbers that drive your business, with one agreed definition each."), ("Connect", "Your ERP, CRM, POS and spreadsheets linked into one source."), ("Visualise", "Live dashboards and daily summaries for each role."), ("Govern", "Ownership, quality checks and access rules so the numbers stay trusted.")],
   "get": ["KPI framework and definitions", "Connected data sources", "Live dashboards by role", "Data governance and AI-readiness plan"],
   "services": ["erp-implementation", "crm-implementation", "legacy-audits"],
   "faq": [("Which BI tool do you recommend?", "It depends on your systems and budget. Power BI, Looker Studio and Zoho Analytics all work well for GCC businesses; the tool matters less than agreeing on the numbers first."),
           ("How long does a first dashboard take?", "A focused first dashboard on a few key numbers usually takes two to four weeks, depending on how many systems it connects to.")]}

_A["digital-platforms"] = {"slug": "digital-platforms", "title": "Digital Platforms",
   "h1": "Digital Platform Implementation in Qatar",
   "tagline": "ERP, CRM, websites, apps and e-commerce, chosen and delivered to fit how your business actually works.",
   "intro": ["The platforms you run on decide how fast you can serve customers and grow. Choose the wrong one, or implement it badly, and your team works around it for years.",
             "I help you choose platforms that fit your processes and budget, then lead the implementation with WebCastle's engineering team or your preferred vendor, from requirements and phasing to launch, adoption and growth."],
   "signs": ["Your current system no longer fits how you work", "You are about to invest in an ERP, CRM, app or new website", "Previous implementations ran late or were never fully used", "Sales and operations run on disconnected tools"],
   "approach": [("Requirements", "What the platform must do, written as real business scenarios."), ("Selection", "Build, buy or configure, with vendors compared on the same basis."), ("Phased delivery", "A lean first release, then improvements based on real use."), ("Adoption", "Training, data migration and support so your team actually uses it.")],
   "get": ["Platform requirements and selection", "Phased implementation plan", "Delivered platform with data migrated", "Training and post-launch support"],
   "services": ["rfp-advisory", "web-audits", "app-audits"],
   "faq": [("Should we build a custom platform or buy an off-the-shelf one?", "Off-the-shelf usually wins for standard processes like accounting, HR and CRM. Custom makes sense where the platform is how you compete. The requirements work shows which applies to you."),
           ("Can you take over a project that is already in trouble?", "Yes. A short review of scope, vendor and progress usually shows whether to rescue, re-phase or restart, and what each option costs.")]}

_A["ai-automation"]["h1"] = "AI Automation Strategy in Qatar"
_A["ai-automation"]["tagline"] = "Find where AI genuinely pays back across calls, WhatsApp, documents and repetitive work, then roll it out safely."
_A["system-audits"]["h1"] = "IT & System Audits in Qatar"
_A["search-strategy"]["h1"] = "Search Strategy: SEO, AEO & GEO in Qatar"
_A["project-planning"]["h1"] = "Digital Project Planning & Scope Phasing"
_A["project-planning"]["tagline"] = "Realistic plans, phased scope and budgets that keep digital projects on time and out of trouble."

_LINKS = {  # hub: (cross-linked services that are not its children, related hubs)
    "business-analysis":    (["rfp-advisory", "erp-implementation"], ["system-audits", "project-planning", "process-optimization"]),
    "system-audits":        (["websites", "seo"], ["business-analysis", "tech-advisory", "digital-platforms"]),
    "project-planning":     (["erp-implementation", "crm-implementation", "mobile-apps", "websites"], ["business-analysis", "tech-advisory", "digital-platforms"]),
    "process-optimization": (["business-process-automation", "system-study", "bi-dashboards"], ["ai-automation", "business-analysis", "data-bi"]),
    "ai-automation":        (["crm-implementation", "bi-dashboards"], ["process-optimization", "data-bi", "digital-platforms"]),
    "data-bi":              (["erp-implementation", "crm-implementation", "legacy-audits"], ["ai-automation", "process-optimization", "digital-platforms"]),
    "tech-advisory":        (["software-audits", "erp-implementation", "crm-implementation"], ["digital-platforms", "system-audits", "project-planning"]),
    "digital-platforms":    (["rfp-advisory", "web-audits", "app-audits"], ["tech-advisory", "search-strategy", "project-planning"]),
    "search-strategy":      (["web-audits", "websites"], ["digital-platforms", "system-audits", "ai-automation"]),
}
for _k, (_s, _r) in _LINKS.items():
    _A[_k]["services"], _A[_k]["related"] = _s, _r

def _hub(slug, kids):
    return {"slug": slug, "title": _A[slug]["title"], "items": [_IT[k] for k in kids]}

EXPERTISE = [
    {"slug": "analyse", "title": "Analyse", "headline": "Understand before you spend",
     "tagline": "See clearly how your business, systems and projects really run, before investing in anything new.",
     "groups": [_hub("business-analysis", ["system-study", "gap-analysis"]),
                _hub("system-audits", ["software-audits", "web-audits", "app-audits", "e-commerce-audits", "legacy-audits"]),
                _hub("project-planning", [])]},
    {"slug": "automate", "title": "Automate", "headline": "Fix the work, then automate it",
     "tagline": "Remove manual work and delays, then put AI, automation and live data to work where they pay back.",
     "groups": [_hub("process-optimization", []),
                _hub("ai-automation", ["ai-implementation", "ai-agents", "business-process-automation"]),
                _hub("data-bi", ["bi-dashboards", "data-strategy"])]},
    {"slug": "grow", "title": "Grow", "headline": "Build and scale on the right platforms",
     "tagline": "Choose, implement and grow the platforms that run and sell for your business, and get found online.",
     "groups": [_hub("tech-advisory", ["rfp-advisory"]),
                _hub("digital-platforms", ["erp-implementation", "crm-implementation", "websites", "mobile-apps", "e-commerce"]),
                _hub("search-strategy", ["seo", "aeo", "geo"])]},
]
AREAS = [_A[g["slug"]] for l1 in EXPERTISE for g in l1["groups"]]

# ---- Dec 2026 refinement: Project Planning, Process Optimization and RFP Advisory become services under Business Analysis ----
def _as_service(a):
    return {"slug": a["slug"], "title": a["title"], "tagline": a["tagline"], "intro": " ".join(a["intro"]),
            "signs": a["signs"], "get": a["get"], "approach": a["approach"], "faq": a["faq"]}
_IT["project-planning"] = _as_service(_A.pop("project-planning"))
_IT["process-optimization"] = _as_service(_A.pop("process-optimization"))
_A["business-analysis"]["tagline"] = "Turn how your business works into clear requirements, better processes, sound vendor choices and realistic plans."
_A["business-analysis"]["h1"] = "Business Analysis Consulting in Qatar"
for _k, (_s, _r) in {
    "business-analysis": (["erp-implementation", "ai-automation"], ["system-audits", "ai-automation", "digital-platforms"]),
    "system-audits":     (["websites", "seo"], ["business-analysis", "tech-advisory", "digital-platforms"]),
    "ai-automation":     (["process-optimization", "crm-implementation"], ["business-analysis", "data-bi", "digital-platforms"]),
    "data-bi":           (["erp-implementation", "crm-implementation", "legacy-audits"], ["ai-automation", "business-analysis", "digital-platforms"]),
    "tech-advisory":     (["rfp-advisory", "software-audits", "erp-implementation", "crm-implementation"], ["digital-platforms", "system-audits", "business-analysis"]),
    "digital-platforms": (["rfp-advisory", "project-planning", "web-audits", "app-audits"], ["tech-advisory", "search-strategy", "business-analysis"]),
    "search-strategy":   (["web-audits", "websites"], ["digital-platforms", "system-audits", "ai-automation"]),
}.items():
    _A[_k]["services"], _A[_k]["related"] = [x for x in _s if x != "ai-automation"], _r

EXPERTISE = [
    {"slug": "analyse", "title": "Analyse", "headline": "Understand before you spend",
     "tagline": "See clearly how your business, processes and systems really run, then plan the right next step.",
     "groups": [_hub("business-analysis", ["system-study", "gap-analysis", "process-optimization", "rfp-advisory", "project-planning"]),
                _hub("system-audits", ["software-audits", "web-audits", "app-audits", "e-commerce-audits", "legacy-audits"])]},
    {"slug": "automate", "title": "Automate", "headline": "Put AI and data to work",
     "tagline": "Remove manual work and delays with AI, automation and live data, where they genuinely pay back.",
     "groups": [_hub("ai-automation", ["ai-implementation", "ai-agents", "business-process-automation"]),
                _hub("data-bi", ["bi-dashboards", "data-strategy"])]},
    {"slug": "grow", "title": "Grow", "headline": "Build and scale on the right platforms",
     "tagline": "Choose, implement and grow the platforms that run and sell for your business, and get found online.",
     "groups": [_hub("tech-advisory", []),
                _hub("digital-platforms", ["erp-implementation", "crm-implementation", "websites", "mobile-apps", "e-commerce"]),
                _hub("search-strategy", ["seo", "aeo", "geo"])]},
]
AREAS = [_A[g["slug"]] for l1 in EXPERTISE for g in l1["groups"]]

# Digital Platforms: short names in menus and lists; descriptive headings on the pages themselves
for _s, _t, _h in [("erp-implementation", "ERP", "ERP Implementation"), ("crm-implementation", "CRM", "CRM Implementation"),
                   ("websites", "Websites", "Website Development"), ("mobile-apps", "Mobile Apps", "Mobile App Development"),
                   ("e-commerce", "E-Commerce", "E-Commerce Development")]:
    _IT[_s]["title"], _IT[_s]["h1"] = _t, _h
SEO_NAMES.setdefault("erp-implementation", "ERP Implementation")
SEO_NAMES.setdefault("crm-implementation", "CRM Implementation")

# About-page skill tags -> where each one lives now
SKILL_LINKS = {"Digital Transformation": "expertise.html", "Tech Advisory": "expertise/tech-advisory.html",
               "Business Analysis": "expertise/business-analysis.html", "Scope Phasing": "expertise/project-planning.html#scope-phasing",
               "Project Planning": "expertise/project-planning.html", "System Audits": "expertise/system-audits.html",
               "Process Optimization": "expertise/process-optimization.html", "AI Automation": "expertise/ai-automation.html",
               "Search Strategy": "expertise/search-strategy.html"}

# Old URLs -> new homes (Cloudflare _redirects)
REDIRECTS = [
    ("/consulting.html", "/expertise.html"), ("/consulting/digital-transformation.html", "/expertise.html"),
    ("/consulting/scope-phasing.html", "/expertise/project-planning.html#scope-phasing"),
    ("/expertise/process-improvement.html", "/expertise/process-optimization.html"),
    ("/expertise/ai-consulting.html", "/expertise/ai-implementation.html"),
    ("/expertise/workflow-automation.html", "/expertise/business-process-automation.html"),
    ("/expertise/systems-audits.html", "/expertise.html#analyse"), ("/expertise/automation-data.html", "/expertise.html#automate"),
    ("/expertise/platforms-growth.html", "/expertise.html#grow"),
] + [(f"/consulting/{s}.html", f"/expertise/{s}.html") for s in ["business-analysis", "system-audits", "project-planning", "process-optimization", "ai-automation", "tech-advisory", "search-strategy"]]

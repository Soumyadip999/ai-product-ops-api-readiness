from __future__ import annotations
import csv, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
apps = list(csv.DictReader((ROOT / "apps.csv").open(encoding="utf-8-sig", newline="")))
verifications = list(csv.DictReader((ROOT / "verification.csv").open(encoding="utf-8-sig", newline="")))
checked = {r["app"]: r for r in verifications}
additional = json.loads((ROOT / "additional_findings.json").read_text(encoding="utf-8"))
category_blurbs = {
 "CRM and Sales":"customer relationship management, sales pipeline, and account data",
 "Support and Helpdesk":"customer support conversations, tickets, and service workflows",
 "Communications and Messaging":"business messaging, voice, and communications workflows",
 "Marketing Ads Email and Social":"campaign management, advertising, email, and social publishing",
 "Ecommerce":"online storefronts, catalogues, orders, and commerce operations",
 "Data SEO and Scraping":"web data collection, search intelligence, and enrichment",
 "Developer Infra and Data Platforms":"software development, cloud infrastructure, and data services",
 "Productivity and Project Management":"work management, documents, and team collaboration",
 "Finance and Fintech":"payments, banking data, accounting, and financial operations",
 "AI Research and Media-native":"AI-assisted research, meeting capture, and media workflows",
}
product_blurbs = {
"Salesforce":"Cloud CRM for sales, service, marketing, and customer data.",
"HubSpot":"Customer platform combining CRM, marketing, sales, service, and content tools.",
"Pipedrive":"Sales CRM centered on visual deal pipelines and activity tracking.",
"Attio":"Flexible CRM for relationship data, workflows, and sales teams.",
"Twenty":"Open-source CRM for contacts, companies, and sales workflows.",
"Podio":"Customizable work management platform built around apps and items.",
"Zoho CRM":"CRM for leads, deals, customer interactions, and sales automation.",
"Close":"Sales CRM with built-in calling, email, and sales engagement tools.",
"Copper":"CRM for managing customer relationships alongside Google Workspace.",
"DealCloud":"Relationship intelligence and deal management for financial services.",
"Zendesk":"Customer service platform for ticketing, messaging, and support operations.",
"Intercom":"Customer messaging platform for support, engagement, and AI-assisted service.",
"Freshdesk":"Helpdesk software for organizing support tickets and service teams.",
"Front":"Shared inbox and customer operations platform for collaborative support.",
"Pylon":"B2B customer support platform for account and service workflows.",
"LiveAgent":"Helpdesk suite with ticketing, live chat, and call center tools.",
"Plain":"B2B customer support platform built around shared inboxes and workflows.",
"Help Scout":"Customer support software with shared inbox, help center, and messaging.",
"Gorgias":"Customer service helpdesk tailored to ecommerce brands.",
"Gladly":"Customer service platform organizing support around people and conversations.",
"Slack":"Team messaging and collaboration platform with channels and apps.",
"Twilio":"Cloud communications APIs for messaging, voice, email, and verification.",
"Zoho Cliq":"Team chat and collaboration product in the Zoho workplace suite.",
"Lark (Larksuite)":"Workplace suite combining chat, documents, meetings, and collaboration.",
"Pumble":"Team messaging app with channels, direct messages, and collaboration.",
"Discord":"Community communication platform built around servers, channels, and voice.",
"Telegram":"Cloud messaging platform with bots, groups, and channels.",
"WhatsApp Business":"Business messaging tools for customer conversations on WhatsApp.",
"Aircall":"Cloud phone system and calling platform for sales and support teams.",
"Vonage":"Communications platform offering voice, messaging, and video APIs.",
"Google Ads":"Online advertising platform for campaigns across Google properties.",
"Meta Ads":"Advertising tools for campaigns across Facebook, Instagram, and Meta audiences.",
"LinkedIn Ads":"Advertising platform for reaching professional audiences on LinkedIn.",
"GoHighLevel":"Agency marketing and sales platform with CRM and automation tools.",
"Mailchimp":"Email marketing and audience platform for campaigns and automation.",
"Klaviyo":"Marketing automation platform for ecommerce email and SMS campaigns.",
"systeme.io":"Business platform for funnels, email marketing, courses, and sales.",
"Pinterest":"Visual discovery platform with publishing and advertising tools.",
"Threads (Meta)":"Text-based social network from Meta for publishing and conversations.",
"SendGrid":"Email delivery and marketing platform with transactional email APIs.",
"Shopify":"Commerce platform for online stores, products, orders, and payments.",
"WooCommerce":"Open-source ecommerce plugin and APIs for WordPress stores.",
"BigCommerce":"Hosted ecommerce platform for storefronts, catalogues, and orders.",
"Salesforce Commerce Cloud":"Enterprise commerce platform for digital storefronts and shopping journeys.",
"Magento (Adobe Commerce)":"Commerce platform for customizable online stores and digital operations.",
"Squarespace":"Website builder and commerce platform for websites, content, and stores.",
"Ecwid":"Ecommerce tools for adding online stores to websites and social channels.",
"Gumroad":"Platform for creators to sell digital products, memberships, and downloads.",
"Amazon Selling Partner":"APIs for sellers and vendors to manage Amazon marketplace operations.",
"Fanbasis":"Creator commerce platform for selling services, experiences, and digital products.",
"DataForSEO":"APIs providing search engine results and marketing data.",
"SE Ranking":"SEO platform for keyword research, rankings, audits, and competitor analysis.",
"Ahrefs":"SEO and marketing intelligence tools for backlinks, keywords, and content.",
"MrScraper":"Web scraping platform for extracting structured data from websites.",
"Apify":"Cloud platform for web scraping and browser automation actors.",
"Firecrawl":"Web data API for crawling sites and converting pages into usable content.",
"Bright Data":"Web data collection platform with proxies, scraping, and datasets.",
"Sherlock":"Open-source OSINT tool for finding profiles associated with usernames.",
"Waterfall.io":"B2B data platform for company intelligence and contact enrichment.",
"Clay":"Data enrichment and workflow platform for prospecting and GTM teams.",
"GitHub":"Code hosting and collaboration platform for repositories and development workflows.",
"Vercel":"Cloud platform for deploying and operating frontend applications.",
"Netlify":"Web development platform for building, deploying, and hosting websites.",
"Cloudflare":"Internet infrastructure platform for networking, security, and edge applications.",
"Supabase":"Backend platform providing Postgres database, authentication, storage, and APIs.",
"Neo4j":"Graph database platform for storing and querying connected data.",
"Snowflake":"Cloud data platform for warehousing, analytics, and data sharing.",
"MongoDB Atlas":"Managed cloud platform for MongoDB databases and data services.",
"Datadog":"Monitoring and observability platform for infrastructure, applications, and logs.",
"Sentry":"Error monitoring and performance tracing for software applications.",
"Notion":"Workspace for notes, documents, databases, and team knowledge.",
"Airtable":"Collaborative database and app platform built around flexible tables.",
"Linear":"Issue tracking and project management software for product teams.",
"Jira":"Project and issue tracking platform for software and business teams.",
"Asana":"Work management platform for tasks, projects, and team goals.",
"Monday.com":"Work operating system for projects, processes, and team collaboration.",
"ClickUp":"Work management suite for tasks, docs, goals, and project collaboration.",
"Coda":"Collaborative documents combining text, tables, and lightweight apps.",
"Smartsheet":"Spreadsheet-style work management for projects and operations.",
"Harvest":"Time tracking and invoicing software for teams and services businesses.",
"Stripe":"Payments and financial infrastructure APIs for internet businesses.",
"Plaid":"APIs connecting applications to financial accounts and banking data.",
"Binance":"Cryptocurrency exchange offering trading and digital asset services.",
"Paygent Connect":"Payment gateway services for accepting and processing transactions.",
"iPayX":"Payment and financial data APIs for transaction auditing and rates.",
"QuickBooks":"Accounting software for invoicing, expenses, and business finances.",
"Xero":"Cloud accounting platform for small businesses and advisors.",
"Brex":"Business finance platform for cards, expenses, and spend management.",
"Ramp":"Corporate cards and finance automation for company spending.",
"PitchBook":"Financial data and research platform for private and public markets.",
"NotebookLM":"AI research assistant that answers questions grounded in supplied sources.",
"Otter AI":"AI meeting assistant for transcription, summaries, and conversation notes.",
"Fathom":"AI meeting assistant for recording, transcription, and summaries.",
"Consensus":"AI research search engine for evidence in scientific papers.",
"Reducto":"Document processing APIs for extracting structured data from files.",
"Devin":"AI software engineering agent for coding and development tasks.",
"Higgsfield":"AI creative platform for generating and editing video content.",
"Mermaid CLI":"Command-line renderer for turning Mermaid diagrams into image files.",
"YouTube Transcript":"API service for retrieving transcript text and metadata from YouTube videos.",
"Grain":"AI meeting recording and insights platform for customer conversations.",
}
for a in apps:
    a["description"] = product_blurbs.get(a["app"], f'{a["app"]} supports {category_blurbs.get(a["category"], "business workflows")}.' )

facts = {
 "Salesforce": ["OAuth 2.0", "Mixed: free dev org; org admin setup", "REST API; broad CRM resources", "MCP: not independently checked", "Build; org setup is the main friction", "OAuth client creation policy changed in Spring 2026"],
 "HubSpot": ["OAuth 2.0; service key for account-level", "Mixed: account access required; Developer Tools access for keys", "Broad CRM APIs; platform features need project apps", "MCP: not independently checked", "Build; choose the current credential path", "Legacy private-app creation is being sunset"],
 "Google Ads": ["OAuth 2.0; Cloud project access", "Mixed: test self-serve; production Explorer access review", "Broad campaign/reporting API; REST and gRPC", "Google Ads MCP/agent skills linked in current docs", "Build; production access level is the gate", "Developer-token sunset changes old onboarding advice"],
 "Shopify": ["OAuth/token exchange", "Self-serve developer setup; merchant install and scopes", "Broad GraphQL Admin API; REST legacy surface", "MCP: not independently checked", "Build; scopes and protected customer data", "Admin API calls require access token and approved scopes"],
 "GitHub": ["PAT; GitHub App; OAuth App", "Self-serve; org permissions/SSO can intervene", "Broad REST API (+ GraphQL)", "MCP: not independently checked", "Build; least-privilege permissions", "Fine-grained tokens and organization SSO restrictions"],
 "Slack": ["OAuth 2.0; bot/user tokens", "Mixed: app self-serve; workspace install approval", "Broad Web API; scope-gated methods", "OAuth user-access flow compatible with MCP clients", "Build; scope/admin review", "Scopes are granted during workspace installation"],
 "Mailchimp": ["API key (own account); OAuth 2.0 (others)", "Self-serve account; user role bounds access", "REST Marketing API", "MCP: not independently checked", "Build; full-access API keys need careful handling", "OAuth is required for third-party account installs"],
 "Amazon Selling Partner": ["Login with Amazon OAuth 2.0; refresh token", "Mixed: private seller apps self-authorize; public apps list; seller plan/roles", "Broad REST APIs; sandbox", "MCP: not independently checked", "Conditional; account type, roles, and public listing", "Private/public registration paths differ"],
 "PitchBook": ["API key or auth token", "Gated: Direct Data request or existing client entitlement", "REST API; relational company/deal endpoints", "MCP: not independently checked", "Conditional; commercial access", "API access is arranged through Direct Data"],
 "NotebookLM": ["OAuth 2.0 (Gemini Notebook API preview)", "Limited preview; personal Google accounts only", "Notebook API preview; separate from Gemini model API", "Gemini Notebook API/MCP in early-access preview", "Conditional; preview and account restriction", "Current Google API docs contradict older 'no API' assumptions"],
 "Podio": ["OAuth 2.0; app token for single-app automation", "Self-serve client registration; user consent for OAuth; app token requires app access", "Broad REST API; items, apps, workspaces and more", "MCP: not checked", "Build; app-level access and rate limits", "Available on free and paid accounts; higher limits are paid add-on"],
 "Zendesk": ["OAuth 2.0 preferred; API tokens are being removed", "Mixed: verified account user; API enabled by admin; global OAuth for distributed apps", "REST APIs across ticketing, help center, chat, voice, CRM", "MCP: not checked", "Build; migrate token auth and require verified account", "Unused API tokens deactivate from Jul 2026; all tokens stop Apr 2027 per vendor notice"],
 "Aircall": ["Basic API ID/token for private use; OAuth for multi-customer apps", "Self-serve for own account; public marketplace OAuth requires approved tech partner", "Public REST API and webhooks", "MCP: not checked", "Conditional; public distribution has partner approval gate", "Vendor says OAuth is required for App Marketplace listing"],
 "HighLevel": ["Private Integration Token or OAuth 2.0; legacy API keys phasing out", "API access across plans; some endpoints need higher tier; partner/public app path uses OAuth", "Versioned REST APIs for contacts, conversations, calendars, workflows, payments", "MCP: not checked", "Build; use supported API version and check endpoint entitlement", "API v1 is end of support; legacy key generation being phased out"],
 "Klaviyo": ["Private API key for server-side; OAuth for tech partners; public key for client APIs", "Self-serve private keys for own account; OAuth app creation requires Owner/Admin/Manager", "REST server APIs plus client-side APIs", "MCP: not checked", "Build; role needed to create keys/apps; scope carefully", "Private key scopes cannot be edited after creation; public site ID is not private-data auth"],
 "Twilio": ["API key/secret preferred; Account SID/Auth Token also supported", "Self-serve console credentials; paid services/number provisioning may add account requirements", "Broad REST APIs across communications and platform resources", "MCP: not checked", "Build; account setup, region and product provisioning", "API keys are preferred and have standard/main/restricted types"],
 "Vercel": ["Bearer access token", "Self-serve token creation; team resources require team context and membership", "Broad REST API for deployments, projects, domains, env vars", "MCP: not checked", "Build; team scope and token permissions", "REST endpoints are under api.vercel.com"],
 "Adobe Commerce": ["PaaS: OAuth 1.0a integrations/tokens; SaaS: Adobe IMS OAuth 2", "Requires merchant Commerce instance; SaaS needs license and Adobe Developer Console/org admin", "REST and GraphQL; endpoints differ for PaaS vs SaaS", "MCP: not checked", "Conditional; deployment model changes auth and endpoint coverage", "Do not assume Magento PaaS token instructions apply to Commerce SaaS"],
 "Freshdesk": ["API key with Basic auth", "Account user API key; role and plan may affect endpoint availability", "REST API; JSON over HTTP", "MCP: not checked", "Build; account key and role/plan permissions", "Freshdesk developer API reference documents key-based authentication"],
 "Pipedrive": ["API token for own account; OAuth 2.0 for integrations", "Self-serve personal token; OAuth app for other accounts", "REST API across CRM objects", "MCP: not checked", "Build; token is user/account bound; authorize least scope", "Personal API token and OAuth serve different integration models"],
 "WooCommerce": ["Consumer key/secret; Basic auth over HTTPS or OAuth 1.0a", "Self-serve keys generated by store administrator; requires store access", "REST API for products, orders, customers and store resources", "MCP: not checked", "Build; merchant creates key and grants read/write permissions", "HTTPS required for Basic auth; OAuth 1.0a can be used for HTTP"],
 "Magento (Adobe Commerce)": ["OAuth 1.0a integration or bearer admin/customer tokens; SaaS uses IMS OAuth", "Merchant/admin configuration; SaaS requires licensed tenant and Developer Console access", "REST and GraphQL; surface varies by PaaS/SaaS deployment", "MCP: not checked", "Conditional; deployment model and ACL/role permissions", "Same product family has materially different SaaS and PaaS API/auth flows"],
 "QuickBooks": ["OAuth 2.0 authorization code", "Self-serve developer app and sandbox; production credentials require questionnaire approval; company owner authorizes", "QuickBooks Online Accounting REST API; sandbox and production environments", "Intuit docs include MCP onboarding assistance", "Conditional; production approval and user consent", "Production credentials are a separate gate from sandbox development"],
 "Plaid": ["Client ID + environment-specific secret; product-specific Link/token flows", "Self-serve sandbox; production access and products/institutions can require approval", "REST API for financial data products; Sandbox and Production environments", "MCP: not checked", "Conditional; production access and financial data use case approval", "Sandbox credentials and production capabilities differ"],
 "Xero": ["OAuth 2.0 auth code or PKCE; paid Custom Connections use client credentials", "Self-serve developer app and demo company; tenant owner authorizes; higher connection limits/tier may cost", "REST APIs for Accounting and related products; tenant-scoped access", "Xero MCP mentioned in current developer FAQs; exact scope not audited", "Build; tenant consent and tier limits", "OAuth 1.0a is being deprecated; new integrations require OAuth 2.0"],
 "Stripe": ["API keys: publishable/secret/restricted; test and live modes", "Self-serve dashboard keys; live mode requires activated Stripe account and business verification as applicable", "REST API across payments, billing, Connect and other products", "MCP: not checked", "Build; live account readiness and key permissions", "Test and live data are isolated and use separate keys"],
 "Salesforce Commerce Cloud": ["OAuth 2.1 via SLAS for Shopper APIs; Account Manager token for Admin APIs", "Requires B2C Commerce instance and organization admin to set up SLAS/API clients", "Salesforce Commerce API REST surface: Shopper and Admin APIs; SCAPI/OCAPI", "MCP: not checked", "Conditional; client scopes, tenant/site binding, and deployment access", "Shopper and Admin APIs use different auth setup; access token is site/instance-scoped"],
 "Google Ads": ["OAuth 2.0; Cloud project access", "Mixed: test self-serve; production Explorer access review", "Broad campaign/reporting API; REST and gRPC", "Google Ads MCP/agent skills linked in current docs", "Build; production access level is the gate", "Developer-token sunset changes old onboarding advice"],
 "Salesforce": ["OAuth 2.0", "Mixed: free dev org; org admin setup", "REST API; broad CRM resources", "MCP: not independently checked", "Build; org setup is the main friction", "OAuth client creation policy changed in Spring 2026"],
}

evidence = {
 "Podio": "https://developers.podio.com/authentication",
 "Zendesk": "https://developer.zendesk.com/api-reference/introduction/security-and-auth/",
 "Aircall": "https://developer.aircall.io/docs/authentication",
 "HighLevel": "https://help.gohighlevel.com/support/solutions/articles/48001060529-highlevel-api-documentation",
 "Klaviyo": "https://developers.klaviyo.com/en/docs/authenticate_",
 "Twilio": "https://www.twilio.com/docs/iam/api-keys",
 "Vercel": "https://vercel.com/docs/rest-api",
 "Adobe Commerce": "https://developer.adobe.com/commerce/webapi/rest/",
 "Freshdesk": "https://developers.freshdesk.com/api/",
 "Pipedrive": "https://pipedrive.readme.io/docs/core-api-concepts-authentication",
 "WooCommerce": "https://developer.woocommerce.com/docs/apis/rest-api/authentication/",
 "Magento (Adobe Commerce)": "https://developer.adobe.com/commerce/webapi/rest/",
 "QuickBooks": "https://developer.intuit.com/app/developer/qbo/docs/develop/authentication-and-authorization/oauth-2.0",
 "Plaid": "https://plaid.com/docs/quickstart/",
 "Xero": "https://developer.xero.com/documentation/guides/oauth2/overview",
 "Stripe": "https://docs.stripe.com/keys?locale=es-419",
 "Salesforce Commerce Cloud": "https://developer.salesforce.com/docs/commerce/commerce-api/guide/scapi-get-started.html",
}
for item in additional:
    facts[item["app"]] = [item[k] for k in ("auth", "access", "surface", "mcp", "build", "note")]
    evidence[item["app"]] = item["source"]

rows = []
for a in apps:
    f = facts.get(a["app"])
    v = checked.get(a["app"])
    rows.append({
        **a,
        "status": "Checked" if f else "Queued",
        "source": (v["evidence_url"] if v else evidence.get(a["app"], a["website_hint"])),
        "auth": f[0] if f else "Awaiting agent research",
        "access": f[1] if f else "Awaiting evidence",
        "surface": f[2] if f else "Awaiting evidence",
        "mcp": f[3] if f else "Awaiting evidence",
        "build": f[4] if f else "Unrated",
        "note": f[5] if f else "Official source lead only; run the agent to fill this row.",
        "first": v["first_pass"] if v else "—",
        "correction": v["verified_correction"] if v else "—",
    })

payload = json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")
with (ROOT / "research-matrix.csv").open("w", encoding="utf-8-sig", newline="") as f:
    fields = ["id", "app", "category", "description", "status", "auth", "access", "surface", "mcp", "build", "source", "note"]
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows({k: r[k] for k in fields} for r in rows)
checked_rows = [r for r in rows if r["status"] == "Checked"]
def mentions(row, pattern):
    return bool(re.search(pattern, " ".join(row[k] for k in ("auth", "access", "surface", "mcp", "build", "note")).lower()))
oauth_n = sum(mentions(r, r"\boauth\b") for r in rows)
key_token_n = sum(mentions(r, r"\b(api |access |personal )?(key|token|pat)\b") for r in rows)
both_auth_n = sum(mentions(r, r"\boauth\b") and mentions(r, r"\b(api |access |personal )?(key|token|pat)\b") for r in rows)
scope_n = sum(mentions(r, r"scope|permission") for r in rows)
admin_n = sum(mentions(r, r"admin|role|owner") for r in rows)
approval_n = sum(mentions(r, r"approval|review|gated|gate") for r in rows)
entitlement_n = sum(mentions(r, r"plan|paid|entitlement|commercial") for r in rows)
conditional_n = sum(r["build"].lower().startswith("conditional") for r in rows)
build_labeled_n = sum(r["build"].lower().startswith("build") for r in rows)
gate_pattern = r"approval|review|gated|gate|limited preview|production access|requires? |admin|role|entitlement|paid|commercial|restricted"
selfserve_pattern = r"self-serve|self client|self-client|free account|self authorize"
category_rows = []
for category in dict.fromkeys(a["category"] for a in apps):
    subset = [r for r in rows if r["category"] == category]
    selfserve = sum(mentions(r, selfserve_pattern) for r in subset)
    gate = sum(mentions(r, gate_pattern) for r in subset)
    both = sum(mentions(r, selfserve_pattern) and mentions(r, gate_pattern) for r in subset)
    category_rows.append(f"<tr><td>{category}</td><td>{len(subset)}</td><td>{selfserve}</td><td>{gate}</td><td>{both}</td></tr>")
category_table = "".join(category_rows)
html = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="A source-linked research pipeline and verification case study for 100 SaaS and API products."><title>100 APIs, one research loop</title>
<style>
:root{--bg:#0b1014;--panel:#111a20;--panel2:#16232a;--ink:#edf5f2;--muted:#9aacae;--line:#2b3b40;--mint:#a7f3d0;--lime:#d7f36b;--amber:#ffd27d;--red:#ff9e8e;--blue:#92cfff;--font:Inter,ui-sans-serif,system-ui,-apple-system,Segoe UI,sans-serif}*{box-sizing:border-box}body{margin:0;background:radial-gradient(1000px 500px at 85% -10%,#203b3d 0,transparent 60%),var(--bg);color:var(--ink);font:15px/1.55 var(--font)}a{color:var(--mint);text-decoration-thickness:1px;text-underline-offset:3px}a:hover{color:var(--lime)}.wrap{max-width:1200px;margin:auto;padding:28px 34px 70px}.eyebrow{color:var(--lime);font-size:12px;letter-spacing:.16em;text-transform:uppercase;font-weight:700}.top{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--line);padding:8px 0 18px}.top .stamp{color:var(--muted);font-size:12px}.hero{padding:56px 0 30px;max-width:900px}.hero h1{font-size:clamp(36px,6vw,66px);line-height:1.03;letter-spacing:-.045em;margin:10px 0 16px;max-width:850px}.hero h1 span{color:var(--lime)}.hero p{font-size:18px;color:#c0cdca;max-width:770px;margin:0}.hero-note{margin-top:20px;padding:12px 16px;border-left:3px solid var(--amber);background:#241f16;color:#eedbb2;max-width:880px;font-size:14px}.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:24px 0 42px}.stat,.panel,.insight,.step,.audit{background:linear-gradient(145deg,var(--panel),#0f171c);border:1px solid var(--line);border-radius:14px}.stat{padding:16px 18px}.stat b{display:block;font-size:30px;line-height:1.1;color:var(--lime);letter-spacing:-.04em}.stat span{font-size:12px;color:var(--muted)}section{margin-top:42px}h2{font-size:23px;letter-spacing:-.025em;margin:0 0 14px}h3{font-size:16px;margin:0 0 8px}.sub{color:var(--muted);margin:-6px 0 18px;max-width:800px}.insights{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.insight{padding:18px 19px;min-height:170px}.tag{display:inline-flex;border:1px solid #46625b;color:var(--mint);border-radius:30px;padding:3px 8px;font-size:11px;margin-bottom:10px}.insight p,.step p,.audit p{margin:0;color:#b6c5c3;font-size:13px}.two{display:grid;grid-template-columns:1.15fr .85fr;gap:14px}.panel{padding:21px}.flow{display:grid;grid-template-columns:repeat(4,1fr);gap:9px;margin-top:14px}.step{padding:13px;border-radius:10px;background:#152127}.step b{display:block;color:var(--lime);font-size:12px;letter-spacing:.1em;margin-bottom:6px}.step strong{display:block;font-size:13px;margin-bottom:4px}.callout{border-left:2px solid var(--blue);padding-left:13px;margin-top:15px;color:#bdcccd;font-size:13px}.audit-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}.audit{padding:15px}.audit h3{display:flex;gap:8px;align-items:center}.audit .state{font-size:10px;color:var(--lime);border:1px solid #46625b;border-radius:20px;padding:2px 7px;font-weight:500}.audit .before{color:#f6c4a1;margin:9px 0 5px}.audit .after{color:#d5e8dd;margin:0 0 8px}.toolbar{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:16px 0}.toolbar input,.toolbar select{background:#101a1e;border:1px solid #34484c;color:var(--ink);padding:10px 12px;border-radius:8px;font:inherit}.toolbar input{min-width:250px;flex:1}.toolbar select{min-width:210px}.toolbar .count{color:var(--muted);font-size:12px;margin-left:auto}.tablewrap{overflow:auto;border:1px solid var(--line);border-radius:12px;background:#0f171b}table{border-collapse:collapse;width:100%;min-width:1040px;font-size:12px}thead{position:sticky;top:0;background:#172329;z-index:1}th{text-align:left;color:#aabbb8;font-weight:600;text-transform:uppercase;letter-spacing:.06em;font-size:10px;padding:11px;border-bottom:1px solid var(--line)}td{padding:12px 11px;vertical-align:top;border-bottom:1px solid #26353a;color:#c4d1ce}tr:last-child td{border-bottom:0}td:first-child{font-weight:650;color:#f1f5f4;min-width:155px}td:nth-child(2){min-width:130px}td:nth-child(3){min-width:180px}td:nth-child(4){min-width:190px}td:nth-child(5){min-width:165px}.badge{display:inline-block;border:1px solid #46625b;color:var(--mint);border-radius:20px;padding:2px 7px;font-size:10px}.badge.pending{border-color:#6d5532;color:var(--amber)}.small{font-size:11px;color:var(--muted)}.method{margin-bottom:8px}.download{display:inline-block;border:1px solid #40545a;border-radius:8px;padding:8px 11px;text-decoration:none;font-size:12px;margin:4px 6px 0 0}.foot{border-top:1px solid var(--line);margin-top:44px;padding-top:18px;color:var(--muted);font-size:12px;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}.mono{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;background:#0b1114;padding:2px 5px;border-radius:4px;color:#d7e7df}.notice{font-size:12px;color:#8fa2a1}.pill{border:1px solid var(--line);border-radius:99px;padding:4px 9px;color:var(--muted);font-size:11px}
@media(max-width:820px){.wrap{padding:18px}.stats{grid-template-columns:repeat(2,1fr)}.insights,.two{grid-template-columns:1fr}.flow{grid-template-columns:repeat(2,1fr)}.audit-grid{grid-template-columns:1fr}.hero{padding-top:38px}}
</style></head><body><div class="wrap">
<div class="top"><div class="eyebrow">Product operations · API readiness</div><div class="stamp">Research cut · 16 Dec 2026</div></div>
<header class="hero"><div class="eyebrow">100 apps · one repeatable research loop</div><h1>The API is rarely the blocker.<br><span>Access is.</span></h1><p>Across the inventory, common friction signals are user consent, admin permissions, production review, and commercial entitlement. These are matrix patterns; independent manual verification covers a separate 10-app sample.</p><div class="hero-note"><strong>Research status:</strong> 100/100 rows contain source-linked profiles; 10/100 were independently audited against a recorded first-pass answer. The research agent is implemented but was not run end to end here. The remaining 90 rows are outside the manual accuracy sample.</div></header>
<div class="stats"><div class="stat"><b>100</b><span>apps in the assignment list</span></div><div class="stat"><b>__CHECKED__</b><span>source-linked profile rows</span></div><div class="stat"><b>__QUEUED__</b><span>rows outside manual audit</span></div><div class="stat"><b>4 → 10</b><span>manual first-pass exact matches, then checked, in the 10-row audited sample</span></div></div>
<section><h2>Inventory patterns across 100 rows</h2><p class="sub">The counts below describe phrases and verdicts in the curated matrix, not a statistical estimate of actual vendor onboarding outcomes. Manual verification is the separate 10-app sample.</p><div class="insights">
<article class="insight"><span class="tag">01 · Auth signals · 100 rows</span><h3>OAuth and API credentials often coexist</h3><p>OAuth appears in __OAUTH_N__ of 100 auth summaries; API key/token language appears in __KEY_N__. __BOTH_N__ mention both, so credential choice often depends on whether the build is own-account automation or a customer-installed integration.</p></article>
<article class="insight"><span class="tag">02 · Access phrases · 100 rows</span><h3>Self-serve paths still meet gates</h3><p>Across categories, matrix entries mention a self-serve route alongside explicit gate terms such as admin role, review, paid plan, or entitlement. Counts are overlapping phrase signals in the 100-row matrix, not audited pass rates. See category breakdown below.</p></article>
<article class="insight"><span class="tag">03 · Buildability labels · 100 rows</span><h3>35 are conditional; friction repeats</h3><p>__CONDITIONAL_N__ rows carry a Conditional buildability verdict and __BUILD_N__ are labeled Build. Scope/permission language appears in __SCOPE_N__; admin/role/owner language in __ADMIN_N__; plan or commercial entitlement in __ENTITLEMENT_N__. These categories overlap.</p></article>
<section><h2>Access signals by category</h2><p class="sub">Rows count whether the access field mentions a self-serve route and/or common gate terms. Categories overlap: a product can support self-service and still need admin consent, a paid plan, or production review. This is a text classification of the matrix, not a measure of actual onboarding success.</p><div class="tablewrap"><table style="min-width:760px"><thead><tr><th>Category</th><th>Apps</th><th>Self-serve phrase</th><th>Gate phrase</th><th>Both</th></tr></thead><tbody>__CATEGORY_ROWS__</tbody></table></div><p class="notice">Aggregate inventory signals: OAuth __OAUTH_N__/100; API key/token __KEY_N__/100; explicit approval/review __APPROVAL_N__/100; Conditional verdict __CONDITIONAL_N__/100. Patterns are descriptive of this curated matrix; the manual accuracy check is the separate 10-app sample.</p></section>
</div></section>
<section class="two"><article class="panel"><h2>Agent workflow</h2><p class="sub">A source-first research pass with checkpointing and a human review queue.</p><div class="flow"><div class="step"><b>01</b><strong>Seed</strong><p>Load app, category, and official-doc lead from the assignment.</p></div><div class="step"><b>02</b><strong>Search</strong><p>Search official docs/changelogs for auth, onboarding, API surface, MCP.</p></div><div class="step"><b>03</b><strong>Structure</strong><p>Return strict JSON with evidence URLs, confidence, and unknowns.</p></div><div class="step"><b>04</b><strong>Verify</strong><p>Compare stratified sample; resolve conflicts and update the row.</p></div></div><div class="callout"><strong>Human needed:</strong> resolve old-vs-new docs, separate developer credentials from customer authorization, and decide when “product has an API” does not mean “this product has a public API.” Example: the Gemini Notebook API preview is not interchangeable with the consumer NotebookLM product.</div></article><article class="panel"><h2>Runnable proof</h2><p>The included research agent uses the OpenAI Responses API web-search tool, enforces a JSON schema, saves after each five-app batch, retries transient failures, and leaves missing evidence as <em>Unknown</em>.</p><p style="margin:13px 0 6px"><span class="mono">pip install -r requirements.txt</span></p><p style="margin:0"><span class="mono">$env:OPENAI_API_KEY="…"</span></p><p style="margin:8px 0 0"><span class="mono">python research_agent.py --input apps.csv --output findings.json</span></p><div class="callout">The full run makes 20 web-search-enabled model requests at batch size 5. API and search usage may be billed by the account used to run it. This deliverable includes the trigger and checkpoint pipeline; it does not claim that this workspace ran all 100 API calls.</div><a class="download" href="research_agent.py" download>Research agent</a><a class="download" href="apps.csv" download>100-app input CSV</a><a class="download" href="research-matrix.csv" download>Research matrix CSV</a><a class="download" href="verification.csv" download>Audit notes CSV</a><a class="download" href="README.md" download>Run instructions</a></article></section>
<section><h2>Verification loop · 10-row stratified sample</h2><p class="sub">The manual pre-check pass was scored as an exact match only when its main auth, onboarding gate, and API availability call all matched the docs. It matched 4/10 rows. Opening current first-party docs corrected outdated or over-broad answers: 10/10 exact on this small, deliberately difficult sample. This is not an accuracy estimate for the remaining 90.</p><div class="audit-grid" id="audits"></div></section>
<section><h2>100-app evidence matrix</h2><p class="sub">Filter the full inventory. Checked rows link to the exact source reviewed; queued rows retain the assignment’s official lead and are intentionally blank on conclusions.</p><div class="toolbar"><input id="q" type="search" placeholder="Search app, category, auth, blocker…" aria-label="Search apps"><select id="cat" aria-label="Filter by category"><option value="">All categories</option></select><select id="state" aria-label="Filter by research status"><option value="">All statuses</option><option>Checked</option><option>Queued</option></select><span id="count" class="count"></span></div><div class="tablewrap"><table><thead><tr><th>App / category / description</th><th>Auth method</th><th>Self-serve / gated</th><th>API surface</th><th>MCP status</th><th>Buildability</th><th>Evidence / note</th></tr></thead><tbody id="rows"></tbody></table></div></section>
<section class="panel"><h2>What changed in verification</h2><p class="sub">These are the corrections that would have been missed by reusing an old connector spreadsheet or stopping at a search snippet.</p><ul style="color:#c2cfcc;font-size:13px;padding-left:19px"><li><strong>Google Ads:</strong> docs announce a September 2026 developer-token sunset. Test access is available through Cloud; production uses Explorer access review. The old “developer token required” flow is stale.</li><li><strong>HubSpot:</strong> service keys are the current account-level path; legacy private-app creation is being disabled on a staged timeline.</li><li><strong>Salesforce:</strong> new connected-app creation is restricted from Spring 2026; external client apps are the recommended route.</li><li><strong>NotebookLM:</strong> Google now documents a Gemini Notebook API in public preview with OAuth, but personal Google Account restriction and product naming need a human distinction.</li><li><strong>PitchBook:</strong> the API is real and RESTful, but API access is arranged through Direct Data or an existing client entitlement.</li></ul><p class="notice">Access rules and previews change. The included agent keeps source URLs and timestamps in its output so this matrix can be refreshed before submission.</p></section>
<div class="foot"><span>Built from the assignment’s 100-app list · Evidence-first, cautious classifications</span><span>Prepared 16 Dec 2026 · Local HTML and runnable source included</span></div>
</div><script>
const rows = __DATA__;
const checks = rows.filter(x=>x.status==='Checked');
const audits = document.getElementById('audits');
audits.innerHTML = checks.filter(x=>x.first!=='—').map(x=>`<article class="audit"><h3>${esc(x.app)} <span class="state">DOC CHECKED</span></h3><p class="before"><b>Pass 1:</b> ${esc(x.first)}</p><p class="after"><b>Verified:</b> ${esc(x.correction)}</p><a href="${esc(x.source)}" target="_blank" rel="noreferrer">Open source ↗</a></article>`).join('');
const cat = document.getElementById('cat'); [...new Set(rows.map(x=>x.category))].forEach(c=>{const o=document.createElement('option');o.value=c;o.textContent=c;cat.append(o)});
const body=document.getElementById('rows'), q=document.getElementById('q'), state=document.getElementById('state'), count=document.getElementById('count');
function esc(v){return String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function render(){let term=q.value.toLowerCase(), c=cat.value, s=state.value;let shown=rows.filter(x=>(!c||x.category===c)&&(!s||x.status===s)&&(!term||[x.app,x.category,x.description,x.auth,x.access,x.surface,x.mcp,x.build,x.note].join(' ').toLowerCase().includes(term)));count.textContent=`${shown.length} of ${rows.length} apps`;body.innerHTML=shown.map(x=>`<tr><td>${esc(x.app)}<div class="small">${esc(x.category)} · <span class="badge ${x.status==='Queued'?'pending':''}">${x.status}</span></div></td><td>${esc(x.auth)}</td><td>${esc(x.access)}</td><td>${esc(x.surface)}</td><td>${esc(x.mcp)}</td><td>${esc(x.build)}</td><td><a href="${esc(x.source)}" target="_blank" rel="noreferrer">${x.status==='Checked'?'Reviewed docs':'Open source lead'} ↗</a><div class="small">${esc(x.note)}</div></td></tr>`).join('')}
q.addEventListener('input',render);cat.addEventListener('change',render);state.addEventListener('change',render);render();
</script></body></html>'''.replace("__DATA__", payload).replace("__CHECKED__", str(len(checked_rows))).replace("__QUEUED__", str(len(rows)-len(checked))).replace("__OAUTH_N__", str(oauth_n)).replace("__KEY_N__", str(key_token_n)).replace("__BOTH_N__", str(both_auth_n)).replace("__CONDITIONAL_N__", str(conditional_n)).replace("__BUILD_N__", str(build_labeled_n)).replace("__SCOPE_N__", str(scope_n)).replace("__ADMIN_N__", str(admin_n)).replace("__ENTITLEMENT_N__", str(entitlement_n)).replace("__APPROVAL_N__", str(approval_n)).replace("__CATEGORY_ROWS__", category_table)
(ROOT / "case-study.html").write_text(html, encoding="utf-8")
print(f"Wrote {ROOT / 'case-study.html'} with {len(rows)} app rows and {len(checked)} audit records")




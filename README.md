<img src="site-pages/assets/logo.svg" width="88" height="88" alt="">

# AI skills for every role: ready-to-use Claude Agent Skills and ChatGPT prompts for developers, teachers, mechanics, managers and more

A free library of practical AI skills organised by job role. Each skill is a concrete, repeatable task (a test plan from a user story, a lesson plan with differentiation, a diagnostic plan from a vehicle symptom, a reply to a negative review) written two ways:

- **`SKILL.md`**: an [Agent Skill](https://agentskills.io/specification) that Claude loads automatically when your request matches.
- **`PROMPT.md`**: the same skill as one copy-paste prompt for ChatGPT, Gemini, Claude or any other assistant.

Every skill tells the assistant what to ask you for, the steps to follow, the output to produce, and where to stop. It includes a short worked example and its limits. The skills are written to help people do their work well and safely: they ask for missing facts instead of inventing them, flag uncertainty, keep personal data out, and hand over to a qualified professional where that matters.

Browse the website: **https://invincible2511.github.io/ai-skills-library/**

## Contents

- [Skills by role](#skills-by-role)
- [Easiest: use all skills with Titrate](#easiest-use-all-skills-with-titrate)
- [How to use with Claude](#how-to-use-with-claude)
- [How to use with ChatGPT, Gemini or other assistants](#how-to-use-with-chatgpt-gemini-or-other-assistants)
- [Curated skills](#curated-skills)
- [Agents](#agents)
- [Repository layout](#repository-layout)
- [Contributing](#contributing)
- [Safety](#safety)
- [Licence](#licence)

## Skills by role

<!-- skills-index:start -->
| Role | Skills |
|------|--------|
| [General](skills/general/README.md) | [Checking AI output](skills/general/checking-ai-output/SKILL.md), [Drafting difficult emails](skills/general/drafting-difficult-emails/SKILL.md), [Making decisions with trade-offs](skills/general/making-decisions-with-tradeoffs/SKILL.md), [Planning a realistic week](skills/general/planning-a-realistic-week/SKILL.md), [Summarising long documents](skills/general/summarising-long-documents/SKILL.md) |
| [Software developer](skills/software-developer/README.md) | [Debugging systematically](skills/software-developer/debugging-systematically/SKILL.md), [Delivering a change](skills/software-developer/delivering-a-change/SKILL.md), [Explaining unfamiliar code](skills/software-developer/explaining-unfamiliar-code/SKILL.md), [Reviewing code changes](skills/software-developer/reviewing-code-changes/SKILL.md), [Setting service level objectives](skills/software-developer/setting-service-level-objectives/SKILL.md), [Shipping a pull request](skills/software-developer/shipping-a-pull-request/SKILL.md), [Writing incident postmortems](skills/software-developer/writing-incident-postmortems/SKILL.md), [Writing technical design docs](skills/software-developer/writing-technical-design-docs/SKILL.md) |
| [QA tester](skills/qa-tester/README.md) | [Planning exploratory testing sessions](skills/qa-tester/planning-exploratory-testing-sessions/SKILL.md), [Writing bug reports](skills/qa-tester/writing-bug-reports/SKILL.md), [Writing test cases from user stories](skills/qa-tester/writing-test-cases-from-user-stories/SKILL.md) |
| [Product manager](skills/product-manager/README.md) | [Planning user interviews](skills/product-manager/planning-user-interviews/SKILL.md), [Prioritising the backlog](skills/product-manager/prioritising-the-backlog/SKILL.md), [Synthesising customer feedback](skills/product-manager/synthesising-customer-feedback/SKILL.md), [Writing product requirements](skills/product-manager/writing-product-requirements/SKILL.md) |
| [Engineering and people manager](skills/people-manager/README.md) | [Giving difficult feedback](skills/people-manager/giving-difficult-feedback/SKILL.md), [Preparing one-on-one meetings](skills/people-manager/preparing-one-on-one-meetings/SKILL.md), [Writing performance reviews](skills/people-manager/writing-performance-reviews/SKILL.md) |
| [Designer and artist](skills/designer-artist/README.md) | [Presenting design rationale](skills/designer-artist/presenting-design-rationale/SKILL.md), [Running design critiques](skills/designer-artist/running-design-critiques/SKILL.md), [Writing creative briefs](skills/designer-artist/writing-creative-briefs/SKILL.md), [Writing interface microcopy](skills/designer-artist/writing-interface-microcopy/SKILL.md) |
| [Writer and content creator](skills/writer-content-creator/README.md) | [Editing for clarity](skills/writer-content-creator/editing-for-clarity/SKILL.md), [Editing out AI writing patterns](skills/writer-content-creator/editing-out-ai-writing-patterns/SKILL.md), [Outlining articles](skills/writer-content-creator/outlining-articles/SKILL.md), [Repurposing content across channels](skills/writer-content-creator/repurposing-content-across-channels/SKILL.md) |
| [Teacher](skills/teacher/README.md) | [Adapting texts for reading levels](skills/teacher/adapting-texts-for-reading-levels/SKILL.md), [Creating assessment rubrics](skills/teacher/creating-assessment-rubrics/SKILL.md), [Planning differentiated lessons](skills/teacher/planning-differentiated-lessons/SKILL.md), [Writing parent communications](skills/teacher/writing-parent-communications/SKILL.md), [Writing quiz questions](skills/teacher/writing-quiz-questions/SKILL.md) |
| [Student](skills/student/README.md) | [Making exam study plans](skills/student/making-exam-study-plans/SKILL.md), [Practising with self-test questions](skills/student/practising-with-self-test-questions/SKILL.md), [Understanding difficult concepts](skills/student/understanding-difficult-concepts/SKILL.md) |
| [Job seeker](skills/job-seeker/README.md) | [Negotiating job offers](skills/job-seeker/negotiating-job-offers/SKILL.md), [Preparing for interviews](skills/job-seeker/preparing-for-interviews/SKILL.md), [Tailoring resume bullets](skills/job-seeker/tailoring-resume-bullets/SKILL.md), [Writing cover letters](skills/job-seeker/writing-cover-letters/SKILL.md) |
| [Small business owner](skills/small-business-owner/README.md) | [Chasing overdue invoices](skills/small-business-owner/chasing-overdue-invoices/SKILL.md), [Replying to negative reviews](skills/small-business-owner/replying-to-negative-reviews/SKILL.md), [Writing customer policies](skills/small-business-owner/writing-customer-policies/SKILL.md), [Writing standard operating procedures](skills/small-business-owner/writing-standard-operating-procedures/SKILL.md) |
| [Sales and marketing](skills/sales-marketing/README.md) | [Handling sales objections](skills/sales-marketing/handling-sales-objections/SKILL.md), [Preparing discovery calls](skills/sales-marketing/preparing-discovery-calls/SKILL.md), [Writing ad copy variants](skills/sales-marketing/writing-ad-copy-variants/SKILL.md), [Writing cold outreach](skills/sales-marketing/writing-cold-outreach/SKILL.md) |
| [Customer support](skills/customer-support/README.md) | [De-escalating upset customers](skills/customer-support/de-escalating-upset-customers/SKILL.md), [Drafting support replies](skills/customer-support/drafting-support-replies/SKILL.md), [Summarising tickets for escalation](skills/customer-support/summarising-tickets-for-escalation/SKILL.md), [Writing help centre articles](skills/customer-support/writing-help-centre-articles/SKILL.md) |
| [Mechanic and automotive technician](skills/mechanic-automotive/README.md) | [Diagnosing vehicle symptoms](skills/mechanic-automotive/diagnosing-vehicle-symptoms/SKILL.md), [Explaining repairs to customers](skills/mechanic-automotive/explaining-repairs-to-customers/SKILL.md), [Interpreting diagnostic trouble codes](skills/mechanic-automotive/interpreting-diagnostic-trouble-codes/SKILL.md), [Writing repair orders](skills/mechanic-automotive/writing-repair-orders/SKILL.md) |
| [Electrician and trades](skills/electrician-trades/README.md) | [Planning electrical troubleshooting](skills/electrician-trades/planning-electrical-troubleshooting/SKILL.md), [Preparing material takeoffs](skills/electrician-trades/preparing-material-takeoffs/SKILL.md), [Writing customer quotes](skills/electrician-trades/writing-customer-quotes/SKILL.md), [Writing job safety briefings](skills/electrician-trades/writing-job-safety-briefings/SKILL.md) |
| [Healthcare administrator](skills/healthcare-admin/README.md) | [Drafting patient communications](skills/healthcare-admin/drafting-patient-communications/SKILL.md), [Explaining billing statements](skills/healthcare-admin/explaining-billing-statements/SKILL.md), [Preparing prior authorisation letters](skills/healthcare-admin/preparing-prior-authorisation-letters/SKILL.md), [Writing front-desk procedures](skills/healthcare-admin/writing-front-desk-procedures/SKILL.md) |
| [Finance and accounting clerk](skills/finance-accounting-clerk/README.md) | [Categorising transactions](skills/finance-accounting-clerk/categorising-transactions/SKILL.md), [Preparing month-end close checklists](skills/finance-accounting-clerk/preparing-month-end-close-checklists/SKILL.md), [Reconciling bank accounts](skills/finance-accounting-clerk/reconciling-bank-accounts/SKILL.md), [Writing spreadsheet formulas](skills/finance-accounting-clerk/writing-spreadsheet-formulas/SKILL.md) |
| [Researcher](skills/researcher/README.md) | [Designing survey questionnaires](skills/researcher/designing-survey-questionnaires/SKILL.md), [Planning data analysis](skills/researcher/planning-data-analysis/SKILL.md), [Responding to peer review](skills/researcher/responding-to-peer-review/SKILL.md), [Structuring literature reviews](skills/researcher/structuring-literature-reviews/SKILL.md) |
| [Paralegal and legal assistant](skills/legal-assistant/README.md) | [Building case chronologies](skills/legal-assistant/building-case-chronologies/SKILL.md), [Drafting client status letters](skills/legal-assistant/drafting-client-status-letters/SKILL.md), [Indexing case documents](skills/legal-assistant/indexing-case-documents/SKILL.md), [Summarising deposition transcripts](skills/legal-assistant/summarising-deposition-transcripts/SKILL.md) |
| [HR and recruiting](skills/hr-recruiter/README.md) | [Answering employee policy questions](skills/hr-recruiter/answering-employee-policy-questions/SKILL.md), [Planning new hire onboarding](skills/hr-recruiter/planning-new-hire-onboarding/SKILL.md), [Preparing structured interview guides](skills/hr-recruiter/preparing-structured-interview-guides/SKILL.md), [Writing job descriptions](skills/hr-recruiter/writing-job-descriptions/SKILL.md) |
| [Office administrator](skills/office-administrator/README.md) | [Comparing supplier quotes](skills/office-administrator/comparing-supplier-quotes/SKILL.md), [Organising shared files](skills/office-administrator/organising-shared-files/SKILL.md), [Planning business travel](skills/office-administrator/planning-business-travel/SKILL.md), [Writing meeting minutes](skills/office-administrator/writing-meeting-minutes/SKILL.md) |
| [Data analyst](skills/data-analyst/README.md) | [Cleaning messy data](skills/data-analyst/cleaning-messy-data/SKILL.md), [Defining business metrics](skills/data-analyst/defining-business-metrics/SKILL.md), [Investigating metric changes](skills/data-analyst/investigating-metric-changes/SKILL.md), [Presenting data findings](skills/data-analyst/presenting-data-findings/SKILL.md) |
<!-- skills-index:end -->

Each role folder has its own README with a one-line summary of every skill.

## Easiest: use all skills with Titrate

[Titrate](https://github.com/invincible2511/titrate) installs every skill here in one step and connects them to Claude Code, Cursor, VS Code, OpenCode, Claude Desktop, Windsurf, Gemini CLI and Codex. Instead of listing every skill in each session (about 13,500 tokens), its local router points the AI to a skill only when a request needs one. It is free, needs no account and sends nothing anywhere.

```bash
uv tool install "titrate-ai[mcp]"    # or: pip install "titrate-ai[mcp]"
titrate                              # guided setup: pick roles, connect your AI tools
```

No Python yet? See the [one-line installers](https://invincible2511.github.io/titrate/get-started/). To pick single skills by hand, read on.

## How to use with Claude

**Claude Code.** Copy a skill folder into `~/.claude/skills/` (available in all your projects) or into a project's `.claude/skills/` (shared with that project). Then ask for the task in your own words.

```bash
git clone https://github.com/invincible2511/ai-skills-library.git
mkdir -p ~/.claude/skills
cp -r ai-skills-library/skills/qa-tester/writing-test-cases-from-user-stories ~/.claude/skills/
```

**claude.ai and the Claude apps.** On plans where Skills are available, download a ready-made zip from the website's [Pick your skills](https://invincible2511.github.io/ai-skills-library/pick/) page, or zip a skill folder yourself (the folder itself at the top of the archive), then in Claude open Customize, then Skills, then Add, then Upload skill, and switch the skill on. Skills need code execution turned on.

```bash
cd ai-skills-library/skills/teacher
zip -r planning-differentiated-lessons.zip planning-differentiated-lessons
```

**Claude API.** Custom skills can be uploaded through the API and used with the code execution tool. Follow Anthropic's Agent Skills documentation for the current endpoints, then upload the folder unchanged.

Skill names are unique across the whole library, so you can install as many as you like side by side.

## How to use with ChatGPT, Gemini or other assistants

Open the skill's `PROMPT.md`, copy the text block, replace every `[BRACKETED]` placeholder, delete lines that do not apply, and paste it into a new chat. To reuse a prompt, save it as a custom instruction, custom GPT, Gem or project prompt, depending on the tool. Each skill page on the [website](https://invincible2511.github.io/ai-skills-library/) has the prompt at the bottom with a copy button.

## Curated skills

`curated/` holds open-licence Agent Skills written by other people, redistributed with credit and unmodified apart from an attribution note. Each folder includes its upstream licence, and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) lists the source repository, commit, author and licence of each one. Skills whose licences do not allow redistribution are linked, not copied.

<!-- curated-index:start -->
| Skill | What it does | Upstream | Licence |
|-------|--------------|----------|---------|
| [accessibility](curated/accessibility/SKILL.md) | Designs, builds and audits accessible interfaces to WCAG 2.2 AA on the web, iOS and Android. | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| [api-and-interface-design](curated/api-and-interface-design/SKILL.md) | Guides the design of stable APIs and module boundaries, including REST and GraphQL contracts and type definitions. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| [architecture-designer](curated/architecture-designer/SKILL.md) | Guides high-level system architecture work: design reviews, architecture decision records, trade-off analysis and scalability planning. | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | MIT |
| [ci-cd-and-automation](curated/ci-cd-and-automation/SKILL.md) | Sets up and changes build and deployment pipelines with quality gates, test runners and deployment strategies. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| [cloud-architect](curated/cloud-architect/SKILL.md) | Designs cloud architectures on AWS, Azure or GCP, with migration plans, cost optimisation and disaster recovery strategies. | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | MIT |
| [database-migrations](curated/database-migrations/SKILL.md) | Plans safe, reversible database migrations: expand and contract renames, concurrent indexes, batched backfills and lock-aware changes. | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| [database-optimizer](curated/database-optimizer/SKILL.md) | Investigates slow PostgreSQL and MySQL queries with execution plans, index design, query rewrites and configuration tuning. | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | MIT |
| [debugging-and-error-recovery](curated/debugging-and-error-recovery/SKILL.md) | A systematic root-cause debugging process for failing tests, broken builds and behaviour that does not match expectations. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| [deprecation-and-migration](curated/deprecation-and-migration/SKILL.md) | Plans deprecations and migrations of systems, APIs and schemas, including expand and contract changes without downtime. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| [devops-engineer](curated/devops-engineer/SKILL.md) | Writes Dockerfiles, CI/CD pipelines, Kubernetes manifests and infrastructure as code, plus deployment and incident runbooks. | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | MIT |
| [documentation-and-adrs](curated/documentation-and-adrs/SKILL.md) | Records architecture decisions and documents public APIs and features so that future engineers understand the reasoning. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| [error-handling](curated/error-handling/SKILL.md) | Designs error handling across TypeScript, Python and Go: typed errors, retries with jitter, circuit breakers and clear messages. | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| [fastapi-expert](curated/fastapi-expert/SKILL.md) | Builds async Python APIs with FastAPI and Pydantic v2, covering endpoints, models, authentication and async database access. | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | MIT |
| [frontend-design](curated/frontend-design/SKILL.md) | Guides distinctive, intentional visual design for new or reshaped user interfaces, avoiding templated defaults. | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| [golang-patterns](curated/golang-patterns/SKILL.md) | Writes and reviews idiomatic Go: error wrapping, interfaces, goroutines without leaks, errgroup and linting. | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| [graphql-architect](curated/graphql-architect/SKILL.md) | Designs GraphQL schemas, resolvers with batching, federation and subscriptions, and reviews query performance. | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | MIT |
| [inventory-demand-planning](curated/inventory-demand-planning/SKILL.md) | Plans retail demand and stock: forecasting method choice, ABC and XYZ segments, safety stock and reorder points. | [affaan-m/ECC](https://github.com/affaan-m/ECC) | Apache-2.0 |
| [kubernetes-specialist](curated/kubernetes-specialist/SKILL.md) | Writes and debugs Kubernetes workloads: manifests, RBAC, network policies, storage, Helm charts and resource sizing. | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | MIT |
| [mcp-builder](curated/mcp-builder/SKILL.md) | Guides building Model Context Protocol servers in Python or TypeScript with well-designed tools for language models. | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| [microservices-architect](curated/microservices-architect/SKILL.md) | Decomposes systems into services with clear boundaries, communication patterns, sagas, event sourcing and resilience strategies. | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | MIT |
| [observability-and-instrumentation](curated/observability-and-instrumentation/SKILL.md) | Adds logging, metrics, tracing and alerting so that production behaviour can be seen and diagnosed. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| [performance-optimization](curated/performance-optimization/SKILL.md) | Finds and fixes performance problems across frontend, backend and database code, guided by measurement. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| [planning-and-task-breakdown](curated/planning-and-task-breakdown/SKILL.md) | Breaks a specification into ordered, implementable tasks with scope estimates and opportunities for parallel work. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| [postgres-pro](curated/postgres-pro/SKILL.md) | PostgreSQL expertise for EXPLAIN analysis, JSONB, extensions, vacuum tuning, replication and monitoring. | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | MIT |
| [python-pro](curated/python-pro/SKILL.md) | Writes typed, tested Python 3.11+ code with async patterns, dataclasses, pytest suites and strict type checking. | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | MIT |
| [quality-nonconformance](curated/quality-nonconformance/SKILL.md) | Manages non-conformances in manufacturing: NCR disposition, root cause, CAPA, 8D and statistical process control. | [affaan-m/ECC](https://github.com/affaan-m/ECC) | Apache-2.0 |
| [rust-patterns](curated/rust-patterns/SKILL.md) | Writes and reviews idiomatic Rust: ownership and borrowing, error types, traits, and safe concurrency and async. | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| [security-and-hardening](curated/security-and-hardening/SKILL.md) | Hardens code that handles untrusted input, authentication, sessions and data storage against common vulnerabilities. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| [seo](curated/seo/SKILL.md) | Audits and improves search visibility: technical SEO, on-page content, structured data and Core Web Vitals. | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| [skill-creator](curated/skill-creator/SKILL.md) | Helps create, test and improve Agent Skills, including writing descriptions that trigger reliably and running evaluations. | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| [spec-driven-development](curated/spec-driven-development/SKILL.md) | Writes a specification with objectives and scope before coding a new project, feature or significant change. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| [spring-boot-engineer](curated/spring-boot-engineer/SKILL.md) | Builds Spring Boot 3 services with REST and reactive endpoints, Spring Data, Spring Security and cloud configuration. | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | MIT |
| [sql-pro](curated/sql-pro/SKILL.md) | Writes and optimises SQL across dialects, including complex joins, window functions, CTEs and schema design. | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | MIT |
| [terraform-engineer](curated/terraform-engineer/SKILL.md) | Writes Terraform modules and configurations with state management, testing and multi-environment workflows. | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | MIT |
| [test-driven-development](curated/test-driven-development/SKILL.md) | Applies a test-first workflow: write a failing test, make it pass, then refactor, for features and bug fixes. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| [theme-factory](curated/theme-factory/SKILL.md) | Applies a consistent colour and font theme to slides, documents and web pages from a set of ready-made themes. | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| [typescript-patterns](curated/typescript-patterns/SKILL.md) | Writes strict, type-safe TypeScript: compiler settings, narrowing, unknown over any, and async patterns that fail safely. | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| [webapp-testing](curated/webapp-testing/SKILL.md) | Tests local web applications with Playwright scripts: checking behaviour, capturing screenshots and reading browser logs. | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |

Further reading (linked only, not redistributed here because of their licence):

| Skill | What it does | Licence |
|-------|--------------|---------|
| [a11y-audit](https://github.com/borghei/Claude-Skills) | Scans web pages for accessibility problems and colour contrast against WCAG. | MIT with Commons Clause |
| [archify](https://github.com/tt-a1i/archify) | Creates architecture, workflow and sequence diagrams as standalone interactive HTML. | Apache-2.0 (repository); skill front matter says MIT |
| [architecture-diagram](https://github.com/konraddzbik/architecture-diagram-skill) | Builds interactive, click-through architecture diagrams as a single HTML file. | MIT |
| [brand-guidelines](https://github.com/anthropics/skills/tree/main/skills/brand-guidelines) | Applies Anthropic brand colours and typography to artifacts. | Apache-2.0 |
| [canvas-design](https://github.com/anthropics/skills/tree/main/skills/canvas-design) | Creates visual art and posters as PNG or PDF from a design philosophy. | Apache-2.0 |
| [claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | The official Claude Code plugin marketplace, with skills for plugin development, MCP servers, security review and more. | Apache-2.0 (repository); individual plugins vary |
| [codeql](https://github.com/trailofbits/skills/tree/main/plugins/static-analysis/skills/codeql) | Runs CodeQL data flow and taint analysis to find security vulnerabilities across many languages. | CC-BY-SA-4.0 |
| [database-schema-designer](https://github.com/onewave-ai/claude-skills) | Designs relational and document database schemas, indexes and migrations from requirements. | MIT |
| [docx](https://github.com/anthropics/skills/tree/main/skills/docx) | Creates and edits Word documents. | Proprietary (source-available) |
| [env-secrets-manager](https://github.com/borghei/Claude-Skills) | Manages environment files and secrets: scaffolding, validation, leak detection and rotation. | MIT with Commons Clause |
| [migration-architect](https://github.com/borghei/Claude-Skills) | Plans zero-downtime migrations with compatibility checks and rollback strategies. | MIT with Commons Clause |
| [mutation-testing](https://github.com/trailofbits/skills/tree/main/plugins/mutation-testing/skills/mutation-testing) | Sets up mutation testing campaigns and analyses surviving mutants. | CC-BY-SA-4.0 |
| [observability-designer](https://github.com/borghei/Claude-Skills) | Designs SLIs, SLOs, alerting and dashboards for production services. | MIT with Commons Clause |
| [opensearch-skills](https://github.com/opensearch-project/opensearch-agent-skills) | Builds OpenSearch search applications and log analytics, including vector and hybrid search. | Apache-2.0 |
| [pdf](https://github.com/anthropics/skills/tree/main/skills/pdf) | Reads, fills, merges and creates PDF files. | Proprietary (source-available) |
| [ponytail](https://github.com/DietrichGebert/ponytail) | Pushes coding work towards the simplest solution that works, avoiding unnecessary code and dependencies. | MIT |
| [pptx](https://github.com/anthropics/skills/tree/main/skills/pptx) | Creates and edits PowerPoint presentations. | Proprietary (source-available) |
| [property-based-testing](https://github.com/trailofbits/skills/tree/main/plugins/property-based-testing/skills/property-based-testing) | Writes and reviews property-based tests with Hypothesis, fast-check, proptest and similar tools. | CC-BY-SA-4.0 |
| [sarif-parsing](https://github.com/trailofbits/skills/tree/main/plugins/static-analysis/skills/sarif-parsing) | Parses, filters and deduplicates SARIF results from static analysis tools. | CC-BY-SA-4.0 |
| [secrets-vault-manager](https://github.com/borghei/Claude-Skills) | Generates Vault configurations and plans secret rotation. | MIT with Commons Clause |
| [security-pentest-planner](https://github.com/onewave-ai/claude-skills) | Plans authorised penetration tests for web applications from their code and configuration. | MIT |
| [semgrep](https://github.com/trailofbits/skills/tree/main/plugins/static-analysis/skills/semgrep) | Runs Semgrep security scans with ruleset selection, approval and SARIF output. | CC-BY-SA-4.0 |
| [semgrep-rule-creator](https://github.com/trailofbits/skills/tree/main/plugins/semgrep-rule-creator/skills/semgrep-rule-creator) | Writes custom Semgrep rules for vulnerabilities and bug patterns. | CC-BY-SA-4.0 |
| [senior-data-engineer](https://github.com/borghei/Claude-Skills) | Designs batch and streaming data pipelines with Airflow, dbt, Spark and Kafka. | MIT with Commons Clause |
| [supply-chain-risk-auditor](https://github.com/trailofbits/skills/tree/main/plugins/supply-chain-risk-auditor/skills/supply-chain-risk-auditor) | Audits project dependencies for supply chain risk. | CC-BY-SA-4.0 |
| [system-design](https://github.com/pinchen147/system-design-skill) | Evidence-based system design with capacity estimates, candidate architectures, trade-offs and decision records. | MIT |
| [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | UI and UX design guidance with searchable styles, palettes, font pairings and stack advice. | MIT |
| [variant-analysis](https://github.com/trailofbits/skills/tree/main/plugins/variant-analysis/skills/variant-analysis) | Finds other instances of a known bug pattern across a codebase. | CC-BY-SA-4.0 |
| [web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines) | Interface guidelines for accessible, fast and polished web user interfaces. | MIT |
| [xlsx](https://github.com/anthropics/skills/tree/main/skills/xlsx) | Creates and analyses Excel spreadsheets. | Proprietary (source-available) |
<!-- curated-index:end -->

## Agents

[agents/](agents/README.md) holds 21 specialists for AI coding tools that support subagents, such as a code reviewer, a codebase scout, a debugger and a load tester. Each works in its own context and returns a short report, so noisy output stays out of the main conversation. `titrate install --agents` adds them to Claude Code and OpenCode; any other tool can read the Markdown files.

## Repository layout

```text
skills/
  roles.yml                    role order, titles and introductions
  <role>/README.md             generated index for the role
  <role>/<skill-name>/
    SKILL.md                   Agent Skill: YAML front matter and instructions
    PROMPT.md                  copy-paste prompt version
    *.md                       optional templates and checklists
curated/                       third-party skills with their licences
agents/<name>.md               an agent: YAML front matter and instructions
tools/
  validate.py                  checks format, house rules, licences and links
  build_index.py               regenerates the README and role indexes
  build_docs.py                writes the website's pages and skill zips to docs/
site-pages/                    hand-written website pages
web/                           the website's look, built with Astro and Starlight
```

To check everything and preview the website locally:

```bash
pip install -r requirements-dev.txt
python tools/validate.py
python tools/build_docs.py
cd web && npm ci && npm run dev    # needs Node 22.23.4 or newer
```

## Contributing

New skills and improvements are welcome, especially from people who do the job every day. Read [CONTRIBUTING.md](CONTRIBUTING.md) for the template, the quality bar and the checks to run. The short version: one concrete task per skill, real expertise in the steps, an honest worked example, clear limits, and no invented facts.

## Safety

These skills are aids, not professional advice. Nothing here is legal, medical, financial, tax, electrical, gas or vehicle safety advice, and none of it replaces a licensed professional or your organisation's procedures. Check anything an assistant produces before relying on it, especially numbers, names, references and specifications. Do not paste personal, patient, customer or confidential data into an assistant unless your organisation has approved that tool for it.

## Licence

- Original skill content in `skills/`, the agents in `agents/` and the website text: [CC BY 4.0](LICENSE-CONTENT), by Ajinkya Ashokrao Pawar. Reuse and adapt it freely with credit.
- Scripts, workflows and configuration: [MIT](LICENSE).
- Curated content in `curated/` keeps its original licences, as recorded in each folder and in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

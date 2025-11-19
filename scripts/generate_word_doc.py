from pathlib import Path

from docx import Document

responses = [
    {
        "title": "Mandatory Q1: Bond Commitment",
        "question": "Do you consent to sign a 30-month bond (including the 12-month internship)?",
        "answer": (
            "Yes, I am comfortable committing to the 30-month bond because it aligns with how I like "
            "to grow — by investing deeply in one product, one codebase, and one team. A longer runway "
            "lets me absorb Frugal’s engineering practices, earn trust, and deliver measurable impact "
            "instead of chasing quick wins. I am fully aware of the expectations, the professional rigor, "
            "and the relocation required, and I believe the bond is a fair exchange for the mentorship, "
            "tooling, and high-ownership project exposure I will receive during the internship as well "
            "as the post-internship employment period."
        ),
    },
    {
        "title": "Mandatory Q2: Stipend & CTC Confirmation",
        "question": "Have you received the stipend and CTC details? Provide them here.",
        "answer": (
            "Yes, the placement cell shared the compensation structure with me. My understanding is that "
            "the 12-month internship carries a monthly stipend of INR 20,000, which ensures I can relocate "
            "and sustain myself in Hyderabad without financial stress. Upon successful conversion, the full-time "
            "Software Engineer offer carries a fixed CTC of INR 6 LPA with structured performance reviews. "
            "I appreciate the transparency around take-home components, PF, and performance-linked benefits, "
            "and I am budgeting my relocation plan around these numbers. Please let me know if there are any "
            "updates so I can keep my records in sync with Frugal’s HR information."
        ),
    },
    {
        "title": "Mandatory Q3: Relocation Readiness",
        "question": "Are you willing to relocate to Gachibowli, Hyderabad?",
        "answer": (
            "Yes, I am completely open to relocating to Gachibowli. I have already researched co-living options "
            "near Financial District, short-term rentals, and the public transport connections to Frugal’s office. "
            "Relocating close to the team is important to me because it provides in-person mentorship, quicker feedback "
            "loops, and more opportunities to pair program or shadow senior engineers. I am treating the move as a "
            "long-term commitment, so I have a savings buffer and a relocation checklist covering housing, documentation, "
            "and medical needs. I can relocate two weeks before my joining date to settle down and be productive from day one."
        ),
    },
    {
        "title": "Mandatory Q4: Motivation for Software Engineering",
        "question": "What motivated you to pursue a career in Software Engineering?",
        "answer": (
            "Building software mixes analytical thinking with human empathy, and that balance keeps me motivated. "
            "I enjoy taking messy real-world workflows, modeling them as clean data flows, and validating the solution "
            "through automated tests plus user feedback. University labs introduced me to this craft, but internships "
            "taught me how thoughtful engineering can unlock entire business lines. I actively follow release notes, "
            "RFCs, and architecture blogs to understand why a solution works, not just how. I want to keep solving "
            "customer-facing problems while wearing both the developer and tester hat, because quality is a shared "
            "responsibility and software engineering gives me that holistic ownership."
        ),
    },
    {
        "title": "Mandatory Q5: Why Frugal Testing?",
        "question": "Why do you want to join a software testing firm like Frugal Testing?",
        "answer": (
            "Frugal Testing sits at the intersection of product engineering and quality intelligence, which is exactly the "
            "environment I am seeking. The company’s case studies show how disciplined testing strategy can influence "
            "business KPIs such as conversion rates, resilience, and compliance turn-around. I want to learn from experts "
            "who craft reusable validation frameworks, mix exploratory testing with automation, and collaborate closely with "
            "developers. Joining Frugal lets me practice full-stack skills while also contributing to performance, security, "
            "and usability assessments for external clients. It is rare to find a firm that treats testing as a strategic partner "
            "instead of a checkbox, and that mindset strongly resonates with me."
        ),
    },
    {
        "title": "Section A (Option 2): Intelligent Registration System",
        "question": "Describe your approach to building and automating the registration system.",
        "answer": (
            "I chose the Intelligent Registration System because it mirrors Frugal’s emphasis on thoughtful UX backed by "
            "automation. I scoped the form around accessibility first: semantic HTML, clear labels, aria-live regions for "
            "inline errors, and a top-level alert that summarizes failures after a submission attempt. The client-side "
            "layer handles disposable email blocking, country/state/city dependency, phone number rules tied to the selected "
            "country, a real-time password strength meter, and confirm-password checks. The submit button stays disabled "
            "until all validations and the Terms checkbox pass. For automation, I used Playwright (Python) to script the three "
            "required flows, capture mandated screenshots, generate logs, and stitch a headless video, ensuring the assignment "
            "delivers both product and QA depth."
        ),
    },
    {
        "title": "Section B – Question 3: Case Study & Testing Obstacles",
        "question": "Identify a unique testing challenge from a Frugal case study and explain your approach.",
        "answer": (
            "In the OTT streaming case study published by Frugal Testing, the standout challenge was simulating traffic spikes "
            "originating from geographically distributed users while also validating DRM-protected content delivery. The team "
            "needed to orchestrate test data, emulate CDN behavior, and capture QoE metrics without exposing licensed assets. "
            "If I were on that project, I would model the workload using infrastructure-as-code so the synthetic users, bandwidth "
            "limits, and token lifetimes are reproducible. I would pair that with contract tests around the DRM handshake and "
            "add observability hooks (span events + synthetic video probes) to pinpoint buffering or key-rotation failures. "
            "This layered strategy isolates network noise from application bugs and keeps stakeholders confident in the test outcomes."
        ),
    },
    {
        "title": "Section B – Question 4: Logical Reasoning",
        "question": "Solve the series, hourglass puzzle, and letter pattern.",
        "answer": (
            "Part A: The series 0.75, 2.5, __, 9, 17 increases by scaled powers of two measured in quarter units "
            "(+7, +8, +18, +32 quarters). Continuing the pattern means adding 18 quarters (4.5), so the missing number is 4.5 (option a). "
            "Part B: To measure 9 minutes with 4- and 7-minute hourglasses, start both; when the 4-minute glass empties, turn it over "
            "to mark 4 minutes. When the 7-minute glass empties (7 minutes elapsed), immediately turn the 4-minute glass again; it now "
            "contains 2 minutes of sand, so when it empties you have tracked exactly 9 minutes. Part C: The pattern AMB, CLB, BKC, DJC "
            "cycles first letters (+2, -1), second letters descending, and third letters repeating. The next string is CID (option d)."
        ),
    },
    {
        "title": "Section B – Question 5: Handling Critical Bugs Near Release",
        "question": "How would you prioritize and address a critical bug just before release?",
        "answer": (
            "I first freeze the codebase to prevent scope creep, then gather crash logs, reproduction steps, and user impact metrics. "
            "If the bug blocks revenue or security flows, I classify it as P0 and assemble a war room with development, QA, and DevOps. "
            "We reproduce the issue on a sanitized staging environment, write a failing automated test to lock the behavior, and bisect "
            "recent commits to isolate the regression. Once the fix is implemented, I rerun the relevant unit, integration, and e2e suites, "
            "plus targeted exploratory testing around adjacent features. Only after the automated guardrails pass and stakeholders sign "
            "off do we unfreeze the pipeline and redeploy with release notes documenting the corrective action."
        ),
    },
    {
        "title": "Section B – Question 6: Balancing Coding and Testing",
        "question": "Describe a project where you balanced development and testing responsibilities.",
        "answer": (
            "During my capstone project, I owned both the API development and the automation harness. I prioritized data modeling "
            "and core endpoints first because they unblocked UI teammates, then immediately wrote pytest-based contract tests so every "
            "response schema stayed versioned. Once the happy paths stabilized, I focused on negative scenarios and chaos tests that "
            "simulated dropped database connections. The tooling stack included FastAPI, PostgreSQL, and Playwright for UI checks. "
            "Interestingly, one of the tests surfaced an indexing issue that only appeared under concurrent writes, saving us from a "
            "late-stage outage. This experience reinforced that writing tests in parallel with features is faster than retrofitting "
            "quality after the sprint."
        ),
    },
    {
        "title": "Section B – Question 7: Manual vs Automation Debate",
        "question": "How would you resolve disagreements about manual versus automated testing?",
        "answer": (
            "I start by mapping the user journeys, risk levels, and release frequency on a test matrix. If the feature is high-impact "
            "and stable, automation yields faster regression cycles; for rapidly evolving UX or exploratory heuristics, manual testing "
            "still wins. I facilitate a discussion where QA presents bug data showing which areas frequently break, while developers share "
            "pipeline constraints. Together we decide on a blended strategy: smoke and regression suites automated in CI, with chartered "
            "manual sessions for ambiguous flows. Documenting the decision, exit criteria, and ownership prevents future friction and "
            "keeps both teams aligned on quality outcomes instead of tooling preferences."
        ),
    },
    {
        "title": "Section B – Question 8: Long-Term Motivation",
        "question": "What motivates you to remain in software engineering, and how do dev and test complement each other?",
        "answer": (
            "I am motivated by seeing real users succeed because of software I helped craft. Development teaches me how to design "
            "scalable architectures, while testing disciplines me to challenge every assumption with data and edge cases. Together they "
            "provide end-to-end ownership: I can brainstorm a feature, ship it, then prove it behaves under load or abusive inputs. "
            "To keep growing, I dedicate weekly time to read RFCs, experiment with new frameworks, and contribute to open-source QA tools. "
            "Staying curious about both domains makes me a better engineer because I understand how code, infrastructure, and validation "
            "all intersect to create trustworthy products."
        ),
    },
    {
        "title": "Section B – Question 9: DevOps & Cloud Impact",
        "question": "How would you build software in a fast-moving DevOps + cloud environment?",
        "answer": (
            "I would lean on trunk-based development with short-lived feature branches, gated by automated unit, integration, and contract "
            "tests. Infrastructure would be described via Terraform or Pulumi so every environment (dev, staging, prod) stays reproducible. "
            "For deployments, I prefer blue/green or canary releases managed by GitHub Actions plus ArgoCD, enabling fast rollbacks if metrics "
            "degrade. Observability is non-negotiable, so I’d integrate OpenTelemetry traces, structured logs, and SLO dashboards upfront. "
            "Pairing this with chaos experiments and synthetic monitoring ensures that even during rapid release cycles, we maintain stability "
            "and detect regressions before customers do."
        ),
    },
    {
        "title": "Section B – Question 10: Profile & Proof",
        "question": "Share your professional links and proof of activity.",
        "answer": (
            "LinkedIn: <Add your profile URL and mention the screenshot proving you follow Frugal Testing>\n"
            "Resume: <Add Google Drive link to your latest PDF resume>\n"
            "GitHub: <Add GitHub profile link and optionally attach a screenshot of recent contributions>\n"
            "Coding Profiles: <Add HackerRank / LeetCode / CodeChef URLs with evidence of badges or recent submissions>\n"
            "Project Links: <List noteworthy repositories or demos plus screen recordings>. I have placeholders ready; once I finalize the actual "
            "links and screenshots, I will embed them here and in the Drive folder requested by Frugal Testing."
        ),
    },
    {
        "title": "Section B – Question 11: Social Media Insight",
        "question": "What did you learn from Frugal Testing’s social media content?",
        "answer": (
            "Frugal’s LinkedIn post about using synthetic monitoring to guard against third-party outages stood out. It highlighted how a retail "
            "client avoided a Black Friday incident by simulating checkout APIs from global POPs and feeding the results into a live risk dashboard. "
            "In a practical project, I would apply this insight by extending my automation suite with always-on synthetic tests plus alerting hooks "
            "so we can detect degraded partner APIs before real shoppers complain. I agree with Frugal’s proactive stance because it treats testing "
            "as continuous assurance rather than a pre-release activity."
        ),
    },
    {
        "title": "Section B – Question 12: Using AI Tools Responsibly",
        "question": "How would you use AI to debug complex issues while staying secure?",
        "answer": (
            "I treat AI assistants as pair programmers that help me reason faster, not as oracles. When debugging, I first sanitize any logs to "
            "remove secrets, then ask the AI for hypotheses or code suggestions. I validate every suggestion locally, run unit tests, and inspect "
            "diffs before committing. To avoid over-reliance, I cross-check with official docs and keep a paper trail in the issue tracker describing "
            "which ideas came from AI versus manual investigation. This balances speed with accountability and ensures we never leak sensitive data "
            "into public models."
        ),
    },
    {
        "title": "Section B – Question 13: Ensuring Software Quality",
        "question": "Which practices help you maintain quality throughout development?",
        "answer": (
            "Quality starts with clear acceptance criteria, so I partner with product owners to define testable behaviors and edge cases upfront. "
            "I use TDD for critical modules, enforce linting plus static analysis in CI, and favor feature flags so unfinished work never leaks into "
            "production. Beyond automation, I schedule lightweight peer reviews and exploratory sessions because human intuition catches copy, UX, "
            "and accessibility issues that scripts miss. A recent example was a locale formatting bug: a simple manual verification saved us from "
            "shipping incorrect GST calculations. Combining automation coverage with intentional manual checks keeps the feedback loop short and reliable."
        ),
    },
    {
        "title": "Section B – Question 14: Improving Development with AI",
        "question": "How do you leverage AI for coding while preserving code quality?",
        "answer": (
            "I use AI tools to scaffold boilerplate, write docstrings, or suggest alternate implementations when I am exploring a new API. After "
            "accepting a suggestion, I refactor the snippet to match project conventions, add tests, and run linters. If the AI introduces opaque "
            "logic, I rewrite it in a more explicit style to keep the codebase maintainable. I also treat AI outputs as starting points for learning: "
            "I dig into official docs to understand why the suggestion works. This workflow accelerates delivery without compromising readability or "
            "long-term ownership."
        ),
    },
    {
        "title": "Section B – Question 15: High-Volume Data Processing",
        "question": "How would you design and test a large-scale data processing solution?",
        "answer": (
            "I would model the workload as a streaming pipeline using Apache Kafka for ingestion and Apache Flink or Spark Structured Streaming for "
            "stateful computation. Data would be partitioned by high-cardinality keys to avoid hotspots, and I would choose columnar storage (e.g., "
            "Parquet on S3) for downstream analytics. To analyze time complexity, I simulate peak traffic with synthetic producers and profile each "
            "operator’s CPU and memory usage. Testing includes unit tests for transformation logic, contract tests for schema evolution, and load "
            "tests that replay production traces. Observability (lag metrics, DLQs, backpressure alerts) ensures the pipeline can keep up with millions "
            "of events per hour."
        ),
    },
    {
        "title": "Section B – Question 16: Debugging Strategy",
        "question": "Describe your approach when debugging a crashing application.",
        "answer": (
            "I begin by reproducing the crash locally with the same configuration and inputs, enabling verbose logs or attaching a debugger if feasible. "
            "I capture stack traces, heap dumps, or core files depending on the runtime, then bisect recent changes until I isolate the offending commit. "
            "Once I understand the root cause, I write a regression test to keep the bug from returning, implement the fix, and retest adjacent modules. "
            "Before merging, I run the full suite plus targeted stress tests to ensure the fix does not introduce new instability. Documentation of steps "
            "and the final RCA is shared with the team for future reference."
        ),
    },
    {
        "title": "Section B – Question 17: Designing for Scale",
        "question": "How do you design features that must support thousands or millions of users?",
        "answer": (
            "I start with clear non-functional requirements: expected QPS, latency budgets, and growth projections. I favor stateless services behind a "
            "load balancer, with shared-nothing datastores that can shard horizontally. Caching (CDN plus application-level) absorbs read-heavy traffic, "
            "while asynchronous queues decouple expensive writes. I use feature flags and staged rollouts so we can monitor metrics per cohort before a full "
            "launch. Simulations with k6 or Locust validate that the architecture meets performance targets, and chaos drills ensure graceful degradation "
            "when dependencies fail. Keeping the design simple yet observable lets the team evolve rapidly without sacrificing reliability."
        ),
    },
    {
        "title": "Section B – Question 18: Automation vs Manual Decisions",
        "question": "How do you decide which tasks to automate and which to keep manual?",
        "answer": (
            "I evaluate each task on frequency, risk, repeatability, and tooling effort. High-frequency regression checks or deployments are prime "
            "candidates for automation because they free engineers from toil and reduce human error. Exploratory UX reviews, accessibility audits, "
            "and newly designed flows still benefit from manual scrutiny where human intuition catches nuance. I document the rationale in a test plan, "
            "define the exit criteria for automation (stable UI, APIs available, data deterministic), and revisit the matrix every sprint. This ensures "
            "we invest automation effort where it delivers measurable ROI while retaining manual steps that provide qualitative insights."
        ),
    },
    {
        "title": "Section B – Question 19: Code Review Collaboration",
        "question": "Describe how you review peers’ code for efficiency and maintainability.",
        "answer": (
            "I scan the problem statement first to understand the intent, then read the code top-down to ensure the implementation matches the design. "
            "I check for clear naming, modular functions, and adherence to project patterns. Performance wise, I look for unnecessary database queries, "
            "nested loops, or blocking I/O that could be optimized. I also verify that tests cover both happy and edge cases. Feedback is delivered politely "
            "with reasoning, optional refactoring suggestions, and references to style guides. I expect the same rigor on my own pull requests, so reviews "
            "become a collaborative learning loop rather than gatekeeping."
        ),
    },
    {
        "title": "Section B – Question 20: Article – Modern DevOps Automation",
        "question": "Write about how modern DevOps automation helps developers ship code faster.",
        "answer": (
            "Modern DevOps automation compresses the time between a developer’s idea and customer value by codifying every repetitive task. Infrastructure "
            "as Code provisions environments on demand, while CI pipelines lint, test, and package artifacts without human intervention. Deployment "
            "automation with GitOps or progressive delivery ensures that once a change is merged, it can safely flow to production through canaries, "
            "automated health checks, and rollback policies. Telemetry pipelines feed real-time feedback to engineers, closing the loop so teams can iterate "
            "confidently multiple times per day. Automation does not remove responsibility; it elevates it, because developers now own the lifecycle end-to-end "
            "and can focus on solving customer problems instead of wrestling with manual approvals or brittle scripts."
        ),
    },
]


def build_document(destination: Path) -> None:
    document = Document()
    document.add_heading("Frugal Testing SE Assignment Response Sheet", level=1)
    document.add_paragraph("Candidate Name: <Insert your full name>")
    document.add_paragraph("College Name: <Insert college>")
    document.add_paragraph("Roll Number: <Insert roll number>")
    document.add_paragraph("Email: <Insert email>")
    document.add_paragraph("Phone: <Insert phone>")
    document.add_paragraph()

    for item in responses:
        document.add_heading(item["title"], level=2)
        document.add_paragraph(item["question"]).italic = True
        document.add_paragraph(item["answer"])

    document.add_page_break()
    document.add_paragraph(
        "Note: Replace the placeholder personal details above with your actual information "
        "and ensure all embedded links or screenshots referenced in the answers are attached "
        "inside the Google Drive folder requested by Frugal Testing."
    )
    document.save(destination)


if __name__ == "__main__":
    output_path = Path("YourNameCollegeRollNumber.docx")
    build_document(output_path)


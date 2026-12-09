<a id="top"></a>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/masthead-dark.svg" />
  <img src="./assets/masthead-light.svg" alt="Kush Bhardwaj — Architectural Monograph" width="100%" />
</picture>

<p align="center">
  <sub>
    <strong>INDEX:</strong> &nbsp;
    <a href="#start-here">Reader Lenses</a> &nbsp;·&nbsp;
    <a href="#systems-blueprint">Architecture Atlas</a> &nbsp;·&nbsp;
    <a href="#chronicle">Chronicle</a> &nbsp;·&nbsp;
    <a href="#case-studies">Case Studies</a> &nbsp;·&nbsp;
    <a href="#decision-quiz">Engineering Quiz</a> &nbsp;·&nbsp;
    <a href="#credentials">Credentials</a>
  </sub>
</p>

<p align="center">
  <a href="https://kush-bhardwaj.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-kush--bhardwaj.vercel.app-181715?style=flat-square&logo=vercel&logoColor=F5F2EB" alt="Portfolio" /></a>
  <a href="https://drive.google.com/file/d/1PknSb507bcUSj_iyCeuMCJZNmvIw_pl4/view?usp=drive_link"><img src="https://img.shields.io/badge/Resume-View_PDF-B45309?style=flat-square&logo=googledrive&logoColor=FFFFFF" alt="Resume PDF" /></a>
  <a href="https://www.linkedin.com/in/kush-bhardwaj-73a65628b/"><img src="https://img.shields.io/badge/LinkedIn-Profile-0A66C2?style=flat-square" alt="LinkedIn" /></a>
  <a href="https://leetcode.com/u/kush968/"><img src="https://img.shields.io/badge/LeetCode-kush968-44403C?style=flat-square&logo=leetcode&logoColor=F59E0B" alt="LeetCode" /></a>
  <a href="https://www.hackerrank.com/profile/khush7217553287"><img src="https://img.shields.io/badge/HackerRank-5★_Python-0F766E?style=flat-square&logo=hackerrank&logoColor=FFFFFF" alt="HackerRank" /></a>
  <a href="https://kush-bhardwaj.vercel.app/#contact"><img src="https://img.shields.io/badge/Inquiries-Get_in_Touch-0F766E?style=flat-square&logo=gmail&logoColor=FFFFFF" alt="Contact" /></a>
</p>

</div>

---

<a id="start-here"></a>
## Start Here — Choose Your Reading Lens

> *Pick a card below based on what you are looking for today — each opens a focused brief without cluttering the page.*

<details>
<summary><strong>💼 For Recruiters &amp; Hiring Managers — 30-Second Executive Brief</strong></summary>

<table>
  <tbody>
    <tr>
      <td width="30%"><strong>Current Position</strong></td>
      <td><strong>Full-Stack Developer @ VMHUB LLP</strong> (Noida, Jul 2026 – Present) — shipping production Next.js apps, interactive Canvas/WebGL experiences, backend APIs, automated data pipelines, and internal tools.</td>
    </tr>
    <tr>
      <td><strong>Education</strong></td>
      <td><strong>B.Tech Computer Science &amp; Engineering</strong>, GLA University, Mathura (<code>2022 – 2026</code>) · <a href="https://drive.google.com/file/d/1CocGtJ2hNNAclaIBtB2YT0uJrI02xvYI/view?usp=sharing">Academic Credential →</a></td>
    </tr>
    <tr>
      <td><strong>Prior Experience</strong></td>
      <td>Full-Stack Training (<code>IntegraMind</code>, 2024–25) &amp; Virtual Full-Stack Intern (<code>Internship Studio</code>, Jun–Jul 2024 · <a href="https://drive.google.com/file/d/19PwbdMEuPRkT2Y8loJzpJpdgzq9i42QT/view?pli=1">Certificate →</a>).</td>
    </tr>
    <tr>
      <td><strong>Top Proof Points</strong></td>
      <td><a href="https://pricetrail-tau.vercel.app"><strong>PriceTrail</strong></a> (NestJS + <code>pgvector</code> monorepo), <a href="https://mindtrack-eight-theta.vercel.app"><strong>MindTrack</strong></a> (Next.js 15 + in-app Ridge/Holt ML), <a href="https://kush-bhardwaj.vercel.app/"><strong>3D WebGL Portfolio</strong></a>, and <a href="https://github.com/KUSH-Q-37/Data-Science"><strong>Data Science Guide</strong></a>.</td>
    </tr>
    <tr>
      <td><strong>Direct Links</strong></td>
      <td><a href="https://drive.google.com/file/d/1PknSb507bcUSj_iyCeuMCJZNmvIw_pl4/view?usp=drive_link"><strong>Resume PDF</strong></a> &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/kush-bhardwaj-73a65628b/"><strong>LinkedIn</strong></a> &nbsp;·&nbsp; <a href="https://kush-bhardwaj.vercel.app/#contact"><strong>Contact Form</strong></a></td>
    </tr>
  </tbody>
</table>

</details>

<details>
<summary><strong>🛠️ For Engineers — System Boundaries, Monorepos &amp; Multi-Account Commits</strong></summary>

<ul>
  <li><strong>Process Separation Over Monoliths:</strong> In <code>PriceTrail</code>, Next.js stays strictly stateless on Vercel while NestJS owns the API trust boundary (<code>Zod</code> + rate limits + API keys), and containerized BullMQ workers isolate Playwright browsers and ONNX CPU inference away from HTTP latency.</li>
  <li><strong>Resilient Persistence Design:</strong> <code>MindTrack</code> boots locally with zero setup using embedded PostgreSQL (<code>@electric-sql/pglite</code>) when <code>DATABASE_URL</code> is absent, and normalizes raw credentials cleanly for Supabase connection poolers (<code>src/lib/dbUrl.ts</code>).</li>
  <li><strong>Public Commit Footprint:</strong> Engineering work spans <a href="https://github.com/KUSH-Q-37"><code>@KUSH-Q-37</code></a> alongside <a href="https://github.com/Kush514"><code>@Kush514</code></a> and <a href="https://github.com/kushvmone1"><code>@kushvmone1</code></a> (unified live in my portfolio's multi-account GitHub GraphQL panel).</li>
</ul>

</details>

<details>
<summary><strong>📊 For Data &amp; ML Folks — Applied Analytics, Vector Search &amp; Curriculum</strong></summary>

<ul>
  <li><strong>Semantic Retrieval:</strong> Hybrid retrieval in <code>PriceTrail</code> pairing HNSW <code>pgvector</code> candidate generation (<code>bge-small-en-v1.5</code>, 384 dims) with deterministic brand/color/attribute veto layers and <code>vitest</code> golden-set verification.</li>
  <li><strong>Client &amp; Server Statistical ML:</strong> In-browser/server Ridge Regression (solved via Gaussian elimination with partial pivoting), damped Holt linear smoothing, and lexicon sentiment scoring inside <code>MindTrack</code> (<code>src/lib/ml/</code>).</li>
  <li><strong>Data Science Repository:</strong> <code>26</code> notebooks + <code>19</code> Python scripts covering NumPy broadcasting, Pandas ETL on real datasets (<code>IPL.csv</code>, <code>Countries.csv</code>, <code>anime.csv</code>), statistical hypothesis tests (Z, T, Chi-Square, ANOVA), and an interactive <a href="https://github.com/KUSH-Q-37/Data-Science/blob/main/Data_Science_Complete_Guide.pdf">15-page study PDF</a>.</li>
</ul>

</details>

---

<a id="systems-blueprint"></a>
## Systems Architecture Atlas

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/systems-atlas-dark.svg" />
    <img src="./assets/systems-atlas-light.svg" alt="Architecture Layers — Interface, Distributed Core, Data and Intelligence" width="100%" />
  </picture>
</div>

<details>
<summary><strong>Explore Complete Categorized Technical Stack &amp; Tooling</strong></summary>

<table>
  <thead>
    <tr>
      <th width="24%">Layer</th>
      <th>Primary Stack &amp; Production Tooling</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Languages</strong></td>
      <td><code>TypeScript</code> · <code>JavaScript (ES2024)</code> · <code>Python</code> · <code>Java</code> · <code>SQL</code></td>
    </tr>
    <tr>
      <td><strong>Interface &amp; Graphics</strong></td>
      <td><code>Next.js 15/16 (App Router)</code> · <code>React 19</code> · <code>Three.js</code> · <code>@react-three/fiber</code> · <code>Framer Motion</code> · <code>GSAP</code> · <code>Tailwind CSS v4</code> · <code>Apache ECharts</code> · <code>TanStack Query</code> · <code>Zustand</code> · <code>PWA / TWA</code></td>
    </tr>
    <tr>
      <td><strong>Services &amp; Queues</strong></td>
      <td><code>NestJS</code> · <code>Node.js</code> · <code>Express.js</code> · <code>Python Flask</code> · <code>BullMQ</code> · <code>Socket.IO</code> · <code>Zod</code> · <code>Pino</code> · <code>Helmet</code> · <code>JWT / Jose</code> · <code>Nodemailer</code></td>
    </tr>
    <tr>
      <td><strong>Data, Search &amp; ML</strong></td>
      <td><code>PostgreSQL</code> · <code>pgvector (HNSW)</code> · <code>Redis</code> · <code>MongoDB</code> · <code>MySQL</code> · <code>Prisma ORM</code> · <code>Drizzle ORM</code> · <code>pglite</code> · <code>NumPy</code> · <code>Pandas</code> · <code>Seaborn</code> · <code>SciPy</code> · <code>ONNX</code></td>
    </tr>
    <tr>
      <td><strong>Scraping, QA &amp; Infra</strong></td>
      <td><code>Playwright</code> · <code>Cheerio</code> · <code>Vitest (coverage gates)</code> · <code>Playwright E2E</code> · <code>Docker</code> · <code>GitHub Actions CI</code> · <code>pnpm Workspaces</code> · <code>Vercel</code></td>
    </tr>
  </tbody>
</table>

</details>

---

<a id="chronicle"></a>
## Academic & Engineering Chronicle

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/chronicle-dark.svg" />
    <img src="./assets/chronicle-light.svg" alt="Career and Academic Chronicle from 2022 to Present" width="100%" />
  </picture>
</div>

<details>
<summary><strong>Inspect Full Experience Ledger, Deliverables &amp; Verification Links</strong></summary>

<table>
  <thead>
    <tr>
      <th>Period</th>
      <th>Role / Program</th>
      <th>Organization</th>
      <th>Scope &amp; Evidence</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Jul 2026 – Present</strong></td>
      <td>Full-Stack Developer</td>
      <td><strong>VMHUB LLP</strong>, Noida</td>
      <td>Production React/Next.js web applications, interactive Canvas/WebGL visuals, animation systems, backend APIs, automated data pipelines, and internal apps.</td>
    </tr>
    <tr>
      <td><strong>2024 – 2025</strong></td>
      <td>Full-Stack Training</td>
      <td><strong>IntegraMind</strong> · GLA Univ.</td>
      <td>Built a Python Flask + React Kanban and task prioritization web app with JWT auth and MongoDB · <a href="https://github.com/KUSH-Q-37/Integramind">Repository →</a></td>
    </tr>
    <tr>
      <td><strong>Jun – Jul 2024</strong></td>
      <td>Virtual Full-Stack Intern</td>
      <td><strong>Internship Studio</strong></td>
      <td>Developed responsive, reusable React.js e-commerce UI components · <a href="https://drive.google.com/file/d/19PwbdMEuPRkT2Y8loJzpJpdgzq9i42QT/view?pli=1">Certificate →</a></td>
    </tr>
    <tr>
      <td><strong>2022 – 2026</strong></td>
      <td>B.Tech Computer Science</td>
      <td><strong>GLA University</strong>, Mathura</td>
      <td>Core focus on Data Structures, Algorithms, DBMS, Networking, and Operating Systems · <a href="https://drive.google.com/file/d/1CocGtJ2hNNAclaIBtB2YT0uJrI02xvYI/view?usp=sharing">Credential →</a></td>
    </tr>
  </tbody>
</table>

</details>

---

<a id="case-studies"></a>
## Selected Works & System Blueprints

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>I · PriceTrail</h3>
      <p><em>Cross-platform Amazon &amp; Flipkart price aggregator with semantic matching</em></p>
      <p>
        <kbd>TypeScript</kbd> <kbd>NestJS</kbd> <kbd>Next.js</kbd> <kbd>Prisma</kbd> <kbd>pgvector</kbd> <kbd>BullMQ</kbd> <kbd>Playwright</kbd>
      </p>
      <p>
        Built as a strict <code>pnpm</code> monorepo storing prices in integer paise inside partitioned PostgreSQL tables. Combines Cheerio HTTP parsing, Playwright fallback, CPU ONNX embeddings, HNSW similarity search, and category veto rules behind 4-stage CI.
      </p>
      <p>
        <a href="https://pricetrail-tau.vercel.app"><strong>Launch App ↗</strong></a> &nbsp;·&nbsp; <a href="https://github.com/KUSH-Q-37/pricetrail"><strong>Read Code ↗</strong></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>II · MindTrack (<code>mindwell</code>)</h3>
      <p><em>Emotional clarity journal with zero-config Postgres &amp; custom ML forecasts</em></p>
      <p>
        <kbd>Next.js 15</kbd> <kbd>React 19</kbd> <kbd>Drizzle ORM</kbd> <kbd>PostgreSQL</kbd> <kbd>pglite</kbd> <kbd>Vitest</kbd>
      </p>
      <p>
        Ships offline-capable via embedded <code>pglite</code> or cloud-ready on Supabase. Features Gmail SMTP 6-digit OTP verification, Ridge Regression mood prediction, Holt smoothing outlooks, sentiment analysis, CBT coaching, and client-side PDF export.
      </p>
      <p>
        <a href="https://mindtrack-eight-theta.vercel.app"><strong>Launch App ↗</strong></a> &nbsp;·&nbsp; <a href="https://github.com/KUSH-Q-37/mindwell"><strong>Read Code ↗</strong></a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>III · Interactive 3D WebGL Portfolio</h3>
      <p><em>Real-time Three.js &amp; Framer Motion showcase with playable arsenal</em></p>
      <p>
        <kbd>Next.js 16</kbd> <kbd>Three.js</kbd> <kbd>React Three Fiber</kbd> <kbd>Framer Motion</kbd> <kbd>Tailwind v4</kbd>
      </p>
      <p>
        Uses off-screen WebGL pausing (<code>InViewCanvas</code>), throttled 30fps wireframe vertex waves, a 3D target-shooting skill mini-game (<code>SkillCloud</code>), dynamic social preview routes, and multi-account GitHub contribution telemetry.
      </p>
      <p>
        <a href="https://kush-bhardwaj.vercel.app/"><strong>Launch Site ↗</strong></a> &nbsp;·&nbsp; <a href="https://github.com/KUSH-Q-37/animations"><strong>Read Code ↗</strong></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>IV · Data Science Complete Suite</h3>
      <p><em>End-to-end Python, EDA &amp; statistical hypothesis testing workbook</em></p>
      <p>
        <kbd>Python</kbd> <kbd>NumPy</kbd> <kbd>Pandas</kbd> <kbd>Seaborn</kbd> <kbd>SciPy</kbd> <kbd>26 Notebooks</kbd>
      </p>
      <p>
        Covers Python OOP (CLI + Streamlit JSON Bank app), vectorized arrays, real-world exploratory analysis (<code>IPL.csv</code>, <code>Countries.csv</code>, <code>anime.csv</code>), parametric &amp; non-parametric tests (Z, T, Chi-Square, ANOVA), and an interactive 15-page PDF guide.
      </p>
      <p>
        <a href="https://github.com/KUSH-Q-37/Data-Science/blob/main/Data_Science_Complete_Guide.pdf"><strong>Open Guide PDF ↗</strong></a> &nbsp;·&nbsp; <a href="https://github.com/KUSH-Q-37/Data-Science"><strong>Read Code ↗</strong></a>
      </p>
    </td>
  </tr>
</table>

<details>
<summary><strong>Interactive Blueprint — Inspect PriceTrail Monorepo Data Flow (Mermaid Diagram)</strong></summary>

```mermaid
flowchart LR
  Browser["Browser UI"] -->|HTTPS / SSR| Web["apps/web · Next.js + ECharts (Vercel)"]
  Web -->|REST + Zod + API Guard| API["apps/api · NestJS Boundary"]
  API -->|SQL / Partitioned PricePoints| DB[("Supabase PostgreSQL + pgvector")]
  API -->|Repeatable + Ingest Jobs| Queue[("Redis · BullMQ")]
  Queue -->|Consume Jobs| Worker["apps/worker · Cheerio · Playwright · ONNX"]
  Worker -->|Read & Upsert Matches| DB
  Worker -->|Fetch Product Pages| Market["Amazon.in & Flipkart"]
```

</details>

<details>
<summary><strong>Foundational Archive — Earlier Web &amp; Full-Stack Builds (2024–2025)</strong></summary>

<ul>
  <li><a href="https://github.com/KUSH-Q-37/Integramind"><strong>IntegraMind</strong></a> — React + Vite Kanban workspace paired with Python Flask, JWT auth, and MongoDB.</li>
  <li><a href="https://github.com/KUSH-Q-37/WebChats"><strong>WebChats</strong></a> — Real-time MERN + Socket.IO chat rooms with typing state, presence, and Multer file sharing.</li>
  <li><a href="https://github.com/KUSH-Q-37/frontend"><strong>AI Quiz Generator</strong></a> (<a href="https://github.com/KUSH-Q-37/backend_quiz">Backend</a>) — React 18, Clerk, MUI, and Google Gemini API generating quizzes from PDFs, URLs, and text.</li>
  <li><a href="https://github.com/KUSH-Q-37/my_portfolio"><strong>First React Portfolio</strong></a> (<a href="https://portfolio-wine-delta-35.vercel.app">Live Archive ↗</a>) — Early Vite + React 19 single-page portfolio.</li>
</ul>

</details>

---

<a id="decision-quiz"></a>
## Interactive Corner — Spot the Architectural Trade-Off

> *Three real engineering decisions from my production codebases. Guess your answer first, then click to reveal the reasoning.*

<details>
<summary><strong>Question 01 (Embeddings):</strong> Why run 384-dim <code>bge-small-en-v1.5</code> locally on CPU instead of calling a 768-dim hosted embedding API?</summary>

<br />

**Decision:** Run `bge-small-en-v1.5` (`384` dims) locally inside `apps/worker` via `@huggingface/transformers` (ONNX), abstracted behind an `EmbeddingProvider` interface.

**Why:** Product titles are short, so 768 dims doubles `pgvector` HNSW index memory without meaningful matching gains — while local ONNX eliminates external per-token billing and rate limits, leaving a 1-file swap if hosted models are ever needed. *(Source: `pricetrail/docs/phase-01-architecture.md`)*

</details>

<details>
<summary><strong>Question 02 (Scheduling):</strong> Why replace <code>node-cron</code> with BullMQ repeatable jobs inside containerized workers?</summary>

<br />

**Decision:** Dedicated containerized `apps/worker` + BullMQ repeatable jobs deduplicated in Redis.

**Why:** Scaling `apps/api` or `apps/worker` beyond one replica causes `node-cron` to fire `N` duplicate daily scrapes per tick, and Playwright (`300–500 MB` per context) breaks Vercel Serverless limits. BullMQ guarantees a single daily execution regardless of replica count. *(Source: `pricetrail/docs/phase-01-architecture.md`)*

</details>

<details>
<summary><strong>Question 03 (Databases):</strong> How does MindTrack boot PostgreSQL with zero setup locally yet survive Vercel Serverless IPv4 restrictions in production?</summary>

<br />

**Decision:** Embedded `@electric-sql/pglite` locally + normalized Transaction/Session Pooler URIs (`src/lib/dbUrl.ts`) in production.

**Why:** New contributors can clone and run `npm run db:seed && npm run dev` without Docker or Postgres installed, while production `normalizeDatabaseUrl()` safely URL-encodes special password characters (`@`, `#`, `/`) and warns if a direct IPv6 Supabase host is pasted by mistake. *(Source: `mindwell/src/lib/dbUrl.ts`)*

</details>

---

<a id="credentials"></a>
## Credentials & Coding Profiles

| Platform / Credential | Verification Scope | Reference |
| :--- | :--- | :--- |
| **HackerRank — Python** | Gold (`5-Star`) Problem Solving Badge &amp; **Certified Python Developer** | [Profile ↗](https://www.hackerrank.com/profile/khush7217553287) · [Certificate ↗](https://www.hackerrank.com/certificates/f1ed70f77049) |
| **HackerRank — SQL** | **Certified SQL Developer** (`JOIN`, `GROUP BY`, Aggregations) | [Certificate ↗](https://www.hackerrank.com/certificates/3d610aa45759) |
| **Kaggle** | **Python Coder Badge** | [Verification ↗](https://www.kaggle.com/certification/badges/kushbhardwaj72/30) |
| **British Airways (Forage)** | **Data Science Job Simulation** — Predictive Modeling &amp; Business Analytics | [Certificate ↗](https://drive.google.com/file/d/1APIBcMIpBgxXuody56E1feS5AtwGK6Rk/view) |
| **LeetCode** | Ongoing Algorithmic &amp; Data Structures Practice | [`leetcode.com/u/kush968` ↗](https://leetcode.com/u/kush968/) |

---

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/colophon-dark.svg" />
  <img src="./assets/colophon-light.svg" alt="Editorial Profile Colophon" width="100%" />
</picture>

<br />

<sub>
  <a href="#top"><strong>Back to Top ↑</strong></a> &nbsp;·&nbsp;
  <a href="https://kush-bhardwaj.vercel.app/">Portfolio</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/kush-bhardwaj-73a65628b/">LinkedIn</a> &nbsp;·&nbsp;
  <a href="https://github.com/KUSH-Q-37?tab=repositories">All 12 Repositories</a>
</sub>

</div>

# PackConnect — Peer Advice Portal

[![Build](https://github.com/KrishnaAttili10/PackConnect/actions/workflows/build.yml/badge.svg?branch=development)](https://github.com/KrishnaAttili10/PackConnect/actions/workflows/build.yml?query=branch%3Adevelopment)

[![Tests and Quality](https://img.shields.io/github/actions/workflow/status/KrishnaAttili10/PackConnect/ci.yml?branch=development&label=Tests%20%26%20Quality)](https://github.com/KrishnaAttili10/PackConnect/actions/workflows/ci.yml?query=branch%3Adevelopment)

[![Coverage](https://codecov.io/gh/KrishnaAttili10/PackConnect/branch/development/graph/badge.svg)](https://app.codecov.io/gh/KrishnaAttili10/PackConnect/tree/development)


[![Code Style](https://img.shields.io/github/actions/workflow/status/KrishnaAttili10/PackConnect/style.yml?branch=development&label=Code%20Style)](https://github.com/KrishnaAttili10/PackConnect/actions/workflows/style.yml?query=branch%3Adevelopment)



[![Formatter](https://img.shields.io/github/actions/workflow/status/KrishnaAttili10/PackConnect/formatter.yml?branch=development&label=Formatter)](https://github.com/KrishnaAttili10/PackConnect/actions/workflows/formatter.yml?query=branch%3Adevelopment)


[![Syntax](https://img.shields.io/github/actions/workflow/status/KrishnaAttili10/PackConnect/syntax.yml?branch=development&label=Syntax)](https://github.com/KrishnaAttili10/PackConnect/actions/workflows/syntax.yml?query=branch%3Adevelopment)



[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23543676.svg)](https://doi.org/10.5281/zenodo.23543676)

https://github.com/user-attachments/assets/82aaf4df-0ac4-4ef6-b0de-17c9c26e1e60

PackConnect is a student-to-student peer-advice discovery portal being developed for NC State University. Students can search by course code or title to find peers who completed the course and volunteered to share advice.

> **Project status:** Early working prototype. The application includes account registration and persistent student profiles. Login uses password verification and session cookies. All application data persists in Supabase PostgreSQL; acceptance unlocks private two-person chat. Course histories remain self-reported.

See the [Step 1 baseline audit](docs/STEP_1_AUDIT.md) for verified behavior, limitations, and outstanding work.

## Current features

- **Course Q&A board:** signed-in members can post course questions, answer, and search reusable advice. The question author can select a helpful answer. Filter by course and helpful-answer status. Apply migrations first; see [setup, permissions and demo](docs/COURSE_QA.md).

- Register an account with email, password, and a student profile. Passwords are hashed; emails remain private. Advising is optional.
- Create and edit profiles with completed/current courses, skills, and advice topics. Only the signed-in owner can edit their profile; the API rejects unauthenticated or non-owner updates.
- Set an open-request limit and pause new advice requests until a chosen date. Search and profiles show availability and capacity; the backend prevents concurrent overbooking. Complete accepted advice from Requests to free a slot and keep read-only message history. See [availability and migration instructions](docs/ADVISOR_AVAILABILITY.md).
- Search by course code (for example, `CSC 510`) or title (for example, `Software Engineering`). Filter by program, year, skills, advice topics, and advising availability.
- Course search suggests up to ten courses from registered students' completed-course histories. Suggestions show the NC State catalog title when available. Select a suggestion with the mouse or keyboard to search its code, or submit the title to find peers across matching courses. Search treats `CSC510`, `csc 510`, and `CSC-510` alike. See [catalog source and search behavior](docs/COURSE_AUTOCOMPLETE.md).
- Search lists registered students only, including confirmed Supabase Auth users linked through `students.auth_user_id` and accounts registered in this app. Profiles without a linked registered account are excluded from results. By default, results include students who opted in, are not paused, and have capacity; turning off the availability filter also includes registered students who are not currently advising.
- Send persistent advice requests, view incoming/outgoing requests, and accept or decline as the recipient.
- View a student's profile, including program, year, bio, interests, and completed courses (as returned by the API).
- Store accounts, profiles, courses, requests, chat, and notifications in Supabase PostgreSQL.
- Get in-app bell notifications for incoming requests, request decisions, and new chat messages. Read/unread state is saved per account.
- Chat privately after acceptance. Both participants can send messages of up to 2,000 characters, and conversations persist across visits. Open chats refresh every three seconds.
- Review an advisor after completing advice. Requesters can submit one 1–5 helpfulness rating and an optional comment per completed request, from Outgoing requests or message history. Advisor profiles show the average, review count, and latest course-specific feedback. Apply migrations before using reviews.
- **Ranked advisor matching:** enter a course and "What do you need help with?" to rank advisors by topic fit, ratings, helpful Q&A answers, and free capacity, with a Best match badge and reasons for each result. Apply migrations and embed profiles first; see [advisor matching](docs/ADVISOR_MATCHING.md) and the [M0 evaluation](eval/README.md).

New request and community tools include cancellation, seven-day expiration,
a conversation inbox, block/report controls with moderator review, password
recovery, and meeting proposals with calendar export. See [setup and behavior](docs/COMMUNITY_FEATURES.md),
including SMTP configuration and moderator assignment.

## Advisor matching

Peer search lists advisors by name. Advisor matching ranks them for a course and
a short description of what you need, and explains each ranking with reason chips.
It combines Postgres full-text search, per-field embeddings in pgvector, reviews,
helpful Q&A answers, and free capacity. Setup, the API, the scoring formula and
limitations are in [docs/ADVISOR_MATCHING.md](docs/ADVISOR_MATCHING.md). The
synthetic M0 evaluation that tests whether it beats course-only search is in
[eval/README.md](eval/README.md).

M0 headline (held-out seed 2): hybrid reaches 68.3% top-3 suitability, against 21.7% for course-only and 22.5% for keyword-only. The new claim (beats keyword-only) passes; the inherited 80% target is not met. See [eval/results.md](eval/results.md) and [eval/README.md](eval/README.md).

## Tech stack

| Layer | Technology |
| --- | --- |
| Frontend | React + Vite |
| Backend | Python + Flask + Flask-CORS |
| Database | Supabase PostgreSQL (Psycopg) |
| Development environment | PyCharm or any code editor |

## Project structure

```text
PackConnect/
├── backend/
│   ├── app.py             # Flask API and database initialization
│   ├── database.py        # Transactional Supabase PostgreSQL connections
│   └── migrate.py         # Explicit versioned schema migrations
├── frontend/
│   ├── src/
│   │   ├── App.jsx        # Search and student profile UI
│   │   ├── App.css
│   │   └── index.css
│   ├── package.json
│   └── package-lock.json
├── .gitignore
└── README.md
```

## Prerequisites

Install:

- **Python 3.11 or later** (use a version supported by the project's Flask dependencies).
- **Node.js 24 LTS** (recommended for the current Vite/Rolldown setup) and npm.
- **Git** to clone the repository.

You do **not** need Visual Studio or Visual Studio Build Tools to run this prototype. PyCharm is optional.

Check your installed versions:

```powershell
python --version
node -v
npm -v
git --version
```

## Run locally (Windows / PowerShell)

### 1. Clone the repository

```powershell
git clone https://github.com/kkattili_ncstate/PackConnect.git
cd PackConnect
```

If you've already cloned it, open a terminal in the existing project folder instead.

### 2. Start the Flask backend

From the **repository root**, create and activate a Python virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install backend dependencies:

```powershell
python -m pip install -r backend/requirements.txt
```

Configure `backend/.env` using [the Supabase setup instructions](docs/SUPABASE.md).
`SUPABASE_DB_URL` must be a PostgreSQL connection string, not the HTTPS API URL.
Apply migrations, then start Flask:

```powershell
python backend/migrate.py
python backend/app.py
```

The backend should report:

```text
Running on http://127.0.0.1:5000
```

Flask connects to Supabase; it creates no local database or sample profiles. Leave this terminal running.

> **PowerShell note:** If script execution is blocked when activating the virtual environment, you can skip activation and run `.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt` followed by `.\.venv\Scripts\python.exe backend/app.py`.

### 3. Start the React frontend

Open a **second terminal** in the repository root:

```powershell
cd frontend
npm ci
npm run dev
```

`npm ci` installs dependencies from `package-lock.json`. If the lockfile is missing, use `npm install` instead.

Vite should print a local URL, usually:

```text
http://localhost:5173/
```

Open that URL in your browser. **The frontend is the actual website; port 5000 serves only the API.**

### 4. Try the application

1. Search for `CSC 510` or `Software Engineering`.
2. Results depend on registered advisors in your Supabase project. Create an advisor account with `CSC 510` in its completed courses to try the search.
3. Click **View Profile** to see a student's details.
4. Try `CSC 540` or `CSC 515` for other matches.
5. To try requests and chat, create two accounts, opt the recipient into advising, and sign into them in separate browser profiles or a normal/incognito window. Send a request from a registered student profile. Accept it in the recipient's **Requests ? Incoming** tab, then open chat from either account. Seed profiles have no accounts and cannot receive requests.

## API endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/api/health` | Returns `{"status":"ok"}` |
| POST | `/api/auth/register` | Creates an account and student profile; returns 201, 400 for invalid input, or 409 for a duplicate email |
| GET | `/api/students/search?course=CSC%20510` | Finds opted-in students who completed a course matching the entered code or title |
| GET | `/api/courses?q=software%20engineering` | Suggests up to ten distinct completed-course codes by code prefix or partial title; includes known titles |
| GET | `/api/students/1` | Retrieves a student's full profile |
| GET / POST | `/api/requests` | List your requests or create one for another registered advisor |
| PATCH | `/api/requests/1` | Recipient accepts/declines a pending request |
| GET / POST | `/api/requests/1/messages` | Read/send messages after acceptance; participants only |

Quick browser checks:

- [Backend health](http://127.0.0.1:5000/api/health)
- [CSC 510 search](http://127.0.0.1:5000/api/students/search?course=CSC%20510)
- [Frontend](http://localhost:5173/)

### Account registration

Apply migrations with `python backend/migrate.py`, then restart the backend. Click **Create account** in the frontend header. Enter your name, email, a password of 12–128 characters, program, and year. Optional fields include bio, interests, and comma-separated completed courses. Opt in to advising to appear in searches for those courses.

The registration API accepts `name`, `email`, `password`, `program`, and `year`, plus optional `bio`, `interests`, `completed_courses` (an array of course codes), and `willing_to_advise` (a boolean, defaulting to false). Email uniqueness ignores case. Account and profile creation are transactional. After registration, sign in on the login page. Email verification is not yet implemented. Course completion is self-reported.

## Development notes

- The frontend uses same-origin `/api` requests. Vite proxies them to `http://127.0.0.1:5000`; restart Vite after updating its configuration. Production hosting must proxy `/api` to Flask as well.
- Vite usually runs on port **5173**. If that port is busy, use the URL printed by `npm run dev`.
- Flask runs in **debug mode** for local development. Do not deploy the development server to production.
- Supabase PostgreSQL is the only active storage backend. Existing SQLite files are ignored, left untouched, and never opened by the application. They are not imported automatically.
- The example students are fictional; no real student information is required for the prototype.
- Requests and chat use the signed-in account identity. Only the two participants can read requests/conversations, and only the recipient can accept or decline. Email/push notifications are not implemented.
- Backend checks require a dedicated localhost `TEST_DATABASE_URL`; see [verification instructions](docs/SUPABASE.md). Run frontend checks with `npm test`, `npm run lint`, and `npm run build` from `frontend`. See [frontend testing](frontend/README.md) for interaction-test scenarios.

## Common troubleshooting

**`python: can't open file 'backend/app.py'`**  
Make sure you're in the repository root (`PackConnect`) when running `python backend/app.py`.

**The frontend says it cannot connect to Flask**  
Start the backend in a separate terminal and check [the health endpoint](http://127.0.0.1:5000/api/health).

**`Cannot find native binding` (Rolldown)**  
Use a supported Node.js version (Node 24 LTS recommended), then from the `frontend` folder run:

```powershell
Remove-Item -Recurse -Force .\node_modules
npm ci --include=optional
npm run dev
```

If `npm ci` cannot run because the lockfile is missing, use `npm install --include=optional`.

**PowerShell says `Activate.ps1` cannot be loaded**  
Use the direct virtual-environment Python commands in the backend setup section instead.

## Working with Git

Before starting work, pull the latest changes:

```powershell
git pull origin main
```

Create a feature branch for your changes:

```powershell
git switch -c feature/short-description
```

After making changes:

```powershell
git add .
git commit -m "Describe your change"
git push -u origin feature/short-description
```

Open a pull request on GitHub for team review before merging into `main`.

## Planned improvements

- Email verification and login rate limiting (password recovery has its own rate limits).
- Course completion reporting and richer course discovery.
- Message read receipts, notifications, and conversation management.
- Improved testing, validation, privacy, and deployment configuration.

---

**Repository:** https://github.com/kkattili_ncstate/PackConnect

### Supabase connection setup

Set `SUPABASE_DB_URL` in `backend/.env` to the PostgreSQL **Session pooler**
connection string from Supabase's Connect panel, including the database password.
Run `python backend/migrate.py` before starting Flask. `SUPABASE_URL` and
`SUPABASE_SECRET_KEY` configure the optional SDK used by live integration tests;
they are separate from the database connection string.

All routes use Supabase PostgreSQL. There is no SQLite fallback and no automatic
sample seeding or local-data import. Existing `.db` files are left untouched as
unused backups. Keep credentials out of Git and the frontend. See
[Supabase setup, migrations, and verification](docs/SUPABASE.md).

### Automated checks

GitHub Actions runs backend tests, frontend interaction tests, ESLint, and the frontend production
build on every push and pull request. No private credentials are required. See
[CI instructions](docs/CONTINUOUS_INTEGRATION.md) for local commands and how to
inspect a run. The build badge links to the live workflow evidence.

### Login and public pages

Open the Vite URL to reach the login landing page. Create an account, then sign
in with its email and password to open `#/app`. Existing fictional seed students
have no login accounts. About, Privacy policy, and Terms & conditions are
available without signing in. These informational policy pages describe the
prototype and should be reviewed by the project team before public deployment.

Sessions use an HttpOnly, SameSite=Lax cookie and expire after eight hours.
Refresh restores a valid session; Sign out clears it. For stable sessions across
backend restarts, set `FLASK_SECRET_KEY` to a strong private value in `backend/.env`.
Without it, development uses a fresh random key per process. Use HTTPS and set
`COOKIE_SECURE=true` when deploying. The login gate controls frontend navigation;
Profile updates require the signed-in owner. Standalone profile creation is
retired (410); registration creates the account and its profile transactionally. Chat and advice requests require authentication
and participant access. Email verification and login rate
limiting remain planned. Password recovery is available after configuring SMTP; see [community setup](docs/COMMUNITY_FEATURES.md).

### Workspace pages

- `#/app`: Find peers with course search, collapsible advanced filters, and removable filter chips.
- `#/app/students/<id>`: A dedicated student profile, including an advice request form for registered advisors and chat links for existing connections.
- `#/app/profile`: Your own profile, with an Edit Profile button.
- `#/app/profile/edit`: Edit your own profile; Save persists changes and Cancel discards edits.
- `#/app/requests`: Incoming/Outgoing history, accept/decline, sender cancellation, expiration, and completion.
- `#/app/conversations`: Conversation previews and unread counts.
- `#/app/blocked`: Manage blocked students.
- `#/app/moderation`: Report review for assigned moderators.
- `#/forgot-password`: Request a password recovery email.

Shared navigation includes a mobile menu. Profile links support refresh and
browser Back/Forward. Profiles are created during registration; the search page
no longer offers duplicate profile creation. `PUT /api/students/<id>` returns
401 without a session, 403 for another user's profile, and 400 for invalid input.
Permission failures do not modify profile or course records.

### Persistent requests and private chat

Apply migrations before restarting Flask. Existing Supabase
profiles, accounts, and legacy messages are retained. Old unauthenticated
messages are not imported into private conversations because they lack verified
sender identities. The previous `/api/students/<id>/messages` endpoint now
returns 410; clients must use accepted-request conversations.

`#/app/chat/<request-id>` opens a conversation. Only its sender and recipient can
read or send messages, and only after acceptance. One pending/accepted connection
is allowed per student pair, including requests in the opposite direction.
Declined requests stay in history, and a new request may be sent. Accepted or
declined decisions cannot be reversed through the API. Either participant can mark accepted advice completed to release capacity and retain read-only history. Turning off future advice
availability does not delete existing connections or messages.

The Requests list refreshes on navigation and every eight seconds. Open chats
poll every three seconds and fetch history in batches of 100. Requests/messages
survive reloads and backend restarts; sign in again if a development restart
invalidates your session. See [messaging API and test instructions](docs/MESSAGING.md).

### Notifications

The header bell shows unread updates for new connection requests, accepted or
declined requests, and new chat messages. Open it to inspect updates. Selecting
an update marks it read and opens the relevant inbox, outgoing request, or chat.
**Mark all as read** clears the unread state for updates up to the latest loaded
notification, preserving newer arrivals. Read state persists across visits.

Read actions update the badge immediately, restore its prior state if saving
fails, and receive the remaining unread count directly from the save response.
They no longer wait for an additional notification fetch. The backend reuses a
small connection pool and shares one connection between messaging authentication
and its route. After pulling these changes, install `backend/requirements.txt`
and restart Flask. No additional database migration is needed for this
performance update. See [verification details](docs/NOTIFICATION_PERFORMANCE.md).

Notifications refresh every five seconds while the app is open. No browser
permission is needed; these are in-app alerts, not email or operating-system
push notifications. Apply migrations before restarting Flask to prepare notification storage.
Existing pending requests and completed decisions are backfilled once without
resetting previously read updates. The panel shows the latest 50 events; the
badge counts all unread events. Chat message content is not included in the
notification preview. All notification APIs are scoped to the signed-in account.

### Existing Supabase Auth registrations

Students registered through Supabase Auth can use the same app login with their
existing email and password. The backend verifies those credentials with Supabase
and loads the existing profile by `students.auth_user_id`. It does not match by
name, copy passwords, or create a second profile. The email must be confirmed and
the profile must already have the matching Supabase user ID; missing links require
project-team review rather than automatic linking by email.

Set `SUPABASE_URL` and `SUPABASE_PUBLISHABLE_KEY` (or `SUPABASE_ANON_KEY`) in
`backend/.env`. The server-only `SUPABASE_SECRET_KEY` is also supported as a
fallback. Supabase users are visible in search and can receive requests before
their first app login. After signing in, they can accept/decline, chat, edit their
own profile, and read notifications using the same Flask session flow. Existing
Flask accounts continue to work. No new database migration is needed.

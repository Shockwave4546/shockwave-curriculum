# Azure / hosting approach: handoff for a fresh session (2026-10-08)

Written so a new session can revisit the whole Azure and hosting direction **without the old chat**.
Everything here was checked on the dates shown; prices are West US 2 pay-as-you-go retail (Azure Retail
Prices API, 2026-10-07) and should be re-checked before a purchase.

> **Status 2026-10-24: everything in section 0 is deployed and running.** Sections 1-6 below are
> history from 2026-10-08 (their "not built / not created" rows are out of date). Current docs:
> academy repo `docs/deploy-azure-academy.md` (Web + Piston VMs, codeacademy.dovershockwave.org),
> `docs/backups.md` (locked WORM backups, daily report email), `docs/data-structure.md` (accounts and
> rules); shockwave-openproject repo `docs/deploy-azure.md` (OpenProject VM, projects.dovershockwave.org)
> and `docs/instructor-guide.md` (the bootcamp). Since then: an admin password reset or new account no
> longer forces a password change unless the admin ticks the box (2026-10-24); OpenProject's Enterprise
> banners are hidden and its sample projects are private (2026-10-24).
>
> **2026-10-25/26:**
>
> - **OpenProject bootcamp revamp (built and live):**
>   - 49 lessons, a Practice Season with stage reviews, an Engineering Journal wiki, and an illustrated
>     guide at codeacademy `/bootcamp-guide/`.
>   - Site working days are the meeting days (Mon/Wed/Thu/Sat/Sun).
>   - See shockwave-openproject `docs/bootcamp-revamp.md` (status and every decision) and
>     `docs/instructor-guide.md`.
> - **Academy:**
>   - Chapter 1.2 text and narration say the Piston code checker is live.
>   - 1.1 explains how progress is saved, with **Mark complete** on lessons that have no exercises.
>   - Tracks after Optional Advanced are staff-only for now.
>   - See the academy's `docs/site-wireflow.html`, "As built".
> - **Deploys of the academy site:** Joe runs the rsync himself (Claude Code's auto mode blocks it as a
>   production deploy).
>
> **10-27/10-28-2026:**
>
> - **Micro-Parsons:** each question now lists every other correct order in **Also accepted**, and the
>   academy accepts them. Long fragment lines wrap, and the sidebar starts collapsed on phones. The rules
>   are in `docs/exercise-authoring-conventions.md` (rule 6); the harnesses are in `tools/parsons_orders/`,
>   and the reports and brief are in `docs/parsons-orders/`.
> - **WPILib version:** the course uses `whenExited` (allwpilib `main`), which isn't in the 2027.0.0-alpha-7
>   release or our Piston jars yet. Track it in `docs/wpilib-version-tracking.md`.
> - **Bootcamp:** first real student copy `bootcamp-oliver` (PM track), status reminder on every copy's
>   Overview, and the 1.1 status callout. See shockwave-openproject `docs/bootcamp-revamp.md`.
> - **Heavy local jobs:** run them under a `systemd-run --user --scope -p MemoryMax=...` cap (a 10-27
>   out-of-memory crash killed the Claude app).
>
> **10-28-2026: Java Tracks.** The academy serves every lesson and worked example of Java I, Java II and
> Optional Advanced on one page, at `/java-tracks/` (with a PDF), linked from the Tracks page. Rebuild it
> with the academy's `python3 scripts/java-tracks.py` after bumping the submodule. Run it from a regular
> terminal (Ctrl+Alt+T): the snap Chromium that prints the PDF won't start inside the Claude app. The
> same applies to the bootcamp guide's PDF.
>
> **10-28-2026: team number.** Our team is **4546**. Examples 1.2, 5.1, 5.2, 5.4, 5.5, 6.1 and 7.3, lesson 6.1,
> narrated lesson 6.1 (and its build script) and review ch06 now say 4546 (20 places). **1622** stays where
> it is a scouted team (examples 9.3, 15, 28.1, exercise 9.8). Java Tracks HTML + PDF rebuilt and deployed.
>
> **10-28/10-29-2026: ops.**
>
> - **SSH key replaced:** the old `academy_azure` key lost its passphrase. The new key `~/.ssh/shockwave_azure` was added
>   through the Azure portal and the old one removed from all 3 VMs; `~/.ssh/config` uses `IdentityAgent none`. See the
>   academy's `docs/deploy-azure-academy.md` (step 4.4 note).
> - **OpenProject uploads fixed:** Rails commands run as root had left `/tmp/carrierwave` and `/tmp/op_uploaded_files`
>   root-owned in the container, so uploads failed. Both folders now belong to `app`, and `bootcamp/bootcamp.py` runs
>   Rails as `app` (`podman exec -u app`). See shockwave-openproject `docs/deploy-azure.md`, Troubleshooting.
> - **Podman review:** nothing missing. Watch the OpenProject VM's memory (3.8 GB, swap in use); the resize option is in
>   its deploy doc.
> - **Laptop:** swap is now 8 GB; the global `~/.claude/CLAUDE.md` has a "Cap memory-heavy jobs" rule;
>   `~/bin/mariadb-start` and `~/bin/mariadb-stop` start and stop the local `academy_mariadb` container.
>
> **11-10-2026: Playground.** Students can run any Java on Piston from the new **Playground** page (sidebar,
> `/playground`), with an optional input box for `Scanner`. Not graded, and code stays in the browser. The last exercise
> file of Ch.4, 6, 9, 13, 18, 26 and 28 now ends with a `## Playground` stop (ideas + starting program). Format:
> `docs/exercise-authoring-conventions.md`, "Playground stops". Academy 377a92c + a2ee8b0, curriculum 6b21f46.
> Tested locally against Piston (output, compile error, crash, endless loop, input). Site deployed 11-10-2026
> (site rsync only, back end unchanged); live pages checked. Joe to confirm one Run on the live site.
>
> **11-10-2026: Library.** Printable docs moved to **https://codeacademy.dovershockwave.org/library/** (an index page, not
> linked from the app; Joe shares it in Slack): `/library/java-tracks/` and `/library/bootcamp-guide/`, each with its
> PDF. The "Java Tracks: all on one page" card is gone from Tracks. The old `/java-tracks/` and `/bootcamp-guide/` are
> redirect pages (the OpenProject wiki still links the old guide address; the repo's wiki seed now has the new one).
> Academy 9d417ca, shockwave-openproject 36c5e9d. Deployed and checked live.
>
> **11-29-2026: Micro-Parsons fix.** Multi-line fragments (a fenced block in a fragment list item) showed blank: 2.5
> (c, i), 4.1 (h), 4.2 (j), 21 (a, l). Fixed in the app (academy c4fcae5), all 4 solved and checked, deployed.
> The laptop's `node_modules` had been removed by a cleanup; restored with `npm ci` (locked versions, nothing new).
> Java is also gone from the laptop. `npm audit` listed 24 issues in the build tools (see the next entry).
>
> **11-29-2026: security tracking.** Security updates are now tracked in the academy's **`docs/security-updates.md`**
> (components, how to check each, waiting items, open findings, a log). `npm audit fix` (in-range only, academy
> 95f4e5f): 24 → 11 findings, 0 critical. **The live site is NOT redeployed with it: on hold until Joe says go.**
> Not yet checked: back-end Python pins, Piston, OpenProject 17.9.3, Ubuntu updates on the 3 VMs.
>
> **11-29/11-30-2026: security fixes.** First full check (read-only, Sonnet agent, brief: academy
> `docs/security-check-brief.md`). Done: **OpenProject 17.9.3 → 17.9.8** (2 critical + 1 high advisories) and **all 3 VMs
> rebooted** onto kernel 7.0.0-1020 (scheduled 2am run 11-30, all checks passed; scripts: shockwave-openproject
> `ops/upgrade-openproject.sh`, academy `ops/reboot-vm.sh`). Laptop Node → 22.23.5 from nodejs.org (verified). Still
> waiting for Joe: Java in Piston, `opentelemetry-api` 1.45.2, MariaDB container, better-sqlite3, and the held site deploy.
> **11-30-2026 (later): all five done.** Site deployed; Piston's `25.0.1` package (really Temurin 25.0.4.1) got
> Temurin 25.0.5.1 swapped in place (label kept; 60/60 coding exercises pass; steps in academy
> `docs/deploy-azure-academy.md` 5.2); `opentelemetry-api` 1.45.2 live; laptop MariaDB 11.8.10; better-sqlite3 13.2.0
> (local, build-time). Details: academy `docs/security-updates.md` log.

## 0. Decision (2026-10-08 session): three separate Azure VMs

Joe re-evaluated the hosting and **chose three separate x64 VMs on Azure** (Web, Piston, OpenProject),
paid from the **Azure Sponsorship credit: $2,000/year, confirmed by Joe in the portal on 2026-10-08**.
This supersedes the open A/B/C question in section 3 (it is closest to the old option B, with OpenProject
added and MariaDB instead of SQLite). Prices below are **East US 2** pay-as-you-go retail from the
Azure Retail Prices API on 2026-10-08, 730 h/month; re-check before creating anything.

### 0.1 Configuration and cost

| | OpenProject | Web (Academy) | Piston |
|---|---|---|---|
| Size | `Standard_B2als_v2` | `Standard_B2als_v2` | `Standard_B2als_v2` |
| CPU / RAM | 2 vCPU AMD x64 (burstable) / 4 GiB | same | same |
| OS | Ubuntu 26.04 LTS (`Canonical:ubuntu-26_04-lts`, offered in eastus2) or 24.04 LTS | same | same |
| Compute ($0.0376/h) | $27.448 | $27.448 | $27.448 |
| OS disk: Premium SSD **P4 32 GiB LRS** (OS + app + data, one per VM) | $4.800 | $4.800 | $4.800 |
| Standard static public IPv4 ($0.005/h) | $3.650 | $3.650 | **none: private, reached from Web over the VNet** |
| **Per month / per year** | **$35.898 / $430.78** | **$35.898 / $430.78** | **$32.248 / $386.98** |

**Total: $104.04/month, $1,248.53/year** (about $751 of the credit left). Database backups add under
$1/year (0.3). Not included: outbound data over the free 100 GB/month.

Free or no charge: VNet, network security groups, the Linux OS, DNS (stays on **DreamHost**), TLS
(**Let's Encrypt**). Admin SSH to Piston goes through the Web VM (jump host).

### 0.2 Why this choice (alternatives checked and rejected)

- **x64 only.** `B2als_v2` is x64 (AMD); the "p" sizes (`B2pls_v2`) are Arm and are not used. **No x64 size
  has 4 vCPU with 4 GiB**; the smallest 4-vCPU x64 size has 8 GiB, and the cheapest is `B4als_v2` ($97.09/mo).
- **Combining Web + Piston on one bigger VM costs more:** `B4als_v2` is more than two `B2als_v2`
  ($0.133/h vs 2 x $0.0376/h). Option "Web + Piston on a B4als_v2" = $1,697/yr. Sharing one `B2als_v2`
  ($862/yr) was cheaper but rejected: CPU contention during class, and the privileged Piston sandbox would
  sit on the internet-facing machine.
- **Container services:** Container Apps and Container Instances **don't allow privileged containers**, so
  **Piston can't run there**. For OpenProject (always on) they cost more than a VM: Container Apps about
  $46-152/mo + a separate Postgres ($12.41/mo B1ms + storage); Container Instances about $72/mo + Postgres;
  App Service B3 about $65 with Postgres. AKS nodes are VMs, so no saving.
- **OpenProject sizing:** the official minimum (4 cores, 4 GB) is for up to 200 users. Ours: **at most 4
  active users and 10 accounts**, so 2 vCPU / 4 GiB is enough. Watch memory; resizing to `B2as_v2` (8 GiB)
  adds $27.45/mo.
- **Regions:** no US region is cheaper than East US 2 / West US 2 / West US 3 (East US is $1.44/mo more).
  Central India is about 30% cheaper but means US-India latency and minors' data abroad. Israel Northwest
  and Jio India are not available to this subscription.
- **Extra disk later (not needed now):** a second P4 32 GiB data disk is +$4.80/mo; growing the OS disk to
  P6 64 GiB is +$4.48/mo; a Standard SSD E4 data disk is +$2.40/mo plus per-operation fees.

### 0.3 Backups: databases only

Only the databases hold data that can't be rebuilt. The Web app comes from GitHub, OpenProject from its
image, Piston from `tools/piston/`, and Let's Encrypt certificates are reissued. **No VM-level backup**:
Azure Backup would be $5/VM/month plus vault storage, and wasn't chosen.

| What | How | Schedule |
|---|---|---|
| Users / progress (**MariaDB**, on the Web VM) | `mariadb-dump`, compressed | daily cron on the Web VM |
| OpenProject database **and attachments** (attachments are on disk, not in the database) | OpenProject's built-in backup command | daily cron on the OpenProject VM |
| Upload | `curl` with a **write-only SAS** (stored access policy, so it can be revoked); no new tool | same cron job |

**Retention:** 14 daily copies (can drop to 7) + 6 monthly copies (the last day of each month).

| Container | Tier | Immutability (WORM) | Lifecycle delete rule |
|---|---|---|---|
| `daily` | **Hot** (Cool/Cold have 30/90-day minimum charges) | time-based retention **14 days**, locked | delete after **15 days** |
| `monthly` | **Cold** (set on upload) | time-based retention **183 days**, locked | delete after **184 days** |

- **Estimated size:** about 1-40 GB in total (MariaDB about 1-5 MB/copy, OpenProject database about 10-50
  MB/copy, attachments 0-2 GB/copy). **Cost: about $0.03-0.56/month.**
- **Cron job:** dump, compress, upload to `daily/` with a **date-stamped name** (immutable files can't be
  overwritten). On the last day of the month, also upload to `monthly/` with tier Cold.
- **Azure does the deleting** (lifecycle rules), so the upload key needs no delete right. Write-only key +
  locked WORM: neither a compromised VM nor a stolen admin login can delete backups.
- **Setup:**
  1. In the portal, once (about 20 minutes): create the storage account, the 2 containers, the lifecycle rules and the SAS.
  2. Add a retention policy on each container (container > Access policy > Add policy > Time-based retention).
  3. **While still unlocked, test:** confirm a delete is refused, and confirm the lifecycle rule deletes a copy once it expires.
  4. Lock both policies.
  5. Write and test the cron script (about 1 hour).
- **WORM catches:** a locked policy can't be removed or shortened (it can be extended up to 5 times). The
  storage account can't be deleted until the last copy expires (up to about 6 months). Microsoft says immutability
  has no extra charge. **Unverified:** what happens if a lifecycle delete fires before retention ends
  (hence the 1-day margin and the test before locking).

### 0.4 Still open

- **Back end: FastAPI (Python)**, decided 2026-10-09; Nuxt stays a static front end. The reverse proxy routes
  `/api` and `/piston` to FastAPI. Packages to install once approved: 14 for FastAPI + `PyMySQL`.
- **Reverse proxy: nginx** (decided 2026-10-09). Ubuntu 26.04 `main`, 1.28.3, with Canonical security updates.
  Caddy was rejected: its Ubuntu package is 2.6.2 from 2022, in `universe`. TLS comes from `certbot`; the
  install method (Ubuntu `universe` package v4.0, or the certbot project's snap) is chosen at setup. The data structure is decided (2026-10-09): see the academy repo's
  `docs/data-structure.md`. **MariaDB on the Web VM.**
- Measure Piston on the real VM with `loadtest.py`; raise `PISTON_OUTPUT_MAX_SIZE`.
- Sections 3 and 6 below are kept as history.

## 1. What Joe wants to decide

How and where to host the **Shockwave Programming Academy** (the Nuxt app in `shockwave-programming-academy`,
which serves the curriculum) and its **code-execution engine (Piston)**, using as many free tiers as
possible and the **Microsoft Azure Sponsorship credit** for the rest. He has changed his mind more than
once and says he is "never tied to a single specific thing"; he explicitly wants to revisit the whole Azure
approach. **Do not assume any earlier choice is final**, but note what has been tested.

Standing preferences (also in memory): decisions one at a time with ranked options and pros/cons first;
no assumptions (ask); **no new packages or downloads without his approval**; keep the user tiers
**Team -> Admin Mentor -> Mentor / Parent / Student** whatever the host; students are minors.

## 2. Where things stand

| Piece | State |
|---|---|
| Curriculum content | Done and pushed: Ch.1-28 lessons, examples, exercises, 80 narrated lessons |
| Coding exercises | **60 pushed** (Ch.5-13, 15-26, 28), all verified on Piston; Ch.25 runs the real Commands v3 scheduler |
| Academy app | Pushed; all 60 coding exercises interactive **locally** (harness + full-program screens) |
| Piston (local dev machine) | Works (rootful Podman container `piston_api`, data `~/piston-data`). **Currently stopped: `sudo podman start piston_api`** |
| Piston gateway | Built, 24 tests, load-tested; **not deployed anywhere** (`tools/piston/gateway/`) |
| Back end (login, progress, teams) | **Not built.** Waiting on the host decision and on Joe's data-structure draft |
| `/piston/execute` on a deployed site | Missing: coding exercises work only under `nuxt dev` (dev proxy to local Piston) |
| Azure Piston VM, OpenProject VM | **Not created** |

Latest commits: curriculum `4603c1f`, academy `4a6a21c` (both pushed, clean).

### Hosting history in one paragraph
Started on **Azure Static Web Apps (SWA) Free**; the narrated pages made the site (305 MB without mp3
sources, 465 MB with) exceed SWA Free's 250 MB per-environment cap. Investigated Blob, SWA Standard,
Container Apps, a VM, and **DreamHost shared hosting**. DreamHost served the full site with no app changes
(upload 12 s; largest page loads in 665 ms; narration works). Joe then chose to keep everything on
DreamHost with a PHP + MySQL back end and keep only **Piston and OpenProject** on Azure, but later said he
may move the web app back to an Azure VM for ease. The SWA workflow is **disabled** (manual only) so pushes
don't deploy.

## 3. The open decision: where the web app lives (superseded 2026-10-08: see section 0)

| | **A: DreamHost web + Azure Piston VM** | **B: everything on Azure VMs** | **C: SWA Free + Blob + Functions + Azure SQL free** |
|---|---|---|---|
| Web hosting cost | $0 (existing plan) | web VM ~$35.90/mo (B2als_v2 $27.45 + disk $4.80 + IP $3.65) | $0 |
| Piston VM | ~$35.90/mo (public IP needed) | ~$32.25/mo (private) | ~$35.90/mo (public IP needed) |
| **Total** | **~$36/mo (~$431/yr)** | **~$68/mo (~$818/yr)** | **~$36/mo** |
| Back end | PHP 8.3/8.5 + MySQL (no packages) | Nuxt server mode (one TypeScript codebase); SQLite via the already-used `better-sqlite3` | Azure Functions (managed, HTTP only) + Azure SQL |
| Gateway exposure | **Public**: TLS with a pinned self-signed cert + secret (IP allow-list unreliable) | **Private** (same VNet) | **Public** (managed Functions have no managed identity, Key Vault or documented private network access) |
| Upkeep | none for web | patch + back up web VM, manage TLS cert | few moving parts but 3 services |
| Status | tested and working (static) | not built | not built |
| Catches | second codebase (PHP); public gateway | ~2x cost; ops work | narrated player messaging must change (cross-origin iframe); 3 new packages to approve; serverless SQL pauses when idle; SWA Free sign-in only supports Microsoft/GitHub + 25 invited users, so login would be custom |

Container Apps (scale to zero, ~$5/mo registry, cold start never measured) is **on hold**, not ruled out.
A cold-start test was planned and never run.

Why Azure alone is awkward: the narrated pages (214 MB) are the size problem. They can't be split to a
different origin without breaking two features of the app's iframe code (pause on tab change, mini-player
sizing) unless the player and app switch to `postMessage`.

My recommendation at the time: **A** (half the cost, working today, nothing to patch) unless Joe wants one
language and a fully private gateway (then **B**). Decision not made.

## 4. Verified facts worth keeping

**Azure account** (tenant Dover Shockwave Robotics). Subscriptions: **Microsoft Azure Sponsorship**
`965fa139-3b8a-4202-8680-bc674accfb87` (the default, holds everything), plus two empty Pay-As-You-Go
subscriptions `11f726b0-740e-4157-a35c-ba1b15e934cf` and `caa029b2-b7c2-450e-a06c-a539925c6786`.
Resource group `rg-joe.chan-6204`. Existing resources: Speech/Foundry accounts `joechan-9338-resource`
(S0) and `joechan-speech-f0` (F0) in westus3 (TTS), SWA `shockwave-academy` (Free, westus2, workflow
disabled), storage account `shockwavelatencytest` (a few MB, from the latency test; delete when no longer
needed). **Spend in the last 12 months: $1.06** (September TTS). The **Sponsorship credit balance is not
readable through the API** (see Microsoft's sponsorship page). The older plan assumed a **$2,000/year
Nonprofit credit** that doesn't roll over; it is not the same account and its status here is unverified.

**Prices** (per month, 730 h): B2als_v2 (2 vCPU, 4 GiB, burstable AMD) **$27.45**; B2s $30.37; B2ats_v2
(1 GiB) $6.86; B2as_v2 (8 GiB) $54.90; non-burstable F2s_v2 $61.76, D2as_v5 $62.78; Premium SSD 32 GiB
(P4) $4.80, Standard SSD E4 $2.40; Standard static public IPv4 $3.65; SWA Standard $9.00 (500 MB per
environment); Blob Hot LRS $0.0184/GB-month with the first 100 GB of outbound data free each month;
Container Registry Basic ~$5.07; Front Door Standard $35 base. **B2pls_v2 (Arm) $24.53 but Piston's
published image is amd64-only**; an Arm build would need our own image from an end-of-life Debian base
(about $35/year saved, not worth it yet).

**SWA limits:** Free 250 MB per environment (500 MB total), 100 GB/month bandwidth, 2 custom domains,
managed Functions (HTTP triggers only), preconfigured sign-in (Microsoft/GitHub), custom roles by
invitation (25). Azure SQL free offer: 100,000 vCore-seconds + 32 GB per month, free for the life of the
subscription, auto-pauses at the limit or continues at charge.

**DreamHost** (shell user `dsr_academy`, host `iad1-shared-b8-10.dreamhost.com`, subdomain
`academy.dovershockwave.org`, SSH key `~/.ssh/dreamhost_dsr_academy`): Shared Unlimited (no hard storage
cap); Ubuntu 24.04; PHP 8.3 default and 8.5 (openssl, curl, json, session, pdo_mysql, sodium; no
Composer); command-line `php` is 8.2; Python 3.12.3; Passenger present but off; `rsync` available;
HTTPS works. A full upload (315 MB) took 12 s. The site is behind a **panel password**
(Htaccess/WebDAV; deploys must skip `.htaccess` and `.htpasswd`). PHP's outbound IP is `173.236.249.141`
(one of ~50 on a shared server, so **no reliable IP allow-list**); PHP curl supports certificate pinning.
Note: the test upload there is of the Sept 27 build; the site's contents are stale.

**Piston and the gateway** (details in `tools/piston/README.md` and `tools/piston/gateway/README.md`):
- Piston kills a run at **3 CPU-seconds** and at 3 wall-seconds, and at **1024 bytes** of output
  (`PISTON_OUTPUT_MAX_SIZE`; raise it before real use). It has no login and must never be internet-facing.
- A Java run costs ~0.7-1.0 CPU-s (simple) to ~1.0-1.4 CPU-s (Ch.25 scheduler) after the installer sets
  `-XX:+UseSerialGC -XX:TieredStopAtLevel=1 ...`. Without those flags 3 simultaneous scheduler runs mostly
  failed.
- Measured on 2 CPUs: throughput is flat from 2 runs at once (about 1.4-2.8 runs/s); **more concurrency
  only slows each run**. Wall time at 4 at once: 1.4-2.0 s (simple), up to 2.8 s (scheduler, threads of one
  core). The gateway cap default is **3** (a setting; measure on the real VM with `loadtest.py`).
- Recommended VM: `Standard_B2als_v2` (~$32/mo with disk). Burstable is fine for classroom bursts
  (earns 36 credits/h, banks 864; one run is ~0.02 credit).
- WPILib setup for Ch.25: 8 WPILib jars (2027.0.0-alpha-7) + `quickbuf-runtime-1.4` (Joe approved
  2026-10-06) + our 40-line `command3-test-support` helper + two `--add-opens` flags, all installed by
  `tools/piston/install-wpilib-jars.sh` (needs sudo; restart Piston after). Real controller classes
  (`CommandXboxController`) can't be used headlessly (need WPILib's native library).
- Gateway contract for the back end: `POST /execute` with `Authorization: Bearer <secret>` and
  `X-Student-Id`; same JSON as Piston; only `language/version/files/stdin/args` forwarded; 429/503 with
  `Retry-After`; code never logged.

**The app's coding-exercise runner** (`app/utils/codingRunner.ts`) posts to **`/piston/execute`** on the
same origin; the dev server proxies it to local Piston. Any deployed host must serve that path (check the
student's login, then call the gateway).

## 5. Not done / loose ends

- ~~Host decision~~ (done, section 0) and ~~data structure~~ (done 2026-10-09: academy repo
  `docs/data-structure.md`, which answers the five old questions: who creates accounts, parent-student
  links, multiple roles/teams, a site-wide admin, password resets by admin, no email). Next: the **back
  end** (FastAPI; login with `password_hash`/scrypt, sessions, progress, teams).
- Create the **Piston VM** (private, no public IP unless option A/C), install Podman + Piston, run the install
  script, deploy the gateway (example systemd unit provided), raise `PISTON_OUTPUT_MAX_SIZE`, then run
  `loadtest.py` to set the cap. Also the **OpenProject VM** from the older plan
  (`~/.claude/plans/azure-piston-openproject-entra-id.md`, the Entra parts are superseded).
- A GitHub Actions deploy for whichever host is chosen (SWA's is manual-only now).
- Fix before real use: the SWA Free app and `shockwavelatencytest` are leftovers; the **Entra ID design is on
  hold** (login moved to MySQL accounts; Piston's gateway uses a shared secret instead of Entra tokens).
- Optional later: full-program polish, a playground at the end of each section (the gateway must keep
  accepting any code), possible Arm Piston image, Container Apps cold-start test.
- Docs that describe the old plan: `shockwave-programming-academy/docs/azure-deployment.md` (history +
  "If moving back to Azure") and `docs/dreamhost-deployment.md` (current state of the test).

## 6. Suggested agenda for the new session

1. Re-state the goals (free tiers first, Sponsorship credit second, minors' data, tiers kept).
2. Re-check the Sponsorship credit balance and any expiry (Joe, in the portal) because the whole cost
   comparison depends on it.
3. Walk the section 3 table; add anything Joe raised since (e.g. whether he'd run Nuxt in server mode, or
   keep DreamHost for static only with Azure Functions for the API).
4. Decide **A / B / C** (or a new option), then the back-end language, then the data structure.
5. Only then create Azure resources (pricing re-check first; create the Piston VM in a region near the web
   host; DreamHost is in Ashburn, VA, so East US is the closest Azure region, West US 2 was used for
   prices here).

## 7. Where to look

| Topic | File |
|---|---|
| Piston setup, limits, VM price table | `tools/piston/README.md` |
| Gateway, settings, measured concurrency | `tools/piston/gateway/README.md` (+ `gateway.py`, `test_gateway.py`, `loadtest.py`, `piston-gateway.service`) |
| Coding exercise design, Ch.25 headless scheduler | `docs/exercise-authoring-conventions.md` |
| Coding exercise briefs and outcomes | `docs/coding-exercises/brief.md` |
| Academy hosting docs | `shockwave-programming-academy/docs/azure-deployment.md`, `docs/dreamhost-deployment.md` |
| Older Azure architecture plan (partly superseded) | `~/.claude/plans/azure-piston-openproject-entra-id.md` |
| Academy status and plan | `~/.claude/plans/shockwave-programming-academy-phase1.md` |

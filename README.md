<a href="https://pralav-25.github.io/pairglass/"><img src="assets/pralav-pairglass.jpg" width="1120" alt="Pralav Singh (@pralav-25) — AI/ML Developer and Open Source Contributor. Open the Pairglass demo. The two lenses highlight 12 newly failing examples in orange."></a>

<p>
  <a href="https://pralav-singh-portfolio.vercel.app"><img src="assets/link-portfolio.svg" width="188" height="40" alt="Explore my portfolio"></a>
  <a href="mailto:singhpralav07@gmail.com"><img src="assets/link-email.svg" width="142" height="40" alt="Email Pralav"></a>
  <a href="https://pralav-25.github.io/shiftwatch/"><img src="assets/link-demo.svg" width="155" height="40" alt="Try the ShiftWatch dashboard"></a>
</p>

I'm Pralav, a B.Tech Artificial Intelligence student at SRMIST. I build Python tools for **model evaluation, data quality, and drift detection** and contribute to [open-source libraries](#open-source). I'm looking for a data science or machine learning internship.

## What did the average miss?

I built [**Pairglass**](https://github.com/pralav-25/pairglass) to compare two model runs on the same examples. In a synthetic demo with 400 cases, overall accuracy rose from **80% to 85%**. On the 40 Hindi examples, it fell from **90% to 60%**. Twelve answers went from right to wrong. None went the other way.

[**Inspect the 12 cases ↗**](https://pralav-25.github.io/pairglass/) · [Statistical method](https://github.com/pralav-25/pairglass/blob/main/docs/methodology.md) · [Run it in CI](https://github.com/pralav-25/pairglass#compare-your-own-results)

## Open source

As of December 2026, maintainers have merged [**33 of my pull requests across 20 public repositories**](https://github.com/search?q=is%3Apr+author%3Apralav-25+is%3Amerged+-user%3Apralav-25+is%3Apublic&type=pullrequests).

| Merged change | What changed for users |
| --- | --- |
| [pydash #599](https://github.com/dgilland/pydash/pull/599) | Fixed a bug that could replace the same match twice at a string boundary. Added regression tests for both ends of the string. |
| [python-utils #56](https://github.com/wolph/python-utils/pull/56) | Elapsed time stays accurate when the clocks change for daylight saving time. |
| [fast-copy #143](https://github.com/planttheidea/fast-copy/pull/143) | A copied `DataView` keeps its original byte range, even when it covers only part of a buffer. |
| [Open-MSS #3288](https://github.com/Open-MSS/MSS/pull/3288) | The in-app installation guides now give separate setup steps for the collaboration and map servers. |

I also contributed [124 Hindi translations for file handling and recovery in IngeCAD](https://github.com/ingelibre/ingecad/pull/158).

## Selected projects

<table>
<tr>
<td width="50%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/feature-shiftwatch-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/feature-shiftwatch-light.svg">
  <img src="assets/feature-shiftwatch-light.svg" width="500" alt="Models and monitoring: two distributions illustrate a shift in data">
</picture>
<h3>ShiftWatch</h3>
<p><strong>What happens when the data changes?</strong></p>
<p>In a UCI Wine experiment, shifting four features synthetically dropped accuracy from 98.1% to 53.7%. Explore each feature in the dashboard.</p>
<p><code>Python</code> <code>scikit-learn</code> <code>pandas</code> <code>React</code></p>
<p><a href="https://pralav-25.github.io/shiftwatch/"><strong>Try the dashboard ↗</strong></a> · <a href="https://github.com/pralav-25/shiftwatch">Code</a> · <a href="https://github.com/pralav-25/shiftwatch/blob/main/notebooks/wine-monitoring-analysis.ipynb">Notebook</a></p>
</td>
<td width="50%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/feature-dataset-gate-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/feature-dataset-gate-light.svg">
  <img src="assets/feature-dataset-gate-light.svg" width="500" alt="Data quality: a table passes through a validation gate">
</picture>
<h3>Dataset Gate</h3>
<p><strong>Catch bad data before the pipeline does.</strong></p>
<p>Check CSVs against 46 validation rules through a Python CLI, FastAPI, or GitHub Actions. Review failed checks in an offline report.</p>
<p><code>Python</code> <code>FastAPI</code> <code>SQLite</code> <code>pytest</code></p>
<p><a href="https://github.com/pralav-25/dataset-gate/blob/main/docs/github-actions.md"><strong>Add a data-quality check ↗</strong></a> · <a href="https://github.com/pralav-25/dataset-gate">Code</a> · <a href="https://github.com/pralav-25/dataset-gate/actions/workflows/action-smoke.yml">See it run</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/feature-interleave-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/feature-interleave-light.svg">
  <img src="assets/feature-interleave-light.svg" width="500" alt="Interactive systems: two worker traces meet at shared state">
</picture>
<h3>Interleave</h3>
<p><strong>Break the code. See why. Test the fix.</strong></p>
<p>Replay a race condition, change the order of operations, and test a fix. An optional local AI tutor explains the trace in your browser.</p>
<p><code>TypeScript</code> <code>React</code> <code>Cloudflare D1</code></p>
<p><a href="https://interleave-pralav.vercel.app"><strong>Open the lab ↗</strong></a> · <a href="https://github.com/pralav-25/interleave">Code</a> · <a href="https://github.com/pralav-25/interleave/blob/main/docs/MODEL.md">How it works</a></p>
</td>
<td width="50%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/feature-structiq-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/feature-structiq-light.svg">
  <img src="assets/feature-structiq-light.svg" width="500" alt="APIs and applications: a bridge connects mapped locations">
</picture>
<h3>StructIQ</h3>
<p><strong>From a reported issue to a recorded fix.</strong></p>
<p>A maintenance-workflow demo with private workspaces, asset maps, photo reports, public tracking, and an audit trail.</p>
<p><code>FastAPI</code> <code>SQLAlchemy</code> <code>PostgreSQL</code></p>
<p><a href="https://github.com/pralav-25/StructIQ#run-locally"><strong>Explore the project ↗</strong></a> · <a href="https://github.com/pralav-25/StructIQ">Code</a> · <a href="https://github.com/pralav-25/StructIQ/tree/main/tests">Tests</a></p>
</td>
</tr>
</table>

[Python Algorithm Lab](https://github.com/pralav-25/python-algorithm-lab) collects my algorithm implementations, runnable examples, and independent tests.

## Other projects

- [**RingFind**](https://github.com/pralav-25/RingFind) · An iPhone prototype for visual search. Crop a screenshot on device before sending it to Google Lens, or use a separate shortcut to share the full image with permission.
- [**RepoSentry**](https://github.com/pralav-25/RepoSentry) · A Python and Java desktop app that checks pinned dependencies against OSV advisories. Review findings by severity, keep scan history in SQLite, or export a CSV. [Sample repository](https://github.com/pralav-25/reposentry-demo)

<details>
<summary><strong>Tools I use</strong></summary>

| Data & ML | APIs & interfaces | Testing & delivery |
| :--- | :--- | :--- |
| Python · NumPy · pandas | FastAPI · SQLAlchemy | pytest · Ruff |
| scikit-learn · SciPy | PostgreSQL · SQLite | Git · GitHub Actions |
| Jupyter · Matplotlib | React · TypeScript · Tailwind | Reproducible experiments |

</details>

## Beyond the notebook

I edit **short-form and sports videos in DaVinci Resolve**.

[See my video work ↗](https://www.instagram.com/ig_sinisterrrr/) · [Visit my portfolio ↗](https://pralav-singh-portfolio.vercel.app)

<details>
<summary><strong>Engineering details and GitHub activity</strong></summary>

Some smaller changes show how I approach the edges of a project:

- [Protecting input files and making report writes atomic](https://github.com/pralav-25/shiftwatch/pull/1), with failure and file-alias regression tests.
- [Keeping missingness alerts consistent through export and reimport](https://github.com/pralav-25/shiftwatch/commit/6a23184133e213a17f5bc9ef07d634332cd39bec).
- [Rejecting malformed inventory updates without changing saved state](https://github.com/pralav-25/ResQChain/commit/4e277dfe1d7f28123315613d5367b84a00d8bf12).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/card-stats-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/card-stats-light.svg">
  <img src="assets/card-stats-light.svg" width="480" alt="Pralav Singh's GitHub activity summary, refreshed by the profile asset workflow">
</picture>

[Read the activity statistics as text](assets/card-stats.md) · [How this profile is maintained](docs/profile-maintenance.md)

</details>

---

**Have an internship, an interesting dataset, or a project to talk about?** [Email me](mailto:singhpralav07@gmail.com) · [LinkedIn](https://www.linkedin.com/in/pralavsingh/)

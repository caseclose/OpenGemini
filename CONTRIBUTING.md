# Contributing evidence

Use [the evidence form](https://github.com/caseclose/OpenGemini/issues/new/choose) for a new lead or a correction. Write in English when possible. Give a date, model, exact claim, stable public source and the strongest alternative explanation. For corrections, link the line or row that should change.

## How we assess a claim

- **Confirmed** means a primary disclosure directly supports the specific statement.
- **Observed** means a reproducible measurement at a named revision. State the byte range, tool and whether a digest came from the host.
- **Unverified** means provenance or corroboration is missing. A screenshot, filename, license tag or repeated story alone cannot establish authenticity.
- **Disputed** means concrete counterevidence exists. Identify the exact artifact it concerns and keep the original claim traceable.

Separate access, copying, public release and authenticity. A model card, API wrapper, app prompt, training implementation and checkpoint each answer different questions.

## Pull requests

1. Pin repositories by commit. For file listings include the host, revision, path, size and available digests. Explain what changed and date the review in UTC.
2. Update the relevant report, the English summary and any affected Chinese summary. Keep corrections visible in the change history.
3. Run `python3 -m unittest discover -s tests`. When revising a Hub record, also run `python3 tools/recheck.py --headers` and report any upstream availability problem.

Keep submissions to public evidence and material you can share. Exclude credentials, private data, restricted source dumps, model binaries and unverified executables. Do not run code from a reported artifact. For an active Google security issue use [Google Bug Hunters](https://bughunters.google.com/) instead of a public issue.

# Contributing evidence

Use the [public evidence form](https://github.com/caseclose/OpenGemini/issues/new?template=evidence.yml) for a documented finding. For an error, rights concern or privacy issue, see [Corrections and removal](TAKEDOWN.md). For a vulnerability, see [Security](SECURITY.md).

**Issues, branches and draft pull requests are public.** Do not submit suspected internal source code, raw system prompts, training data, credentials, personal information, model files or untrusted executables. Omit screenshots, mirrors, retrieval instructions and identifiers that could lead to restricted material. Do not download or run a suspected leak to substantiate a claim.

## Two checks before publication

1. **Evidence.** Give the model, date in UTC, exact claim and the strongest alternative explanation. Distinguish access, copying, public release and authenticity. Attribute media reports and trace repeated stories to their original source.
2. **Permission.** Explain why the source may be cited and why any included material may be shared. Summarize in your own words. A working URL, an uploader's license label or proof of authenticity alone cannot establish redistribution rights.

## Evidence labels

- **Confirmed** means a primary disclosure directly supports the specific statement.
- **Observed** means a reproducible measurement at a named revision. State the byte range, tool and whether a digest came from the host.
- **Unverified** means provenance or corroboration is missing. Existing discussions of rumors explain evidence gaps. Hold new unsupported claims for further verification.
- **Disputed** means concrete counterevidence exists. Describe the observation and its limits. Avoid attributing intent to an uploader.

## Hourly updates

The scheduled task may publish verified official disclosures, attributed reporting from reliable sources, clearly authorized releases and original analyses of shareable evidence. It may update the English and Chinese summaries, reports and inventory.

Suspected leaks, unclear rights, sensitive details and removal requests require human review. Keep them out of Git, public discussions, attachments and logs. The task may send the maintainer only a private, sanitized summary of what needs a decision. Publish a summary only after explicit review and both checks above. Keep removed links out of later updates.

## Pull requests

- Write in English by default. Update affected reports and both summaries. For an authorized release, cite its revision and upstream terms.
- Run `python3 -m unittest discover -s tests`. For inventory changes, check public manifests with `python3 tools/recheck.py`. The optional `--headers` flag is limited to two previously reviewed revisions. Skip it if new rights concerns arise and flag the review privately.
- Report test limitations. Open a public pull request only when the entire diff and its history are safe to share.

# Keeping this site up to date

Work and commit on `dev`. The owner publishes from `master`, where everything is public, including working notes. Keep secrets and customer data out of the repo.

When creating, updating or reviewing pages in this repo, use the agents from `~/Code/agent-team`. Follow the role guide in `~/Code/agent-team/README.md` and delegate only to the specialists the task needs. Give each specialist a clear scope and specify which files they may edit.

## 1. Index

Keep the published list in [index.html](index.html) in sync in the same commit. Add new entries first with the next id number (`n18`, `n19` and so on), remove retired entries, and preserve existing entry ids. The numbers are not shown on the page. Update the entry date for content changes and the footer date whenever the index changes. Check affected links.

## 2. Drafts and notes

Check sources during drafting. When substantial page changes need content review, share a draft before polishing the layout.

Keep only the notes a page needs, named after the page and kept beside it. Use `.plan.md` for open work, `.decisions.md` for lasting choices and reasons, and `.factcheck.md` for verification. Keep superseded decisions marked for history and working notes off reader-facing pages.

For pages with multiple sections or tables, define each section's job and scope. Within that scope, make categories mutually exclusive and collectively exhaustive (MECE): give each fact one authoritative home, use cross-references for related views, and label exclusions or unknowns instead of duplicating facts or implying unsupported coverage.

## 3. Evidence

- Verify factual claims against primary sources and record the date and verdict in the fact check. Cut unsupported claims or label them `[unverified]` or `[inference]`. Record gaps in testing.
- Write `[inference]` as interpretation by AI, not stated in a source. Never write it as the owner's or a person's own view: no "my", "our" or "mine" (not "my judgement", "my estimate", "our reading", "these definitions are mine"). Use "interpretation by AI" or "AI estimate" in sentences, headings and generated text on every page, and in the fact check. A tag that already says it, such as the `inference` tag on a page, needs no such wording after it.
- Tags (`inference`, `unverified`, `preview`) stand alone in the text: do not add "Interpretation by AI:" or any repeat of the tag's meaning after them. Each page that uses tags ends with a "Tags on this page" key under the Made with AI note. The key lists only the tags that page uses, with one sentence each: `inference` is interpretation by AI that is not stated in a source, `unverified` is not confirmed in a quoted source, and `preview` is a feature in preview. Add or remove a key row in the same edit that adds or removes the last use of a tag.
- Put the exact quote and a link to its passage beside each sourced diagram claim. Reserve diagram text without evidence for requirements and labels.
- Run the page's quote and label checks when evidence or wording changes. Recheck sources and update the fact check before moving the page's "Current as of" date.

## 4. Public links and saved settings

Preserve public URLs, link anchors, and saved settings. Use page-specific keys for new browser storage. If asked to rename a public file, check incoming links and move its notes with it.

Make every section linkable. Each `<section>` and each `<article>` that holds a heading has a stable `id` on it or on its heading, and every `<h2>` and `<h3>` has an `id` and is a link to it (`a.sec-link`), so a reader can copy the address of that part. This includes headings built by script. A heading that already links to another page is exempt. Never change an existing id. New ids come from the heading text. On tabbed pages a section id must not equal a tab id, and a link to a section in a hidden tab must open that tab first. Run `python3 -I scripts/section_anchors.py` after adding sections. Builders run it on their output.

## 5. Style and checks

- Text uses the full width of its column, the same as figures and tables. Do not set `max-width` or `text-wrap: balance` on paragraphs, list items, table cells or captions. Headings are exempt.
- Keep static flow and architecture figures in plain text ASCII files beside the page. Give each figure a text description of the flow.
- Run `python3 -I scripts/section_anchors.py --check` before finishing. It fails if a section has no id or link.
- Write only sentences the reader would miss if you deleted them; never restate a heading or label, say where something is on the page, or state the obvious.
- Do not explain how a control works when its look and label already say it: no "Select a row for the detail", "Each chip is one threat", "Sort with the column buttons", "The diagram scrolls sideways". Do not repeat a definition, caveat or legend entry that another part of the page already gives, and do not add "not tested" disclaimers that restate what the page already says. This covers script-built text, screen-reader-only text and generated diagram subtitles.
- Check layout changes on desktop and a narrow viewport for sideways page scroll and console errors. Test affected controls and shared links when behavior changes. Keep detailed diagram checks with the relevant page.

## 6. Recommendations

Prefer the simplest option with the least upkeep and explain any added complexity. Recommendations must work without preview features. Label preview features when mentioned.

Do not tag recommendations. Word them as advice, as an instruction ("Have a person approve the merge") or with "should", so they cannot be read as documented behaviour.

## 7. Git workflow

- Make and commit changes on `dev`.
- After verification, publish `dev` directly to `master` with `git push origin dev:master`. Do not create or merge pull requests.
- Keep the update fast-forward only. Never force-push. If `master` has commits that `dev` does not, fetch and merge `origin/master` into `dev`, resolve conflicts and verify before retrying.
- Confirm that GitHub `master` points to the intended commit after pushing.

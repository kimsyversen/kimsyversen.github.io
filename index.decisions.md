Belongs to [index.html](index.html).

# Decisions: site index (index.html)


5 Nov 2026

- (Superseded.) **Old front page moved to `Kstech.html`, content unchanged.** The name matches the page's own title. `git mv` keeps its history. The site root URL now shows the index, and no page in the repo linked to the old address by name.
- (Superseded.) **A contents page, not a card grid.** One numbered row per page, newest first, set out like the contents of a printed report. Cards with coloured tops would look like a template, which is what this site avoids.
- **Numbers are permanent.** A page keeps its number for good and a new page takes the next one, so a number can be used to refer to a page. (Exception: number 13 was used twice on 15 Nov 2026. See the 8 Dec 2026 notes.)
- **Small line drawings instead of screenshots.** Screenshots go stale whenever a page changes. A drawing shows the idea of the page and stays true. Red marks the risk, the same meaning as the accent elsewhere.
- (Superseded.) **Same printed look as `threatmodelling.html`.** Same fonts and colour tokens, so the index reads as part of the site.
- **Plain HTML and CSS, no script.** There is nothing to filter on six rows, and without a script there is nothing to break.
- **Each row says how the page was checked.** That is the most useful thing to know before trusting a page.
- (Superseded.) **Note links go to GitHub, not to relative paths.** Pages serves `.md` files as raw text, and GitHub shows them properly. These links only work once the notes are on `master`.
- (Superseded.) **The Work log is written by hand from the notes and git history.** 12 entries, one per real change. Each date was checked against the notes and `git log`.
- **"Updated" in a row is the last content change. "Current as of" on a page is the last fact check.** The two can differ: the AKS page was translated on 3 Nov, while its facts were last checked on 1 Nov.
- **`AGENTS.md` is uppercase.** That is the file name agent tools look for.
- (Superseded.) **Title sized to fit the column.** The first version ran into the text beside it at 1280px. The first column now takes the width of the word, and the font size is capped so the text beside it keeps room.
- **Made with AI note added to the GitHub page.** It was the only page without one.
- **Two older AKS notes got a "Belongs to" line.** `AGENTS.md` asks for one on every note, and those two were the only ones without it.
- **No links back to the index from other pages.** Not asked for, and it would touch every page.

5 Nov 2026, later the same day, at the owner's request

- **`Kstech.html` removed.** The owner no longer needs it. It stays in git history. The drawing and row went with it.
- **Numbers moved down by one, once.** The index had not gone live, so nobody relied on a number, and a list ending at 2 would look like a mistake. From now on numbers stay put, as `AGENTS.md` says.
- **The index shows pages only.** Plans, decisions and fact checks are working notes, not for readers. Their links and the legend that explained them are gone, and so is the Design notes link. The draw.io links stay because a reader can use those files.
- **`AGENTS.md` link removed from the footer.** It is for whoever works on the site, the same as the notes.
- **Work log removed.** The owner does not want it on the page. Git history keeps the record.
- **The one-line check note stays on each row.** It links to nothing, and it is where a reader sees limits such as "Nothing tested on a real system". The workstation line no longer says "ledger", which readers would not know.
- **`MCP-Risk-Map.html` no longer names its fact check file.** Its date is unchanged, since this is not a content change.
- **The GitHub page keeps its link to `design-notes.md`.** That is where the page lists its sources, so cutting the link would hide them.
- **`github/` committed at the owner's request.** It was held back because promoting publishes it and it discusses classified work. All names in it are illustrative, a scan found no tokens or email addresses, and row 5 and its draw.io links need these files to work.
- **"Source on GitHub" removed from the footer.** The owner does not want it on the page.
- **Name removed and Last updated moved to the footer.** The owner asked for both. The line at the top held only those two things, so it went too, and `AGENTS.md` now says the date is at the bottom. The name stays in the browser tab title, which is not on the page.

5 Nov 2026, redesign at the owner's request

- **The index has its own look.** The owner said it looked the same as the threat modeling page. `AGENTS.md` now says content pages copy that look and the index does not. The bans on template looks still apply to every page.
- (Superseded.) **One sentence with footnotes.** The list of pages is the headline, so the design comes from the content and not from decoration. The details sit in footnotes, under the numbers the pages already had.
- **A technical drawing sheet was considered and not built.** Its frame and ruled grid sit close to the grid look this site avoids.
- (Superseded.) **Titles appear twice, in the sentence and the footnote.** That is the cost of this design: a new page needs two edits. `AGENTS.md` says so.
- (Superseded.) **One blue ink on warm paper, set only in EB Garamond.** No other page uses these. Dark mode swaps ink and paper. Red still marks risk in the drawings and nothing else.
- (Superseded.) **File names no longer show.** Readers do not need them, since the links go there. "Newest first" moved into the sentence. The "Pages" heading stays for screen readers but is hidden.
- (Superseded.) **Footnote marks jump at once.** With smooth scrolling on, a link to `#n3` stayed near the top in the preview pane. Without it, the jump landed correctly. The target footnote's title is filled so a reader sees where they landed.
- (Superseded.) **Hover on the big links thickens the underline.** The filled block used elsewhere cut into the line above at this type size.


5 Nov 2026, second redesign at the owner's request

- **An editorial index with one row per page.** The oversized opening sentence and two-column footnotes made the collection difficult to scan. A separate title, short introduction and continuous ruled list give each page a clear place.
- **Warm ivory and charcoal, with blue for navigation.** The earlier all-blue page competed with its links. Dark mode uses charcoal paper and pale blue links. Red retains its existing meaning in the drawings: risk.
- **Serif titles and sans-serif details.** EB Garamond keeps the index distinct from the content pages. Public Sans makes descriptions, check notes and dates easier to read at smaller sizes. Both have system fallbacks.
- **The sentence and permanent numbers remain.** Shorter topic links lead directly to the same pages. Their superscript numbers still jump to `n5` through `n1`. Each topic and number wraps as one unit. Explicit list values keep the semantic order consistent with the numbers.
- **A visible Pages heading and aligned metadata.** Readers can scan titles, types and update dates. The count and newest-first label explain the order without requiring readers to parse the introduction. Mobile moves metadata above each title and retains the drawings.
- **Whole-row links with separate download links.** A title's link covers its row, with an arrow showing the action. The two draw.io links stay above that hit area. Hover underlines the title; keyboard focus outlines the row. A footnote target gets a quiet background and underlined title.
- **Native navigation, no script.** Browse pages, Skip to pages and Back to top use normal anchors. There is no search or filtering for a collection of five pages. No animation, state storage or new dependency is needed.
- **The earlier content stays.** Page summaries, check notes, destinations, stable IDs and individual update dates are unchanged. The shared AI disclosure remains verbatim. The owner's name, source link, working notes and work log stay off the page.
- **Verification.** Light and dark palettes were inspected at desktop and 375px widths. The dark check used an untracked temporary copy activating the production dark CSS, then removed it. Intermediate and smaller widths, keyboard focus, footnote navigation, local links, text contrast and paragraph lengths were also checked. See `index.factcheck.md` for scope and limits.


5 Nov 2026, entry 06

- Add "Enterprise AI agent security" as entry 06, category Recommendation, updated 5 Nov 2026. The count reads 06 pages. Existing entries keep their numbers and ids.
- The drawing shows five stacked layers with a red dashed line down the side for the feedback and kill path.


6 Nov 2026, entry 08

- Add "Intune and MCP" as entry 08, category Design, updated 6 Nov 2026. The count reads 08 pages. Existing entries keep their numbers and ids. (Corrected 8 Dec 2026: entry 08 never reached a committed `index.html`, and the committed count before `1ffd16d` was 07.)
- The drawing shows three stepped boxes (deliver, enforce, detect) with a red dashed line along the bottom for the re-apply loop.

## 8 Nov 2026, work in progress pages moved to wip/
- Moved `enterprise-ai-agent-governance-summary`, `enterprise-ai-agent-security-recommendation` and `Developer-WS2`, with all their notes, into `wip/`. Removed their three cards from the index. (Corrected 8 Dec 2026: committed history shows two, `n6` and `n7`. Entry 08 never reached a committed `index.html`. `Developer-WS2` was committed straight to `wip/` (`d2f6d46`) and was never committed or published at the site root.) The index went from 07 to 06 pages, because entry 09 was added in the same commit (`1ffd16d`). The other pages keep their numbers 1 to 5.
- Reason: the user asked to move them to the work-in-progress folder and hide them from the index.
- Old URLs at the site root no longer work for the two enterprise pages. All three pages open at `wip/<name>.html`, and `wip/` is on `master`, so they are public there.
- Scripts under `scripts/` now read these pages from `wip/`. `Developer-WS2` links to `../Developer-WS.html`.

8 Nov 2026, entry 09

- Add "MCP governance in a Microsoft ecosystem" as entry 09, category Reference design, updated 8 Nov 2026. The count reads 06 pages. Entry numbers 6 to 8 belonged to pages moved to `wip/`, so they are not reused: old `#n6` to `#n8` anchors stay unused. (Corrected 8 Dec 2026: only `#n6` and `#n7` were ever published. `n8` never reached a committed `index.html`.) Existing entries keep their numbers.
- The drawing shows client, gateway and backend boxes with a red dashed line for the bypass route the design blocks.

9 Nov 2026, at the owner's request

- **Every section is linkable.** Each section and each h2 and h3 has an id, and each h2 and h3 is a link to it. The link sits around the heading text, so the heading's text does not change and the checks that read it still pass. The `#` shows on hover or focus, and always faintly on touch screens.
- **One script adds the ids and links, `scripts/section_anchors.py`.** It never changes an id that exists, because old ids are public anchors. The three builders call it, so a rebuild keeps the links. `--check` fails if a section is missing one.
- **Tab ids are reserved.** On the three tabbed pages the address `#basics` means a tab. A section id equal to a tab id would switch tabs instead of scrolling, so new ids skip those names.
- **A link to a section inside a hidden tab opens that tab first.** The tab script on AKS, Developer-WS and MCP-Risk-Map now does this, at load and on address change.
- **Headings that are links to another page are left alone.** The index entries already have ids on their rows (n1 to n9). (Corrected 8 Dec 2026: the rows then were `n1` to `n5` and `n9`.)
- **Index dates not moved.** Ids and links add no content, so no entry date or footer date changed.

28 Nov 2026, entry 17

- Add "Security Architecture Methodology" as entry 17, category Method, updated 28 Nov 2026. The count reads 11 pages. (Corrected 8 Dec 2026: the page and entry were committed on 29 Nov 2026 (`febf39e`). The index kept the 28 Nov draft date, also used in this section's heading, until `89a447b` changed it to 29 Nov on 3 Dec.)
- The drawing shows five phase boxes, the third in red, with a return line to the first.

8 Dec 2026, entry numbers checked against git history

- **Number 13 was used twice, and that stays.** Agentic DevSecOps took `n13` on 15 Nov 2026 (`a197de1`), and the merge into DevSecOps removed it 32 minutes later (`363d15d`). VS Code agent guardrails took `n13` the same day (`a77c43c`). Both commits are in `master`'s history, but no pushed `master` ever had the Agentic `n13` in `index.html`: the first push that day (`849261f`) already lacked it, and GitHub's push log for `master` agrees. `#n13` has pointed to VS Code agent guardrails on `master` since 15 Nov (`da7f047`), so moving it would break a public anchor.
- **Entry 9 left the index on 12 Nov 2026 (`cc21946`)**, 39 minutes after the interactive version took entry 11 (`27e6011`). No note records why. The page is still published at its address. The only page that links to it is `wip/mcp-intake.html`. Since that page moved to `wip/` on 27 Nov 2026 (`dac8e56`), its relative link points to `wip/mcp-governance-microsoft.html`, which does not exist.
- **Numbers in use or retired, from git history and these notes:** 1 AKS, 2 Developer-WS, 3 MCP-Risk-Map, 4 threatmodelling, 5 github-two-enterprise, 6 and 7 moved to `wip/` (`n6` enterprise-ai-agent-security-recommendation, `n7` enterprise-ai-agent-governance-summary, removed in `1ffd16d`), 8 assigned to Intune and MCP (Developer-WS2) in the 6 Nov notes but never committed to `index.html`, page committed straight to `wip/` (`d2f6d46`), 9 mcp-governance-microsoft (retired 12 Nov 2026, `cc21946`), 10 devsecops, 11 mcp-governance-microsoft-interactive, 12 mcp-governance-stride, 13 vscode-guardrails (moved to `wip/` on 11 Dec 2026, `88d958f`), 14 mcp-security (retired), 15 mcp-intake (retired), 16 mcp-governance-and-assessment-process (renamed from mcp-intake-process-v3), 17 security-architecture-methodology, 18 software-dependency-security.md (retired), 19 dependency-management-process. The next new entry takes `n20`.

17 Dec 2026, section count and newest-first order in AI agents & MCP

- Updated the `AI agents & MCP` count from 6 to 5 to match the removal of `n13` (`88d958f`), and ordered its entries newest-id-first (`n16`, `n12`, `n11`, `n3`, `n2`) so all three sections follow page addition order.

## Historical plans and review results

### Plan: site index (index.html), 5 Nov 2026


Goal: move the old Kstech landing page off `index.html`, give the site root a good-looking index of every page and the work done in this repo, and add an AGENTS.md with the five most useful upkeep rules.

#### Steps
1. Read every page and its notes. Check how GitHub Pages serves this repo. Done.
2. `git mv index.html Kstech.html`. No content change. Done.
3. Build the new `index.html`: plain HTML and CSS, no script, same fonts and paper look as threatmodelling.html. Done.
4. Page outline: masthead, contents list (one numbered row per page, newest first, with what it is, how it was checked, links to notes and a small drawing), work log, footer with the Made with AI note. Done.
5. Write AGENTS.md from what the notes and pages already show. Done.
6. Render check: light, dark, 375px wide, no console errors, no em or en dashes, every link resolves. Done 5 Nov.

#### Changes later the same day
7. Remove the work log. Done.
8. Remove `Kstech.html` and its row, and move the numbers down by one. Done.
9. Stop showing plans, decisions and fact checks to readers: links, legend, footer link and the MCP page's mention. Done.
10. Remove "Source on GitHub" and the name, and move Last updated to the footer. Done.

#### Redesign, 5 Nov 2026
Goal: give the index a look of its own, since it matched `threatmodelling.html`.

11. Concept: a page from a book, printed in one ink. One large sentence names every page, each with a footnote number. The footnotes carry the details. A colophon at the end holds the date and the Made with AI note. Done.
12. Replace the fonts and colours. Keep the five small drawings. Done.
13. Update `AGENTS.md`, since it says to copy the look of `threatmodelling.html` and speaks of rows. Done.
14. Render check: light, dark, 375px wide, no console errors, no em or en dashes, every link resolves. Done.


#### Second redesign, 5 Nov 2026
Goal: make the design beautiful and functional while keeping existing URLs and the site's upkeep rules.

15. Replace the oversized sentence and footnote grid with a distinct editorial introduction and one continuous numbered list. Done.
16. Retain every page, permanent number, illustration, summary, check note and download. Keep the shared AI disclosure verbatim. Done.
17. Add native browse, skip and return anchors, visible row focus, semantic dates and responsive metadata. Done.
18. Inspect desktop and mobile layouts in light and dark palettes, verify links and keyboard navigation, and check text contrast and paragraph length. Done. The dark palette was activated in a temporary preview copy without changing system settings.
19. Record the design decisions and index-specific fact check. Done. This is a static page with no build step and no added JavaScript.

#### Entry 08, 6 Nov 2026

20. Add `Developer-WS2.html` as entry 08 with description, drawing, category and updated date. Update the page count. Done.
21. Run the missing-page and broken-link checks from `AGENTS.md`. Done, both print nothing.

#### Entry 09, 8 Nov 2026

22. Add `mcp-governance-microsoft.html` as entry 09 with description, drawing, category and updated date. Update the page count to 06. Done.
23. Check the new link and the index layout on desktop and a narrow viewport. See below.

#### Redesign proposal, 14 Nov 2026

Status: proposed, not implemented. Scope: presentation and index summaries only.

##### Direction: Security engineering

Keep the editorial character, but make the collection itself the focus. Use a compact introduction and a continuous list with stronger title hierarchy. Avoid a dashboard, card grid, featured-content duplication or new filtering controls for the current eight entries.

Proposed opening copy:

> Security engineering
>
> Guides, risk maps and reference designs for AI, development and cloud security.

This is proposed editorial copy, not a new claim about the underlying guidance being validated.

##### Findings from the current source

Inspected `index.html`, `index.decisions.md` and `index.factcheck.md` on 14 Nov 2026.

- Eight entries are present, numbered 12, 11, 10, 05, 04, 03, 02 and 01. Permanent numbers are not the page count.
- The desktop heading reaches 160px. The list assigns separate columns to number, drawing, copy, metadata and arrow.
- Several descriptions include interaction instructions. The MCP Risk Map description also enumerates control options and risk counts.
- The collection is in descending entry-number order, not update-date order. “Newest first” can be misread as most recently updated.
- The existing decision record excludes the owner's name, source link, work log and working-note links from the visible page. Keep those exclusions.

Design judgment: reducing introductory height and auxiliary columns should give titles more space and bring more entries into view. Confirm this in a rendered prototype; it has not been measured.

##### Page structure and visual specification

| Area | Job and proposed treatment |
| --- | --- |
| Introduction | Name the subject. Left-aligned heading, 56–72px desktop and 36–44px mobile, with one sentence below. Remove the extra eyebrow and visible Browse pages link; retain the keyboard skip link. |
| Pages | The sole catalogue, with every entry appearing once. Retain the Pages heading and show “8 pages”; omit the order caption. Preserve descending permanent-number order. |
| Entry | Small permanent number; prominent linked title; one sentence describing its scope; a quiet line containing the existing type and explicit Updated date. Use thin separators and about 24px vertical padding. |
| Footer | Last updated date, Back to top and the existing Made with AI disclosure verbatim. |

Retain warm ivory, charcoal and blue links. Keep serif titles with sans-serif descriptions, using the existing fonts and fallbacks. Limit the content width to approximately 1040px. Use a 32px number column and a flexible text column; place metadata below the description instead of in a dedicated right column. Remove decorative drawings and row arrows from the index so long titles have room. Do not change diagrams on destination pages.

On mobile, keep numbers beside titles and let descriptions and metadata wrap beneath the title. Use 20px side gutters and no fixed-height rows or truncated text. Retain automatic dark mode, visible keyboard focus and a distinct target state for linked entries.

##### Proposed copy examples

These are draft reductions of existing index descriptions; verify against each destination before implementation.

| Entry | Proposed title | Proposed description |
| --- | --- | --- |
| 12 | MCP governance threat model | STRIDE scenarios, attack preconditions, public evidence and model limits for the MCP governance design. |
| 11 | MCP governance in Microsoft | A proposed governance design covering identity boundaries, policy enforcement and preview limits. |
| 03 | MCP Risk Map | Risks and checks for connecting AI agents to MCP servers, with general and Microsoft ecosystem views. |

Preserve meaningful qualifications such as “proposed” and “model limits”. Do not add “verified”, “production-ready”, confidence scores or review badges. Preserve other titles unless shortening them materially improves clarity.

##### Implementation and acceptance

1. Build the proposed layout on `dev`, preserving all eight destination URLs, list values and existing anchors, including `#top`, `#pages` and `#n12` through the currently present entry IDs. Do not reuse retired numbers.
2. Keep plain HTML and CSS with no framework, JavaScript, new storage or dependencies. Retain semantic headings and full-row link focus behavior.
3. Review all summary edits against their destination pages, then record verdicts in `index.factcheck.md`. Record accepted design decisions in `index.decisions.md`, marking conflicting older decisions superseded.
4. Preserve destination content dates for a presentation-only redesign. Advance an entry date only if its actual content changes; update the index footer for the redesign.
5. Check links and fragments, keyboard navigation and full-row click targets. Run `python3 -I scripts/section_anchors.py --check`.
6. Inspect desktop and 375px mobile layouts in light and dark modes, including the longest title. Check horizontal overflow, console errors, readable contrast and wrapping. Test 200% zoom. Record any untested cases.

No layout has been implemented or browser-tested for this proposal. The existing uncommitted index date changes and MCP Risk Map work are outside this proposal and remain untouched.

##### Reviewable HTML, 14 Nov 2026

Created `index-redesign.html` beside the current index as a separate design proposal. It retains all eight entry destinations, numbers and anchors, the original update dates and AI disclosure. The original `index.html` was not changed by this preview work. The proposal is deliberately absent from the published catalogue and carries `noindex` metadata.

The preview implements the compact heading, two-column numbered rows, inline metadata, shorter summaries and removal of decorative drawings. Summary changes reduce existing index copy without adding technical claims; the Microsoft proposal retains explicit manual policy steps and preview limits. Source checks included the destination's scope and preview controls.

Validation: local destination links, fragment targets, permanent numbers and the repository section-anchor check passed. Browser inspection was blocked because the browser security policy disallows local file URLs. Desktop/mobile rendering, dark mode, console output, keyboard interaction and 200% zoom therefore remain untested for this proposal.

##### Creative revision, 14 Nov 2026

At the owner's request for a more creative direction, `index-redesign.html` now uses a split editorial composition: a sticky forest-black masthead, acid-lime italic “mapped.” lettering, abstract orbital decoration, and a two-column catalogue with oversized permanent numbers. Hover and fragment targets highlight the complete entry in lime. At intermediate widths the catalogue becomes a numbered list; on mobile the masthead returns to normal document flow above it. This supersedes the preview's earlier compact ivory-list treatment, not the published index decisions.

All eight entries still appear once and their destinations, numbers and dates remain unchanged. No new technical claims, scripts, storage or dependencies were added. Anchor, local link and whitespace checks passed again. The previously recorded browser restriction remains; responsive rendering, dark mode and interactions have not been visually verified.

##### Illustrated catalogue revision, 14 Nov 2026

The owner rejected the dark split-layout proposal. Replaced that preview with a light architectural catalogue: compact header, cool neutral background, blue navigation, and two columns of illustrated page cards. Each card reuses its page's existing decorative SVG from the current index, set against a subtle dot field, with the permanent number, title, summary, type and date. On narrow screens cards stack into one column. The full-height sidebar, lime palette, oversized numbers and orbital artwork are removed. This replaces the rejected proposal only; `index.html` remains untouched.

Local links, fragments, permanent numbers, eight retained SVGs, section anchors and whitespace checks passed. Browser visual checks remain unperformed under the previously recorded local-file restriction. This is a review draft, not an accepted replacement for the published index.

##### Expandable list revision, 14 Nov 2026

The owner approved the colours and requested an innovative list instead of tiles. The preview now presents eight continuous numbered rows with type, linked title, date and a plus/minus disclosure control. Native `details` elements reveal each existing illustration and summary beneath its row; the first is initially open to demonstrate the treatment. Multiple rows can remain open. Titles navigate directly to the original pages. The accepted palette, header, content dates and footer remain unchanged; no scripts or saved settings were introduced.

Static checks passed for all eight disclosure structures, page destinations, permanent numbers, fragments and section anchors. The browser restriction still prevents rendered desktop/mobile and keyboard interaction checks; those remain outstanding. The published index is unchanged.

## 18 Dec 2026, public evidence and historical links

Keep the unlisted Microsoft design reachable. Its anchors and quote numbers
are specific to that version. Link to the interactive design from its header.
The two designs and STRIDE link to generated quote tables so readers can
check a passage without navigating review logs. Run
`python3 -I scripts/public_sources.py` to refresh both tables from the ledgers.

The assessment process Markdown is a test input. The GitHub drawings refer
to their design notes. Keep both. The intake scripts support files under
`wip/`, outside the published page checks.

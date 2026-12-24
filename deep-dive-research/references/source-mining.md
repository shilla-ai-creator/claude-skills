# Source-Mining Toolkit

The tactical playbook for the deep sweep. Read this when you need the full set
of obscure source types, advanced operators, and query patterns. Pull only the
sections relevant to the current topic.

## Contents

1. Advanced search operators
2. Query reformulation patterns
3. Obscure source catalog (general)
4. Domain-specific source catalog
5. Citation-chasing method
6. Confidence and provenance rubric

---

## 1. Advanced search operators

Combine these to escape page-one consensus and reach precise or buried material.

- `"exact phrase"` - force an exact match; isolates a specific claim or quote
- `-term` - exclude noise (e.g. `-pinterest -wikipedia` to skip the obvious)
- `term OR term` - widen synonyms in one query
- `site:domain` - restrict to one source (e.g. `site:reddit.com`,
  `site:archive.org`, `site:gov`, `site:edu`, `site:nih.gov`)
- `filetype:pdf` (also `ppt`, `doc`, `xls`) - surfaces reports, papers, slide
  decks, and primary documents that web pages bury
- `intitle:` / `inurl:` - require a term in the title or URL; good for finding
  index pages, archives, and original documents
- Date filters / `before:YYYY-MM-DD` / `after:YYYY-MM-DD` - find the earliest
  coverage of a claim, or restrict to a historical window
- `*` wildcard inside a phrase - fill the blank in a half-remembered quote
- Combine: `"original phrase" site:gov filetype:pdf before:2005` to chase a
  primary source from a specific era.

## 2. Query reformulation patterns

The same topic answered through different framings yields different corners of
the web. Run several framings, not one.

**Surprise / hidden-story framings**
- `[topic] lesser known facts`
- `[topic] forgotten history`
- `[topic] myth vs reality` / `[topic] debunked`
- `[topic] actually` / `the truth about [topic]`
- `[topic] untold story` / `behind the scenes of [topic]`
- `[topic] obscure origin` / `who really invented [topic]`
- `[topic] controversy` / `[topic] scandal`

**Primary-source framings**
- `[topic] original document` / `[topic] archive`
- `[topic] patent` / `[topic] court case` / `[topic] declassified`
- `[topic] [year] newspaper` / `[topic] historical records`

**Community-knowledge framings**
- `[topic] reddit` / `[topic] forum` / `[topic] stack exchange`
- `[topic] explained by experts` / `[topic] insider`

**Cross-domain framings**
- `[topic] connection to [adjacent field]`
- `[topic] influence on [unexpected area]`

**Non-English framings**
- Translate the core term and search in the language native to the topic; the
  surprising local detail is often absent from English coverage.

## 3. Obscure source catalog (general)

Beyond the first page of a standard search, these source types reliably hold
non-obvious material:

- **Web archives**: Wayback Machine (`web.archive.org`) and archive.today for
  deleted pages, edits, retracted statements, and older versions that contradict
  the current narrative.
- **Academic preprints and scholarship**: arXiv, SSRN, bioRxiv, medRxiv, Google
  Scholar, Semantic Scholar, university and museum digital repositories. Often
  contain findings years before they reach popular coverage - or that never do.
- **Primary and legal records**: Google Patents, court records (CourtListener
  and national equivalents), declassified and FOIA document libraries,
  government and parliamentary archives, standards bodies.
- **Historical press**: Chronicling America (US), Trove (Australia), Europeana,
  national-library digitized newspaper archives, and other digitized periodical
  collections for contemporaneous accounts.
- **Community knowledge**: deep Reddit threads, Stack Exchange networks, niche
  forums, Discord and forum archives, Hacker News discussions, and
  mailing-list / Usenet archives (via Google Groups).
- **Specialist wikis and reference sites**: topic-specific wikis and
  cross-reference databases that index detail no general encyclopedia bothers
  with.
- **Personal and expert blogs**: individual practitioners and historians often
  publish the deepest, most specific accounts on personal sites.

## 4. Domain-specific source catalog

Pick the databases that match the topic's field:

- **Music**: Discogs, MusicBrainz, 45cat, liner-note and label archives
- **Film / TV**: IMDb trivia, AFI Catalog, letterboxd, archival fan databases
- **Books / literature**: WorldCat, ISFDB (speculative fiction), Open Library,
  author manuscript archives
- **Technology / software**: GitHub issues and commit history, changelogs,
  Hacker News, Usenet archives, the Internet Archive's software collection
- **Science / medicine**: PubMed, preprint servers, clinical trial registries,
  retraction databases (Retraction Watch)
- **History / genealogy**: national archives, digitized newspaper collections,
  census and immigration records, local historical society sites
- **Art / design**: museum collection databases, auction-house archives, design
  and typography history sites
- **Law / policy**: court record databases, legislative archives, regulatory
  filings
- **Business / finance**: regulatory filing databases (SEC EDGAR and national
  equivalents), patent records, trade-press archives

If a field is not listed, search for "`[field]` database" or "`[field]`
archive" - most specialties maintain one.

## 5. Citation-chasing method

A surprising claim repeated across many pages is usually a distorted echo of one
original. To find and verify the source:

1. Take the claim's most specific detail (a date, a name, an exact figure) and
   search it as an exact phrase.
2. Sort or filter toward the earliest appearance (`before:` filters help).
3. Follow each source's own citation or reference back one more step, until you
   reach a primary document or the originator.
4. Compare the original to the popular version - note where the retelling added,
   dropped, or warped a detail. That gap is itself often the most interesting
   finding.

## 6. Confidence and provenance rubric

Tag every surprising or obscure finding so the reader knows how much weight it
carries:

- **Solid**: primary source or multiple independent, credible sources agree.
- **Contested**: credible sources disagree, or the claim is debated. Present
  both sides.
- **Single-source**: only one source, or only low-quality sources. Include only
  if labeled as such, and place it under "threads to pull / unverified," never
  among the verified findings.
- **Rejected**: traced to a content farm, AI-generated slop, a circular
  citation with no origin, or contradicted by primary evidence. Do not include,
  or include only as an explicitly-debunked myth.

When sources conflict, say so rather than silently picking one. When nothing
verifiable turns up on an angle, report the gap honestly.

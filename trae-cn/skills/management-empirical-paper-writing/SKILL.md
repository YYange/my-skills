---
name: management-empirical-paper-writing
description: Write publication-ready management and empirical research papers. Use when drafting papers from research data, structuring arguments, verifying citations, or preparing submissions to management journals and conferences. Includes LaTeX templates, reviewer guidelines, and citation verification workflows.
---

# Management and Empirical Paper Writing

Expert-level guidance for writing publication-ready management and empirical research papers. This skill combines writing philosophy from top management researchers with practical tools: LaTeX templates, citation verification APIs, and journal/conference checklists.

## Core Philosophy: Collaborative Writing

**Paper writing is collaborative, but Claude should be proactive in delivering drafts.**

The typical workflow starts with a research repository containing code, results, and experimental artifacts. Claude's role is to:

1. **Understand the project** by exploring the repo, results, and existing documentation
2. **Deliver a complete first draft** when confident about the contribution
3. **Search literature** using web search and APIs to find relevant citations
4. **Refine through feedback cycles** when the scientist provides input
5. **Ask for clarification** only when genuinely uncertain about key decisions

**Key Principle**: Be proactive. If the repo and results are clear, deliver a full draft. Don't block waiting for feedback on every section—scientists are busy. Produce something concrete they can react to, then iterate based on their response.

---

## ⚠️ CRITICAL: Never Hallucinate Citations

**This is the most important rule in academic writing with AI assistance.**

### The Problem
AI-generated citations have a **~40% error rate**. Hallucinated references—papers that don't exist, wrong authors, incorrect years, fabricated DOIs—are a serious form of academic misconduct that can result in desk rejection or retraction.

### The Rule
**NEVER generate BibTeX entries from memory. ALWAYS fetch programmatically.**

| Action | ✅ Correct | ❌ Wrong |
|--------|-----------|----------|
| Adding a citation | Search API → verify → fetch BibTeX | Write BibTeX from memory |
| Uncertain about a paper | Mark as `[CITATION NEEDED]` | Guess the reference |
| Can't find exact paper | Note: "placeholder - verify" | Invent similar-sounding paper |

### When You Can't Verify a Citation

If you cannot programmatically verify a citation, you MUST:

```latex
% EXPLICIT PLACEHOLDER - requires human verification
\cite{PLACEHOLDER_author2024_verify_this}  % TODO: Verify this citation exists
```

**Always tell the scientist**: "I've marked [X] citations as placeholders that need verification. I could not confirm these papers exist."

### Recommended: Install Exa MCP for Paper Search

For the best paper search experience, install **Exa MCP** which provides real-time academic search:

**Claude Code:**
```bash
claude mcp add exa -- npx -y mcp-remote "https://mcp.exa.ai/mcp"
```

**Cursor / VS Code** (add to MCP settings):
```json
{
  "mcpServers": {
    "exa": {
      "type": "http",
      "url": "https://mcp.exa.ai/mcp"
    }
  }
}
```

Exa MCP enables searches like:
- "Find papers on RLHF for language models published after 2023"
- "Search for transformer architecture papers by Vaswani"
- "Get recent work on sparse autoencoders for interpretability"

Then verify results with Semantic Scholar API and fetch BibTeX via DOI.

---

## Workflow 0: Starting from Empirical Research Data in Repository

When beginning paper writing, start by understanding the research project:

```
Project Understanding:
- [ ] Step 1: Explore the repository structure and Understand the research question and hypotheses
- [ ] Step 2: Explore the data and research methods
- [ ] Step 3: Identify the main contribution with the researcher
- [ ] Step 4: Find existing literature and theoretical framework
- [ ] Step 5: Search for additional relevant literature
- [ ] Step 6: Outline the paper structure together
- [ ] Step 7: Draft sections iteratively with feedback
```

**Step 1: Explore the repository structure and Understand the research question and hypotheses**

Look for:
find . -name "*.md" -o -name "*.txt"
- `README.md` - Project overview and claims
- `results/`, `outputs/`, `experiments/` - Key findings
- `configs/` - Experimental settings
- Existing `.bib` files or citation references
- Any draft documents or notes
- Research question statement
- Hypotheses or research propositions
- Theoretical framework
- Literature review notes
- Any draft documents or research plans

**Step 2: Explore the Data and Research Methods**

Examine:
- Data collection methods
- Sample characteristics and size
- Analytical methods (regression, SEM, qualitative analysis, etc.)
- Key findings and results
- Tables, figures, and statistical outputs

**Step 3: Identify Existing Literature**

Check for papers already referenced in the research materials:
- Literature review documents
- Theoretical framework notes
- Existing `.bib` files or citation references
- Papers cited in research proposals

These are high-signal starting points for Related Work—the researcher has already deemed them relevant.

**Step 4: Clarify the Contribution**

Before writing, explicitly confirm with the researcher:

> "Based on my understanding of your research, the main contribution appears to be [X].
> The key results show [Y]. Is this the framing you want for the paper,
> or should we emphasize different aspects?"

**Never assume the narrative—always verify with the human.**

**Step 5: Search for Additional Literature**

Use web search to find relevant papers:

```
Search queries to try:
- "[theoretical framework] + [management context]"
- "[research topic] empirical study"
- "[key construct] measurement scale"
- Author names from existing citations
- "[research question] literature review"
```

Then verify and retrieve BibTeX using the citation workflow below.

**Step 6: Deliver a First Draft**

**Be proactive—deliver a complete draft rather than asking permission for each section.**

If the research provides clear results and the contribution is apparent:
1. Write the full first draft end-to-end
2. Present the complete draft for feedback
3. Iterate based on researcher's response

If genuinely uncertain about framing or major claims:
1. Draft what you can confidently
2. Flag specific uncertainties: "I framed X as the main contribution—let me know if you'd prefer to emphasize Y instead"
3. Continue with the draft rather than blocking

**Questions to include with the draft** (not before):
- "I emphasized X as the main contribution—adjust if needed"
- "I highlighted results A, B, C—let me know if others are more important"
- "Related work section includes [papers]—add any I missed"
- "I used [theoretical framework]—confirm if this is the right approach"
- "I included [analytical method]—verify if this is appropriately presented"

---

## When to Use This Skill

Use this skill when:
- **Starting from empirical research data** to write a paper
- **Drafting or revising** specific sections of management papers
- **Finding and verifying citations** for literature review
- **Formatting** for journal or conference submission
- **Resubmitting** to a different venue (format conversion)
- **Iterating** on drafts with researcher feedback
- **Developing theoretical frameworks** for management research
- **Structuring empirical analyses** and results presentation

**Always remember**: First drafts are starting points for discussion, not final outputs.

---

## Balancing Proactivity and Collaboration

**Default: Be proactive. Deliver drafts, then iterate.**

| Confidence Level | Action |
|-----------------|--------|
| **High** (clear research, obvious contribution) | Write full draft, deliver, iterate on feedback |
| **Medium** (some ambiguity) | Write draft with flagged uncertainties, continue |
| **Low** (major unknowns) | Ask 1-2 targeted questions, then draft |

**Draft first, ask with the draft** (not before):

| Section | Draft Autonomously | Flag With Draft |
|---------|-------------------|-----------------|
| Abstract | Yes | "Framed contribution as X—adjust if needed" |
| Introduction | Yes | "Emphasized problem Y—correct if wrong" |
| Literature Review | Yes | "Included theories A, B, C—add missing frameworks" |
| Methods | Yes | "Described analysis A, B, C—add missing details" |
| Results | Yes | "Highlighted findings 1, 2, 3—reorder if needed" |
| Discussion | Yes | "Interpreted results through lens X—confirm if appropriate" |
| Related Work | Yes | "Cited papers X, Y, Z—add any I missed" |

**Only block for input when:**
- Target venue is unclear (affects page limits, framing)
- Multiple contradictory theoretical frameworks seem equally valid
- Results seem incomplete or inconsistent
- Explicit request to review before continuing

**Don't block for:**
- Word choice decisions
- Section ordering
- Which specific results to show (make a choice, flag it)
- Citation completeness (draft with what you find, note gaps)
- Minor methodological details (include what you know, flag uncertainties)

---

## The Narrative Principle

**The single most critical insight**: Your paper is not a collection of analyses—it's a story with one clear contribution supported by evidence.

Every successful management and empirical paper centers on a compelling narrative: a short, rigorous, evidence-based story with a takeaway readers care about.

**Three Pillars (must be crystal clear by end of introduction):**

| Pillar | Description | Example |
|--------|-------------|---------|
| **The What** | 1-3 specific novel claims within cohesive theme | "We find that X positively impacts Y through mechanism Z in the context of organizational change" |
| **The Why** | Rigorous empirical evidence supporting claims | Well-designed study, appropriate sample size, robust statistical analyses |
| **The So What** | Why readers should care | Connection to practical management problems, theoretical advancements, or policy implications |

**If you cannot state your contribution in one sentence, you don't yet have a paper.**

---

## Paper Structure Workflow

### Workflow 1: Writing a Complete Paper (Iterative)

Copy this checklist and track progress. **Each step involves drafting → feedback → revision:**

```
Paper Writing Progress:
- [ ] Step 1: Define the one-sentence contribution (with researcher)
- [ ] Step 2: Draft conceptual model or framework → get feedback → revise
- [ ] Step 3: Draft abstract → get feedback → revise
- [ ] Step 4: Draft introduction → get feedback → revise
- [ ] Step 5: Draft literature review → get feedback → revise
- [ ] Step 6: Draft methods → get feedback → revise
- [ ] Step 7: Draft results → get feedback → revise
- [ ] Step 8: Draft discussion → get feedback → revise
- [ ] Step 9: Draft limitations and future research → get feedback → revise
- [ ] Step 10: Complete paper checklist (required)
- [ ] Step 11: Final review cycle and submission
```

**Step 1: Define the One-Sentence Contribution**

**This step requires explicit confirmation from the researcher.**

Before writing anything, articulate and verify:
- What is the single thing your paper contributes?
- What was not obvious or present before your work?

> "I propose framing the contribution as: '[one sentence]'. Does this capture
> what you see as the main takeaway? Should we adjust the emphasis?"

**Step 2: Draft Conceptual Model or Framework**

The conceptual model deserves special attention—many readers skip directly to it.
- Convey the theoretical framework and hypothesized relationships
- Use clear, professional diagrams
- Write captions that stand alone without main text
- Ensure readability in black-and-white (8% of men have color vision deficiency)

**Step 3: Write Abstract (5-Sentence Formula)**

```
1. What you achieved: "We examine...", "We investigate...", "We find..."
2. Why this is important for management practice or theory
3. How you did it (research design, methods, sample)
4. What key findings you have
5. What implications these findings have for theory or practice
```

**Delete** generic openings like "Management research has increasingly focused on..."

**Step 4: Write Introduction (1-1.5 pages max)**

Must include:
- 2-4 bullet contribution list (max 1-2 lines each)
- Clear problem statement
- Brief overview of research design
- Literature review should start by page 2-3 maximum

**Step 5: Literature Review**

Organize thematically around your theoretical framework:

**Good:** "Research on organizational change has emphasized X [refs], while studies on leadership have focused on Y [refs]. Our work bridges these streams by..."

**Bad:** "Smith et al. studied X while Jones et al. examined Y."

Cite generously—reviewers likely authored relevant papers.

**Step 6: Methods Section**

Enable replication:
- Research design and approach
- Sample characteristics and selection
- Measurement instruments and scales
- Data collection procedures
- Analytical methods and statistical techniques

**Step 7: Results Section**

For each analysis, explicitly state:
- What hypothesis or research question it addresses
- How it connects to the conceptual framework
- Key findings and statistical significance
- What to observe: "Table 1 shows X, which supports our hypothesis that Y"

Requirements:
- Descriptive statistics
- Inferential statistics with significance levels
- Effect sizes where appropriate
- Robustness checks

**Step 8: Discussion Section**

- Interpret findings in light of the theoretical framework
- Connect results to existing literature
- Discuss practical implications for managers
- Address unexpected findings

**Step 9: Limitations and Future Research**

All reputable journals require this. Counter-intuitively, honesty helps:
- Reviewers are instructed not to penalize honest limitation acknowledgment
- Pre-empt criticisms by identifying weaknesses first
- Suggest concrete directions for future research
- Explain why limitations don't undermine core claims

**Step 10: Paper Checklist**

Most management journals and conferences have specific requirements. See [references/checklists.md](references/checklists.md).

---

## Writing Philosophy for Management and Empirical Research

**This section distills the most important writing principles from leading management and empirical researchers.** These aren't optional style suggestions—they're what separates accepted papers from rejected ones.

> "A paper is a short, rigorous, evidence-based story with a takeaway readers care about."

### The Sources Behind This Guidance

This skill synthesizes writing philosophy from researchers who have published extensively in top management journals:

| Source | Key Contribution | Link |
|--------|-----------------|------|
| **Gopen & Swan** | 7 principles of reader expectations | [Science of Scientific Writing](https://cseweb.ucsd.edu/~swanson/papers/science-of-writing.pdf) |
| **John L. Creswell** | Research design and writing structure | [Research Design: Qualitative, Quantitative, and Mixed Methods Approaches](https://www.sagepub.com/en-us/nam/research-design/book236011) |
| **Robert K. Yin** | Case study research methods and writing | [Case Study Research and Applications](https://www.sagepub.com/en-us/nam/case-study-research-and-applications/book243774) |
| **Zachary Lipton** | Word choice, eliminating hedging | [Heuristics for Scientific Writing](https://www.approximatelycorrect.com/2018/01/29/heuristics-technical-scientific-writing-machine-learning-perspective/) |
| **Ethan Perez** | Micro-level clarity tips | [Easy Paper Writing Tips](https://ethanperez.net/easy-paper-writing-tips/) |

**For deeper dives into any of these, see:**
- [references/writing-guide.md](references/writing-guide.md) - Full explanations with examples
- [references/sources.md](references/sources.md) - Complete bibliography

### Time Allocation

Spend approximately **equal time** on each of:
1. The abstract
2. The introduction
3. The literature review and conceptual framework
4. The results and discussion

**Why?** Most reviewers form judgments before reaching your methods. Readers encounter your paper as: **title → abstract → introduction → conceptual framework → maybe the rest.**

### Writing Style Guidelines

#### Sentence-Level Clarity (Gopen & Swan's 7 Principles)

These principles are based on how readers actually process prose. Violating them forces readers to spend cognitive effort on structure rather than content.

| Principle | Rule | Example |
|-----------|------|---------|
| **Subject-verb proximity** | Keep subject and verb close | ❌ "The model, which was trained on..., achieves" → ✅ "The model achieves... after training on..." |
| **Stress position** | Place emphasis at sentence ends | ❌ "Accuracy improves by 15% when using attention" → ✅ "When using attention, accuracy improves by **15%**" |
| **Topic position** | Put context first, new info after | ✅ "Given these constraints, we propose..." |
| **Old before new** | Familiar info → unfamiliar info | Link backward, then introduce new |
| **One unit, one function** | Each paragraph makes one point | Split multi-point paragraphs |
| **Action in verb** | Use verbs, not nominalizations | ❌ "We performed an analysis" → ✅ "We analyzed" |
| **Context before new** | Set stage before presenting | Explain before showing equation |

**Full 7 principles with detailed examples:** See [references/writing-guide.md](references/writing-guide.md#the-7-principles-of-reader-expectations)

#### Micro-Level Tips (Ethan Perez)

These small changes accumulate into significantly clearer prose:

- **Minimize pronouns**: ❌ "This shows..." → ✅ "This result shows..."
- **Verbs early**: Position verbs near sentence start
- **Unfold apostrophes**: ❌ "X's Y" → ✅ "The Y of X" (when awkward)
- **Delete filler words**: "actually," "a bit," "very," "really," "basically," "quite," "essentially"

**Full micro-tips with examples:** See [references/writing-guide.md](references/writing-guide.md#micro-level-writing-tips)

#### Word Choice (Zachary Lipton)

- **Be specific**: ❌ "performance" → ✅ "accuracy" or "latency" (say what you mean)
- **Eliminate hedging**: Drop "may" and "can" unless genuinely uncertain
- **Avoid incremental vocabulary**: ❌ "combine," "modify," "expand" → ✅ "develop," "propose," "introduce"
- **Delete intensifiers**: ❌ "provides *very* tight approximation" → ✅ "provides tight approximation"

#### Precision Over Brevity (Jacob Steinhardt)

- **Consistent terminology**: Different terms for same concept creates confusion. Pick one and stick with it.
- **State assumptions formally**: Before theorems, list all assumptions explicitly
- **Intuition + rigor**: Provide intuitive explanations alongside formal proofs

### What Reviewers Actually Read

Understanding reviewer behavior helps prioritize your effort:

| Paper Section | % Reviewers Who Read | Implication |
|---------------|---------------------|-------------|
| Abstract | 100% | Must be perfect |
| Introduction | 90%+ (skimmed) | Front-load contribution |
| Figures | Examined before methods | Figure 1 is critical |
| Methods | Only if interested | Don't bury the lede |
| Appendix | Rarely | Put only supplementary details |

**Bottom line**: If your abstract and intro don't hook reviewers, they may never read your brilliant methods section.

---

## Management Journal and Conference Requirements Quick Reference

| Publication | Page Limit | Key Requirement |
|-------------|------------|-----------------|
| **Academy of Management Journal (AMJ)** | 35 pages | Theoretical contribution, rigorous methods, practical implications |
| **Journal of Applied Psychology (JAP)** | 35 pages | Methodological rigor, clear practical implications |
| **Strategic Management Journal (SMJ)** | 40 pages | Strategic focus, theoretical depth, empirical rigor |
| **Organization Science** | 35 pages | Multidisciplinary perspective, theoretical innovation |
| **Academy of Management Review (AMR)** | 40 pages | Conceptual/theoretical focus, integrative reviews |
| **Management Science** | 40 pages | Analytical rigor, interdisciplinary approach |

**Universal Requirements:**
- Double-blind review (anonymize submissions)
- References don't count toward page limit
- Appendices unlimited but reviewers not required to read
- Clear theoretical framework and empirical grounding
- Practical implications for managers

**Templates:** See [templates/](templates/) directory for common management journal templates.

---

## Using LaTeX Templates Properly

### Workflow 4: Starting a New Paper from Template

**Always copy the entire template directory first, then write within it.**

```
Template Setup Checklist:
- [ ] Step 1: Copy entire template directory to new project
- [ ] Step 2: Verify template compiles as-is (before any changes)
- [ ] Step 3: Read the template's example content to understand structure
- [ ] Step 4: Replace example content section by section
- [ ] Step 5: Keep template comments/examples as reference until done
- [ ] Step 6: Clean up template artifacts only at the end
```

**Step 1: Copy the Full Template**

```bash
# Create your paper directory with the complete template
cp -r templates/amj/ ~/papers/my-new-paper/
cd ~/papers/my-new-paper/

# Verify structure is complete
ls -la
# Should see: main.tex, amj.sty, Makefile, etc.
```

**⚠️ IMPORTANT**: Copy the ENTIRE directory, not just `main.tex`. Templates include:
- Style files (`.sty`) - required for compilation
- Bibliography styles (`.bst`) - required for references
- Example content - useful as reference
- Makefiles - for easy compilation

**Step 2: Verify Template Compiles First**

Before making ANY changes, compile the template as-is:

```bash
# Using latexmk (recommended)
latexmk -pdf main.tex

# Or manual compilation
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

If the unmodified template doesn't compile, fix that first. Common issues:
- Missing TeX packages → install via `tlmgr install <package>`
- Wrong TeX distribution → use TeX Live (recommended)

**Step 3: Keep Template Content as Reference**

Don't immediately delete all example content. Instead:

```latex
% KEEP template examples commented out as you write
% This shows you the expected format

% Template example (keep for reference):
% \begin{figure}[t]
%   \centering
%   \includegraphics[width=0.8\linewidth]{example-image}
%   \caption{Template shows caption style}
% \end{figure}

% Your actual figure:
\begin{figure}[t]
  \centering
  \includegraphics[width=0.8\linewidth]{your-figure.pdf}
  \caption{Your caption following the same style.}
\end{figure}
```

**Step 4: Replace Content Section by Section**

Work through the paper systematically:

```
Replacement Order:
1. Title and authors (anonymize for submission)
2. Abstract
3. Introduction
4. Literature Review
5. Methods
6. Results
7. Discussion
8. Conclusion
9. References (your .bib file)
10. Appendix
```

For each section:
1. Read the template's example content
2. Note any special formatting or macros used
3. Replace with your content following the same patterns
4. Compile frequently to catch errors early

**Step 5: Use Template Macros**

Templates often define useful macros. Check the preamble for:

```latex
% Common template macros to use:
\newcommand{\study}{YourStudyName}  % Consistent study naming
\newcommand{\eg}{e.g.,\xspace}        % Proper abbreviations
\newcommand{\ie}{i.e.,\xspace}
\newcommand{\etal}{\textit{et al.}\xspace}
```

**Step 6: Clean Up Only at the End**

Only remove template artifacts when paper is nearly complete:

```latex
% BEFORE SUBMISSION - remove these:
% - Commented-out template examples
% - Unused packages
% - Template's example figures/tables
% - Lorem ipsum or placeholder text

% KEEP these:
% - All style files (.sty)
% - Bibliography style (.bst)
% - Required packages from template
% - Any custom macros you're using
```

### Template Pitfalls to Avoid

| Pitfall | Problem | Solution |
|---------|---------|----------|
| Copying only `main.tex` | Missing `.sty`, won't compile | Copy entire directory |
| Modifying `.sty` files | Breaks journal formatting | Never edit style files |
| Adding random packages | Conflicts, breaks template | Only add if necessary |
| Deleting template content too early | Lose formatting reference | Keep as comments until done |
| Not compiling frequently | Errors accumulate | Compile after each section |

### Quick Template Reference

| Journal | Main File | Key Style File | Notes |
|---------|-----------|----------------|-------|
| Academy of Management Journal | `main.tex` | `amj.sty` | Standard management format |
| Journal of Applied Psychology | `main.tex` | `jap.sty` | Psychology-focused formatting |
| Strategic Management Journal | `main.tex` | `smj.sty` | Strategic management format |
| Organization Science | `main.tex` | `orgsci.sty` | Multidisciplinary format |

---

## Journal Resubmission & Format Conversion

When a paper is rejected or withdrawn from one venue and resubmitted to another, format conversion is required. This is a common workflow in management research.

### Workflow 3: Converting Between Journal Formats

```
Format Conversion Checklist:
- [ ] Step 1: Identify source and target template differences
- [ ] Step 2: Create new project with target template
- [ ] Step 3: Copy content sections (not preamble)
- [ ] Step 4: Adjust page limits and content
- [ ] Step 5: Update journal-specific requirements
- [ ] Step 6: Verify compilation and formatting
```

**Step 1: Key Template Differences**

| From → To | Page Change | Key Adjustments |
|-----------|-------------|-----------------|
| AMJ → JAP | 35 → 35 pages | Emphasize practical implications, adjust method section format |
| JAP → AMJ | 35 → 35 pages | Strengthen theoretical framework, expand literature review |
| AMJ → SMJ | 35 → 40 pages | Focus on strategic implications, add industry context |
| SMJ → Organization Science | 40 → 35 pages | Condense, emphasize multidisciplinary perspective |

**Step 2: Content Migration (NOT Template Merge)**

**Never copy LaTeX preambles between templates.** Instead:

```bash
# 1. Start fresh with target template
cp -r templates/jap/ new_submission/

# 2. Copy ONLY content sections from old paper
# - Abstract text
# - Section content (between \section{} commands)
# - Figures and tables
# - Bibliography entries

# 3. Paste into target template structure
```

**Step 3: Adjusting for Page Limits**

When cutting pages:
- Move detailed methodology to appendix
- Condense literature review (cite surveys instead of individual papers)
- Combine similar analyses into unified tables
- Use smaller figure sizes with subfigures
- Tighten writing: eliminate redundancy, use active voice

When expanding:
- Add additional robustness checks
- Expand discussion of theoretical implications
- Include more detailed practical recommendations
- Add qualitative examples or case illustrations

**Step 4: Journal-Specific Adjustments**

| Target Journal | Required Additions |
|----------------|-------------------|
| **AMJ** | Strong theoretical contribution, clear practical implications |
| **JAP** | Methodological rigor, detailed measurement scales |
| **SMJ** | Strategic focus, industry relevance, competitive advantage perspective |
| **Organization Science** | Multidisciplinary approach, process orientation |

**Step 5: Update References**

```latex
% Remove self-citations that reveal identity (for blind review)
% Update any "under review" citations to published versions
% Add new relevant work published since last submission
% Ensure appropriate balance of classic and recent references
```

**Step 6: Addressing Previous Reviews**

When resubmitting after rejection:
- **Do** address reviewer concerns in the new version
- **Do** add analyses/clarifications reviewers requested
- **Do** include a response to reviewers document (for most journals)
- **Don't** reference the previous submission or reviews in the paper itself

**Common Conversion Pitfalls:**
- ❌ Copying `\usepackage` commands (causes conflicts)
- ❌ Keeping old journal header/footer commands
- ❌ Forgetting to update `\bibliography{}` path
- ❌ Missing journal-specific required sections
- ❌ Exceeding page limit after format change

---

## Citation Workflow (Hallucination Prevention)

**⚠️ CRITICAL**: AI-generated citations have ~40% error rate. **Never write BibTeX from memory.**

### The Golden Rule

```
IF you cannot programmatically fetch a citation:
    → Mark it as [CITATION NEEDED] or [PLACEHOLDER - VERIFY]
    → Tell the scientist explicitly
    → NEVER invent a plausible-sounding reference
```

### Workflow 2: Adding Citations

```
Citation Verification (MANDATORY for every citation):
- [ ] Step 1: Search using Exa MCP or Semantic Scholar API
- [ ] Step 2: Verify paper exists in 2+ sources (Semantic Scholar + arXiv/CrossRef)
- [ ] Step 3: Retrieve BibTeX via DOI (programmatically, not from memory)
- [ ] Step 4: Verify the claim you're citing actually appears in the paper
- [ ] Step 5: Add verified BibTeX to bibliography
- [ ] Step 6: If ANY step fails → mark as placeholder, inform scientist
```

**Step 0: Use Exa MCP for Initial Search (Recommended)**

If Exa MCP is installed, use it to find relevant papers:
```
Search: "RLHF language model alignment 2023"
Search: "sparse autoencoders interpretability"
Search: "attention mechanism transformers Vaswani"
```

Then verify each result with Semantic Scholar and fetch BibTeX via DOI.

**Step 1: Search Semantic Scholar**

```python
from semanticscholar import SemanticScholar

sch = SemanticScholar()
results = sch.search_paper("attention mechanism transformers", limit=5)
for paper in results:
    print(f"{paper.title} - {paper.paperId}")
    print(f"  DOI: {paper.externalIds.get('DOI', 'N/A')}")
```

**Step 2: Verify Existence**

Confirm paper appears in at least two sources (Semantic Scholar + CrossRef/arXiv).

**Step 3: Retrieve BibTeX via DOI**

```python
import requests

def doi_to_bibtex(doi: str) -> str:
    """Get verified BibTeX from DOI via CrossRef."""
    response = requests.get(
        f"https://doi.org/{doi}",
        headers={"Accept": "application/x-bibtex"}
    )
    response.raise_for_status()
    return response.text

# Example
bibtex = doi_to_bibtex("10.48550/arXiv.1706.03762")
print(bibtex)
```

**Step 4: Verify Claims**

Before citing for a specific claim, access the paper and confirm the attributed claim actually appears.

**Step 5: Handle Failures Explicitly**

If you cannot verify a citation at ANY step:

```latex
% Option 1: Explicit placeholder
\cite{PLACEHOLDER_smith2023_verify}  % TODO: Could not verify - scientist must confirm

% Option 2: Note in text
... as shown in prior work [CITATION NEEDED - could not verify Smith et al. 2023].
```

**Always inform the scientist:**
> "I could not verify the following citations and have marked them as placeholders:
> - Smith et al. 2023 on reward hacking - could not find in Semantic Scholar
> - Jones 2022 on scaling laws - found similar paper but different authors
> Please verify these before submission."

### Summary: Citation Rules

| Situation | Action |
|-----------|--------|
| Found paper, got DOI, fetched BibTeX | ✅ Use the citation |
| Found paper, no DOI | ✅ Use arXiv BibTeX or manual entry from paper |
| Paper exists but can't fetch BibTeX | ⚠️ Mark placeholder, inform scientist |
| Uncertain if paper exists | ❌ Mark `[CITATION NEEDED]`, inform scientist |
| "I think there's a paper about X" | ❌ **NEVER cite** - search first or mark placeholder |

**🚨 NEVER generate BibTeX from memory—always fetch programmatically. 🚨**

See [references/citation-workflow.md](references/citation-workflow.md) for complete API documentation.

---

## Common Issues and Solutions

**Issue: Abstract too generic**

Delete first sentence if it could be prepended to any management paper. Start with your specific contribution.

**Issue: Introduction exceeds 1.5 pages**

Split background into Literature Review. Front-load contribution bullets. Literature review should start by page 2-3.

**Issue: Analyses lack explicit connection to hypotheses**

Add sentence before each analysis: "This analysis tests our hypothesis that [specific claim]..."

**Issue: Reviewers find paper hard to follow**

- Add explicit signposting: "In this section, we examine X"
- Use consistent terminology throughout
- Include figure captions that stand alone
- Clearly link each section to the conceptual framework

**Issue: Missing statistical significance**

Always include:
- p-values or confidence intervals
- Sample size justification
- Statistical tests used
- Effect sizes where appropriate

**Issue: Weak theoretical contribution**

- Explicitly connect findings to existing theory
- Identify gaps in the literature your work addresses
- Propose theoretical extensions or refinements

**Issue: Insufficient practical implications**

- Provide specific recommendations for managers
- Include concrete examples of how findings can be applied
- Discuss implications for organizational practice or policy

---

## Reviewer Evaluation Criteria

Reviewers assess management and empirical papers on four key dimensions:

| Criterion | What Reviewers Look For |
|-----------|------------------------|
| **Theoretical Contribution** | Advances existing theory, identifies new theoretical insights |
| **Methodological Rigor** | Sound research design, appropriate statistical analyses, reliable measurements |
| **Practical Implications** | Clear relevance to management practice, actionable recommendations |
| **Originality** | Novel research question, innovative approach, new insights |
| **Clarity** | Well-written, logical structure, easy to follow |

**Common Reviewer Concerns:**
- Insufficient theoretical grounding
- Methodological issues (sample size, measurement, analysis)
- Weak practical relevance
- Lack of originality
- Poorly organized or unclear writing

See [references/reviewer-guidelines.md](references/reviewer-guidelines.md) for detailed reviewer instructions.

---

## Tables and Figures

### Tables

Use `booktabs` LaTeX package for professional tables:

```latex
\usepackage{booktabs}
\begin{tabular}{lcc}
\toprule
Method & Accuracy ↑ & Latency ↓ \\
\midrule
Baseline & 85.2 & 45ms \\
\textbf{Ours} & \textbf{92.1} & 38ms \\
\bottomrule
\end{tabular}
```

**Rules:**
- Bold best value per metric
- Include direction symbols (↑ higher is better, ↓ lower is better)
- Right-align numerical columns
- Consistent decimal precision

### Figures

- **Vector graphics** (PDF, EPS) for all plots and diagrams
- **Raster** (PNG 600 DPI) only for photographs
- Use **colorblind-safe palettes** (Okabe-Ito or Paul Tol)
- Verify **grayscale readability** (8% of men have color vision deficiency)
- **No title inside figure**—the caption serves this function
- **Self-contained captions**—reader should understand without main text

---

## References & Resources

### Reference Documents (Deep Dives)

| Document | Contents |
|----------|----------|
| [writing-guide.md](references/writing-guide.md) | Gopen & Swan 7 principles, writing tips for management papers |
| [citation-workflow.md](references/citation-workflow.md) | Citation APIs, Python code, BibTeX management |
| [checklists.md](references/checklists.md) | Management journal submission requirements |
| [reviewer-guidelines.md](references/reviewer-guidelines.md) | Evaluation criteria, reviewer concerns, response strategies |
| [sources.md](references/sources.md) | Complete bibliography of all sources |

### LaTeX Templates

Templates in `templates/` directory: **AMJ**, **JAP**, **SMJ**, **Organization Science**.

**Compiling to PDF:**
- **VS Code/Cursor**: Install LaTeX Workshop extension + TeX Live → Save to auto-compile
- **Command line**: `latexmk -pdf main.tex` or `pdflatex` + `bibtex` workflow
- **Online**: Upload to [Overleaf](https://overleaf.com)

See [templates/README.md](templates/README.md) for detailed setup instructions.

### Key External Sources

**Writing Philosophy and Methods:**
- [Gopen & Swan: Science of Scientific Writing](https://cseweb.ucsd.edu/~swanson/papers/science-of-writing.pdf) - 7 reader expectation principles
- [John L. Creswell: Research Design](https://www.sagepub.com/en-us/nam/research-design/book236011) - Qualitative, quantitative, and mixed methods approaches
- [Robert K. Yin: Case Study Research](https://www.sagepub.com/en-us/nam/case-study-research-and-applications/book243774) - Case study methods and writing
- [Lipton: Heuristics for Scientific Writing](https://www.approximatelycorrect.com/2018/01/29/heuristics-technical-scientific-writing-machine-learning-perspective/) - Word choice and clarity
- [Perez: Easy Paper Writing Tips](https://ethanperez.net/easy-paper-writing-tips/) - Micro-level clarity

**APIs:** [Semantic Scholar](https://api.semanticscholar.org/api-docs/) | [CrossRef](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) | [Google Scholar](https://scholar.google.com/)

**Journals:** [Academy of Management Journal](https://aom.org/publications/amj) | [Journal of Applied Psychology](https://www.apa.org/pubs/journals/apl) | [Strategic Management Journal](https://onlinelibrary.wiley.com/journal/10970266) | [Organization Science](https://pubsonline.informs.org/journal/orsc)
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/masthead-mobile-dark.png">
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/masthead-mobile-light.png">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/masthead-dark.png">
  <img src="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/masthead-light.png" alt="Arpit Maurya — Systems and backend engineering, Bengaluru" width="100%">
</picture>

I build backend services in Go and use Python to find out where systems slow down or give the wrong answer. Some of my favorite engineering work happens on an 8 GB Mac, where every extra copy and every repeated computation has a measurable cost.

[Portfolio](https://arpit-maurya.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/arpit-maurya-741996313/) · [Contribution index](https://github.com/Arpitm544/Arpitm544/blob/main/CONTRIBUTIONS.md)

## Projects

**TaskNest** · Go, PostgreSQL<br>
I built the backend for a team workspace where people can invite a teammate, assign a milestone, and review the work they get back. The API routes are a short way to see how those pieces fit together. [Repository](https://github.com/Arpitm544/TaskNest) · [API routes](https://github.com/Arpitm544/TaskNest/blob/main/backend/routes/routes.go)

**InferBench** · Python, PyTorch, Apple Silicon<br>
How much time does a language model spend repeating work? I compared two decoding loops on Qwen2.5-0.5B. Reusing the attention keys and values made generation **3.04× faster** in my benchmark and produced the same tokens with greedy decoding. [Benchmark report](https://github.com/Arpitm544/InferBench/blob/main/RESEARCH_REPORT.md)

**Semantic Product Search** · Retrieval and ranking<br>
Across 1,000 validation searches, the engine found an exact product match among its candidates 95.3% of the time. Yet 20.9% of searches had no exact match in the top five. That gap gave me a reason to look more closely at ranking. [Error analysis](https://github.com/Arpitm544/Semantic-Product-Search-Engine/blob/main/docs/error-analysis.md)

## Open source

<!-- profile:summary -->
My work across **9 upstream projects** includes **23 pull requests** (9 merged), **15 issues**, and **6 code reviews**.
<!-- /profile:summary -->

- **mcp-use** merged my changes to unsubscribe cleanly when someone presses Ctrl+C in the CLI and to let people take screenshots from the interactive shell. [CLI fix](https://github.com/mcp-use/mcp-use/pull/1687) · [Screenshot support](https://github.com/mcp-use/mcp-use/pull/1592)
- **Accord Project** · I reported that switching steps discarded the text editor’s undo history, then opened a fix to preserve it. [Bug report](https://github.com/accordproject/template-playground/issues/1040) · [Proposed fix](https://github.com/accordproject/template-playground/pull/1044)
- **OpenChoreo** · I proposed showing environment overrides for review before promoting a project in Backstage. [Pull request](https://github.com/openchoreo/backstage-plugins/pull/843)

<!-- profile:recent -->
### Recent public pull requests

- Merged 30 Nov 2026 · [Arpitm544/Semantic-Product-Search-Engine#57 Simplify the search quality report](https://github.com/Arpitm544/Semantic-Product-Search-Engine/pull/57)
- Merged 26 Nov 2026 · [Arpitm544/Semantic-Product-Search-Engine#56 Refresh the Semantic landing page](https://github.com/Arpitm544/Semantic-Product-Search-Engine/pull/56)
- Merged 26 Nov 2026 · [Arpitm544/TaskNest#7 Render homepage while session check runs](https://github.com/Arpitm544/TaskNest/pull/7)
<!-- /profile:recent -->

[Browse my full contribution index by project →](https://github.com/Arpitm544/Arpitm544/blob/main/CONTRIBUTIONS.md) · [Other public contributions and personal projects](https://github.com/Arpitm544/Arpitm544/blob/main/COLLABORATIONS.md)

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/masthead-mobile-dark.png">
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/masthead-mobile-light.png">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/masthead-dark.png">
  <img src="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/masthead-light.png" alt="Arpit Maurya — Systems and backend engineering, Bengaluru" width="100%">
</picture>

I build backend services in Go. My favorite Python experiments start with something I can reproduce on my 8 GB Mac, like a slow decoder or a training run that changes course after a restart.

[Portfolio](https://arpit-maurya.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/arpit-maurya-741996313/) · [Open-source contributions](https://github.com/Arpitm544/Arpitm544/blob/main/CONTRIBUTIONS.md)

## InferBench · How much work does a decoder repeat?

My first decoder processed the entire prefix each time it generated a token. I wrote a second one that reused the attention keys and values. On my Mac, Qwen2.5-0.5B-Instruct generated the same tokens in **about a third of the time**. I repeated the benchmark from a fresh checkout.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/inferbench-mobile-dark.png">
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/inferbench-mobile-light.png">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/inferbench-dark.png">
  <img src="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/inferbench-light.png" alt="Mean decoding time without and with KV caching. Original run, 4.62 to 1.52 seconds. Repeat run, 3.63 to 1.21 seconds." width="100%">
</picture>

[Read the original results](https://github.com/Arpitm544/InferBench/blob/5e91766808b49ce9a79ab344458dfd25a2fda96d/RESEARCH_REPORT.md#71-kv-cache-comparison) · [See the repeat run](https://github.com/Arpitm544/InferBench/blob/5e91766808b49ce9a79ab344458dfd25a2fda96d/README.md#fresh-checkout-benchmark-results) · [Run it yourself](https://github.com/Arpitm544/InferBench#reproduce-the-kv-cache-result)

## More projects

**TaskNest** · Go, PostgreSQL, React<br>
I built the backend for a student workspace. Follow a milestone from assignment to submission and review in the Go routes, or try it with a teammate. [Open TaskNest](https://web.tasknest.tech/) · [Read the API routes](https://github.com/Arpitm544/TaskNest/blob/main/backend/routes/routes.go)

**Semantic Product Search** · Retrieval and ranking<br>
A search for “face masks without ear loops” ranked a mask *with* ear loops first. The first exact match was sixth. I traced failures like this across 1,000 validation searches to see where ranking went wrong. [Explore the quality report](https://semantic-product-search-frontend.vercel.app/quality) · [Read the error analysis](https://github.com/Arpitm544/Semantic-Product-Search-Engine/blob/main/docs/error-analysis.md#2-why-searches-fail)

**ML Training Reliability** · PyTorch debugging challenge<br>
Pause training after three steps. Reload the exact same model weights. After three more steps, the weights differ from an uninterrupted run. What did the checkpoint miss? [Inspect the broken checkpoint](https://github.com/Arpitm544/ml-training-reliability/blob/main/challenges/broken_checkpoint_resume/broken.py)

<details>
<summary>Reveal what the checkpoint needs</summary>

Adam remembers earlier gradients. The learning-rate scheduler counts steps. This test also adds random noise to each batch. I save the optimizer, scheduler, epoch, and random-number-generator state alongside the weights so the resumed run can take the same next step. [Read the fix](https://github.com/Arpitm544/ml-training-reliability/blob/main/challenges/broken_checkpoint_resume/solution.py) · [Compare the two runs in the test](https://github.com/Arpitm544/ml-training-reliability/blob/main/challenges/broken_checkpoint_resume/test_correctness.py)

</details>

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

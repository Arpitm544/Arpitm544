<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/arpit-sketch-mobile-dark.jpg">
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/arpit-sketch-mobile-light.jpg">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/arpit-sketch-dark.jpg">
  <img src="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/arpit-sketch-light.jpg" alt="Arpit Maurya, systems and backend, Bengaluru. An ink sketch of a laptop, a pencil and a filter-coffee tumbler." width="100%">
</picture>

I’m a backend developer in Bengaluru. I write Go for projects like TaskNest. Lately I’ve been using Python to see how much I can get out of the 8 GB Mac on my desk.

[Portfolio](https://arpit-maurya.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/arpit-maurya-741996313/)

## A note from InferBench

I wrote two decoding loops for Qwen2.5-0.5B-Instruct. The first went back over the whole prompt and every token it had generated so far. The second saved the attention keys and values between steps. Both picked the same tokens with greedy decoding.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/inferbench-notes-mobile-dark.png">
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/inferbench-notes-mobile-light.png">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/inferbench-notes-dark.png">
  <img src="https://raw.githubusercontent.com/Arpitm544/Arpitm544/main/assets/inferbench-notes-light.png" alt="KV caching cut mean decoding time from 4.62 to 1.52 seconds in the original run and from 3.63 to 1.21 seconds in the repeat." width="100%">
</picture>

My first attempt at the repeat ran out of memory. I had another model training on the same Mac. I paused it and ran each experiment on its own. [Original measurements](https://github.com/Arpitm544/InferBench/blob/5e91766808b49ce9a79ab344458dfd25a2fda96d/RESEARCH_REPORT.md#71-kv-cache-comparison) · [Notes from the repeat](https://github.com/Arpitm544/InferBench/blob/5e91766808b49ce9a79ab344458dfd25a2fda96d/README.md#fresh-checkout-benchmark-results) · [Run the benchmark](https://github.com/Arpitm544/InferBench#reproduce-the-kv-cache-result)

## A few other things I’ve built

**TaskNest** is a workspace for students to split up a project and review each other’s work. I wrote the Go backend. The milestone routes show how an assignment moves from one teammate to another for review. [Try TaskNest](https://web.tasknest.tech/) · [Go routes](https://github.com/Arpitm544/TaskNest/blob/main/backend/routes/routes.go)

**Semantic Product Search** once put a mask with ear loops at the top of the results for `face masks without ear loops`. The first exact match was sixth. I dug through 1,000 validation searches to see where else the ranking went wrong. [Error analysis](https://github.com/Arpitm544/Semantic-Product-Search-Engine/blob/main/docs/error-analysis.md#2-why-searches-fail) · [Search quality report](https://semantic-product-search-frontend.vercel.app/quality)

**ML Training Reliability** includes a checkpoint bug you can try. Pause training after three steps, reload the saved weights, and run three more. The weights end up different from a run that went straight through. What’s missing from the checkpoint? [Broken example](https://github.com/Arpitm544/ml-training-reliability/blob/main/challenges/broken_checkpoint_resume/broken.py)

<details>
<summary>What I had to save</summary>

Adam keeps a history of the gradients. The scheduler tracks the learning rate, and the test adds random noise to each batch. To pick up at the same step, I also saved the optimizer and scheduler state, the epoch, and the state of each random number generator. [Fix](https://github.com/Arpitm544/ml-training-reliability/blob/main/challenges/broken_checkpoint_resume/solution.py) · [Test](https://github.com/Arpitm544/ml-training-reliability/blob/main/challenges/broken_checkpoint_resume/test_correctness.py)

</details>

## Open source

<!-- profile:summary -->
My work across **10 upstream projects** includes **23 pull requests** (10 merged), **15 issues**, and **6 code reviews**.
<!-- /profile:summary -->

- **mcp-use** merged my changes to unsubscribe cleanly when someone presses Ctrl+C in the CLI and to let people take screenshots from the interactive shell. [CLI fix](https://github.com/mcp-use/mcp-use/pull/1687) · [Screenshot support](https://github.com/mcp-use/mcp-use/pull/1592)
- **Accord Project** · I reported that switching steps discarded the text editor’s undo history, then opened a fix to preserve it. [Bug report](https://github.com/accordproject/template-playground/issues/1040) · [Proposed fix](https://github.com/accordproject/template-playground/pull/1044)
- **OpenChoreo** · I proposed showing environment overrides for review before promoting a project in Backstage. [Pull request](https://github.com/openchoreo/backstage-plugins/pull/843)

<!-- profile:recent -->
### Recent public pull requests

- Merged 17 Dec 2026 · [accordproject/template-playground#1008 fix(share): preserve Request JSON in shared links](https://github.com/accordproject/template-playground/pull/1008)
- Opened 04 Dec 2026 · [Arpitm544/InferBench#1 Add a lightweight comparison against Transformers generation](https://github.com/Arpitm544/InferBench/pull/1)
- Merged 03 Dec 2026 · [Arpitm544/Semantic-Product-Search-Engine#58 Document setup and how to reproduce search results](https://github.com/Arpitm544/Semantic-Product-Search-Engine/pull/58)
<!-- /profile:recent -->

[Browse my full contribution index by project →](https://github.com/Arpitm544/Arpitm544/blob/main/CONTRIBUTIONS.md) · [Other public contributions and personal projects](https://github.com/Arpitm544/Arpitm544/blob/main/COLLABORATIONS.md)

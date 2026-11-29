Human Linguistic DNA in the Age of AI · Part 06/10
Where do large language models fail?

We asked nine models from eight families to write like Hostos, Penson and Salomé Ureña. Instead of asking which one did it best, we asked where each one failed.

To answer that we built the first version of the PLIM Failure Benchmark. Each dimension has a detector calibrated on human texts of the same genre: a generated text "fails" when it drifts further from the author than 95% of the author's own texts. We analysed 274 valid generations.

What we saw (the chart breaks it down by model):
• No model kept the 19th-century spelling of Penson and Salomé Ureña: 67–100% of texts came out modernised.
• Discourse and vocabulary drifted from the author far more often than punctuation.
• Some models impose their own style: closing formulas or Markdown in 72–79% of texts from two of them, versus 3–8% for three others.
• There was almost no literal copying of the corpus (≤ 3%).

We failed too. In the local pilot, the server silently truncated long prompts: 69 generations stopped at exactly 2,050 input tokens. The weak result of the combined strategy (G5) in that pilot was measured with incomplete instructions. That cause is demonstrated; the context window is now set and logged.

Other causes are only suspicions. Our prompts never asked for period spelling, so the modernisation may come from the model or from the task design.

Limits: 6 texts per model and strategy, and a threshold that by construction flags 5% of human texts.

The lesson for anyone evaluating AI: measuring by dimension exposes problems a single score hides, and checking the infrastructure is part of the experiment.

Which failure did you expect, and which one surprises you?

Data and code: github.com/3dluis/plim_research_lab

References: Ribeiro et al. (2020), doi:10.18653/v1/2020.acl-main.442; Wang et al. (2025), doi:10.18653/v1/2025.findings-emnlp.532

#LLM #ModelEvaluation #Stylometry #ArtificialIntelligence #NLP #CaribbeanLiterature

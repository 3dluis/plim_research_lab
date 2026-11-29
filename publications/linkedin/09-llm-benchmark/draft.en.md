Human Linguistic DNA in the Age of AI · Part 09/10
Not all LLMs fail in the same way

Comparing language models with a single number is tempting. We chose not to, and this part explains why.

We evaluated nine models from eight families (GPT, Claude, Gemini, DeepSeek, Llama, Mistral, Qwen and Gemma) with the same six strategies, the same authors and the same settings. Each model gets a scorecard with separate dimensions; the chart summarises four.

What sets the models apart is less how much they imitate than how they fail:
• Two models returned empty answers after hitting the token limit, even when asked for low reasoning effort. One completed 4 of 36 texts; the other, 19 of 36. It is a technical failure, not a linguistic one, but in practice it weighs the same.
• The model's own formulas or Markdown range from 3% to 79% of texts depending on the model.
• Spelling modernisation appears in every model we could assess, in 67–100% of applicable cases.
• Among models that completed their 36 texts, cost ranges from USD 0.02 to 0.52. Two models account for 78% of spend.

Which one is best? With 6 texts per model and strategy, our evaluator does not separate models or strategies: even generic texts are often attributed to the right author. Publishing a ranking would present noise as knowledge.

What caused the technical failures? We recorded that they hit the 2,500-token limit without returning text. Hidden reasoning is the most likely explanation, but we did not measure it directly.

For the community: a scorecard per model, with technical errors, refusals, cost and failures by dimension, helps more than a sorted table. The right tool depends on which failure you can afford.

Which failure would make you drop a model, even the most accurate one?

Data, scorecards and code: github.com/3dluis/plim_research_lab

References: Liang et al. (2023), arXiv:2211.09110; Ribeiro et al. (2020), doi:10.18653/v1/2020.acl-main.442

#LLM #Benchmark #ModelEvaluation #ArtificialIntelligence #OpenScience #NLP

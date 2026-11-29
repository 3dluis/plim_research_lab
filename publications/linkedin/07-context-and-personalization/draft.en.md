Human Linguistic DNA in the Age of AI · Part 07/10
More information does not always mean better results

Intuition says that if we give a model a linguistic profile, authentic examples and passages retrieved by style similarity, it will imitate the author better. We measured it.

We designed an ablation: eight conditions without the author's name, adding or removing one component at a time (profile, examples, style retrieval). Two models from different families, 18 texts per condition.

With Gemma 4 31B, any component improved attribution to the author compared with nothing, and the confidence interval of that gain excludes zero. But stacking components added nothing: examples alone (about 1,700 tokens) did as well as or slightly better than the full combination (about 6,400). With GPT-6 Luna the baseline was already high and no component improved it.

We also ran counterfactual cases. Giving another author's profile did not move the text away from the target author. With another author's profile and the target's own examples, Gemma reached its highest attribution among the counterfactuals. And with a profile from another genre, Gemma broke the requested form in a third of its texts; GPT-6 Luna never did.

What failed? We do not know yet, and we say so. The open hypotheses are context saturation, the model making little use of the profile when it has examples, or our evaluator not seeing what the profile changes. None of them is demonstrated.

Limits: two models, 6 author-task combinations, and an evaluator that recognises the author even in generic texts. A local replication is running.

The practical lesson: before combining personalisation techniques, measure each one on its own and count the tokens. More context costs more and may add nothing.

How much context do you give a model before checking whether it uses it?

Data and code: github.com/3dluis/plim_research_lab

References: Brown et al. (2020), arXiv:2005.14165; Salemi et al. (2024), doi:10.18653/v1/2024.acl-long.399

#LLM #Personalization #RAG #PromptEngineering #ArtificialIntelligence #Stylometry

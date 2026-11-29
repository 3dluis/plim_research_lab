Human Linguistic DNA in the Age of AI · Part 02/10
Do LLMs learn our style or merely imitate it?

When we ask a language model to write "like Hostos", what actually happens inside?

An LLM does not store books. During pre-training it learns to predict the next token from billions of texts. Each token becomes a vector (an embedding), and attention decides which parts of the context matter most for the prediction. When generating, the model picks one token at a time from a probability distribution. Writing "in the style of" someone therefore means shifting that distribution. It is also why the same prompt can return a different text every time.

In PLIM we do not touch the weights: no fine-tuning, no LoRA. We only test what fits in the context, known as in-context learning. Six strategies, from G0 (topic only) to G5 (a measured profile plus examples retrieved by stylistic similarity).

Three things are often mixed up:
• Imitating: reproducing recognisable surface features.
• Learning a style: generalising those features to new topics.
• Memorising: returning fragments of the original text.

Our benchmark measures the third. Across nine models, at most 3% of texts per model shared a long passage with the author's corpus. A recent preprint warns of the opposite case: apparent imitation that came from copying sentences out of the examples (Gupta & Ishihara, 2026). And we cannot know which works each model saw during pre-training, which limits any claim about what it "knows" about an author.

The failure that taught us most was not the model's but ours: at first, a generic text already looked "like Hostos" simply because it was an essay. Part 04 explains why.

Where would you draw the line between drawing on a style and copying it?

Repository: github.com/3dluis/plim_research_lab

References: Vaswani et al. (2017), arXiv:1706.03762; Brown et al. (2020), arXiv:2005.14165; Gupta & Ishihara (2026), arXiv:2611.05771 (preprint)

#LanguageModels #LLM #InContextLearning #Stylometry #ArtificialIntelligence #NLP

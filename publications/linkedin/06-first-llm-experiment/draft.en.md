Human Linguistic DNA in the Age of AI · Part 06/10

We asked a small model to write like Hostos, Penson and Salomé Ureña. The most revealing part was what it did without being asked.

The pilot: an open-weight model with 3 billion parameters (Qwen 2.5), run locally at no cost, under six strategies. G0 gives only the topic; G1 names the author; G2 adds three authentic excerpts; G3, a measured linguistic profile; G4, excerpts retrieved by stylistic similarity; G5 combines profile and excerpts. 36 texts, 6 per strategy.

First result: G0, with no name and no examples, was already "attributed" to the right author every time by three of the four evaluators. The evaluator was recognising the genre (an essay looks like Hostos), not the imitation. We fixed the evaluator so each text competes only with authors of its own genre. G0 then fell to 0.33–0.50, close to chance, while G2, G3 and G4 reached 0.83 with character n-grams. With 6 texts per strategy, that gap is two texts: a signal, not a conclusion.

Two model failures we logged:
• Form: of the 4 poems requested with the structured profile (G3 and G5), 3 came out as prose; without the profile, 0 of 8.
• Diversity: the generated texts were closer to each other (between-author distance 0.74–0.95) than the originals (1.44).

G5, which combines everything, was not the best strategy in this pilot. We are investigating possible causes: context overload, conflicting instructions, a model that is too small, or plain chance with a tiny sample. None is demonstrated yet. A replication with a 31-billion-parameter model is still being completed.

No verbatim copying: the longest sequence shared with the original works was 5–6 words.

What would you expect from a larger model?

Data and code: github.com/3dluis/plim_research_lab

References: Wang et al. (2025), doi:10.18653/v1/2025.findings-emnlp.532; Mikros (2025), doi:10.1093/llc/fqaf035

#LLM #OpenModels #Personalization #Stylometry #ArtificialIntelligence #ModelEvaluation

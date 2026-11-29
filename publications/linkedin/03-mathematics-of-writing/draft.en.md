Human Linguistic DNA in the Age of AI · Part 03/10
Can we really measure linguistic identity?

Can a way of writing be turned into numbers without losing what matters?

Stylometry tries by measuring what we usually ignore when reading: the frequency of function words ("of", "that", "and"), sentence length, lexical richness (MATTR, MTLD), character n-grams, punctuation. Each chunk of text becomes a vector, and the distance between vectors, such as Burrows' Delta or its Cosine Delta variant, estimates how similar two styles are.

We measured more than fifty features in 909 chunks from eleven public-domain authors. Some results are intuitive: essayists write longer sentences than poets (Hostos, 30.5 words per sentence; Salomé Ureña, 11.0).

Others force us to think. Within a single genre, the variation between authors is wide: in narrative, Javier Angulo Guridi uses 14.5 semicolons per 1,000 words and Ricardo Palma 5.0. Is that personal style, a printing-house convention or an OCR error? With these data we cannot yet tell them apart, and we log it as one of our methodological failures.

One warning: verse breaks sentences differently, so comparing a poet with an essayist mostly measures genre. That is why we always compare within a genre, against control authors. The same features now power the detectors of our failure benchmark: a generated text fails when it drifts further from the author than 95% of the author's own texts.

The practical lesson for the community: a stylometric number is not a fingerprint. It depends on the edition, the digitisation and how the text is chunked. We publish the extraction code so anyone can audit those decisions.

What would you measure to recognise your own writing?

Repository: github.com/3dluis/plim_research_lab

References: Burrows (2002), doi:10.1093/llc/17.3.267; Evert et al. (2017), doi:10.1093/llc/fqx023; McCarthy & Jarvis (2010), doi:10.3758/BRM.42.2.381

#Stylometry #DataScience #NLP #ComputationalLinguistics #CaribbeanLiterature #ArtificialIntelligence

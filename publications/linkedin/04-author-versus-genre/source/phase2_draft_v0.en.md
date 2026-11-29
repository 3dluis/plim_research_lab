# Series "Human linguistic identity in the age of artificial intelligence" · Phase 2

**Identity or edition? What a single letter taught us about stylometry**

Before asking whether a language model can imitate Hostos, Penson or Salomé Ureña, we had to
answer a more basic question: can these authors be told apart in their own writing?

We analysed about 306,000 words of public-domain works: three works by Eugenio María de
Hostos, César Nicolás Penson's *Cosas añejas* and Salomé Ureña's *Poesías* (1880). We removed
third-party prologues, notes and appendices, and evaluated seven classifiers.

The first result looked excellent: 0.92–0.98 balanced accuracy. We did not take it as evidence
of linguistic identity, for three reasons:

1. Each author contributes one main genre: essay, narrative tradition and poetry. The
   classifier may be recognising the genre, not the person.
2. Penson and Ureña have one book each. Testing on chapters of the same book gives an upper
   bound, not a generalisation.
3. When the statistical test treats each book as the independent unit, the separation is
   no longer significant (p = 0.10–0.20).

The most interesting finding came from a Hostos work printed in Chile in 1872. That edition
spells the Spanish "and" as "i" instead of "y". Methods based on the most frequent words attributed only 7% of
its fragments to Hostos; with Cosine Delta, 26 of its 28 fragments were assigned to Salomé Ureña.
The distance between Hostos's own works (1.09) was similar to the distance between different
authors (1.04).

We suspected the spelling and tested it: replacing every "i" with "y" only raised correct
attributions from 7% to 14%. The letter did not explain the error. Edition, genre and topic
remain on the list of suspects.

What changes? Before measuring whether AI imitates someone, we need an evaluator that
recognises the author in works it has never seen. When we compared each author with others of
the same genre and period, that signal appeared, weakly, only in the essay. A well-measured negative result is knowledge too.

Next: what happens when a language model tries to write like these authors.

Data, code and tables: github.com/3dluis/plim_research_lab

References: Burrows (2002), doi:10.1093/llc/17.3.267 · Evert et al. (2017),
doi:10.1093/llc/fqx023 · Eder (2015), doi:10.1093/llc/fqt066

#Stylometry #ComputationalLinguistics #ArtificialIntelligence #CaribbeanLiterature

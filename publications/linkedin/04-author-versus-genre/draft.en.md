Human Linguistic DNA in the Age of AI · Part 04/10
When 98% accuracy can be misleading

98% accuracy looks like good news. For us it was a warning sign.

Before any AI experiment, we wanted to check something basic: can Hostos, Penson and Salomé Ureña be told apart in their own writing? Seven classifiers did it, with balanced accuracy between 0.92 and 0.98.

The catch: each author contributed a single genre. Essay, narrative tradition and poetry. The classifier could be recognising the genre, or even the book, rather than the person.

We tested this in two ways.
First, with a stricter null baseline: randomly reassigning authors to whole books, because chapters of the same book are not independent. The separation was no longer significant (p = 0.10 to 0.20).
Then we added control authors from the same period and genre: Lugo and Tejera against Hostos; Palma, Angulo Guridi and Galván against Penson; Pérez, Avellaneda and Gautier against Salomé Ureña.

Result: in narrative and poetry, accuracies of 0.73–0.92 do not beat what a classifier that only recognises books achieves (p = 0.065 to 0.80). Only in the essay does an author signal appear (p = 0.043), and it does not survive correction for multiple comparisons.

Where was the failure? In the methodology, not the model; our benchmark logs it as an evaluation failure. A high metric on a weak design measures something we were not looking for. The fix was to change the question: always compare within a genre, against a null that respects the dependence in the data.

For anyone evaluating AI systems, the lesson goes beyond literature: before celebrating an accuracy, ask what other variable could explain it.

Which "high accuracy" in your own work would survive this test?

Data and code: github.com/3dluis/plim_research_lab

References: Evert et al. (2017), doi:10.1093/llc/fqx023; Eder (2015), doi:10.1093/llc/fqt066; Wegmann et al. (2022), doi:10.18653/v1/2022.repl4nlp-1.26

#Stylometry #AuthorshipAttribution #DataScience #ModelEvaluation #ArtificialIntelligence #CaribbeanLiterature

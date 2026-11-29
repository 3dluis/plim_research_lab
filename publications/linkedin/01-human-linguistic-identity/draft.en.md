Human Linguistic DNA in the Age of AI · Part 01/10
Human linguistic DNA

Why can we often recognise someone by the way they write, even when the text is unsigned?

Linguists call it idiolect: each person's own variety of language. The small words we repeat, how long our sentences run, where the commas go, how we open and close an argument. Stylometry tries to measure part of that trace. Mosteller and Wallace used it in 1964 to attribute the disputed Federalist Papers; Burrows formalised the Delta measure in 2002, still a reference today.

Language models can write "in the style of" almost anyone. PLIM Research Lab asks a less comfortable question: do they actually learn a linguistic identity, or do they produce a generic approximation? And if they approximate it, does the diversity between authors survive?

We chose six Dominican and Caribbean authors: Hostos, Salomé Ureña, Penson, Duarte, Bosch and Balaguer. The first obstacle was not technical. Bosch and Balaguer are still under copyright (life + 70 years under Dominican law), so they stay in the catalogue unprocessed. Reliable transcriptions of Duarte are scarce. We documented these gaps instead of filling them with texts of doubtful authorship.

Later we found something that changed the design: a classifier can recognise the literary genre instead of the author. So we added control authors from the same genre and period, such as Américo Lugo, Ricardo Palma and José Joaquín Pérez.

Three questions drive the series:
1. Can these authors be told apart in their own writing, beyond genre and edition?
2. What does a model need, without retraining, to get close to an author?
3. Does AI reduce the diversity between voices?

Over ten parts we will share what works and, above all, what fails: we built an open failure benchmark to measure where LLMs lose a person's linguistic identity.

Which feature of your writing do you think gives you away?

Code, data and protocol: github.com/3dluis/plim_research_lab

References: Mosteller & Wallace (1964); Burrows (2002), doi:10.1093/llc/17.3.267; Coulthard (2004), doi:10.1093/applin/25.4.431

#Idiolect #Stylometry #ComputationalLinguistics #ArtificialIntelligence #CaribbeanLiterature #NLP

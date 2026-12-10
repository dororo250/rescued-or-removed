# Rescued or Removed? How Russia Frames the Deportation of Ukrainian Children

**Status:** work in progress. The evidence and policy-timeline parts are done; the narrative analysis is waiting for coded statements.

**Question:** Which narratives has Russia used to frame the deportation of Ukrainian children, how did they change over time (especially after the ICC arrest warrants of March 2023), and how do they compare with the documented evidence?

## Why it matters

International investigators have documented the deportation and forcible transfer of Ukrainian children, and the International Criminal Court has issued arrest warrants for Vladimir Putin and Russia's children's commissioner, Maria Lvova-Belova. Russia presents the same events as humanitarian rescue. These narratives are not just noise around the crime: they help delay accountability and obstruct children's return. This project measures them and sets them against the evidence.

## What the project does

0. **Scale and scope** ([notebook 00](notebooks/00_scale_and_scope.ipynb)): what each number counts, from children living under occupation to children traced by name, and the wider system of camps, youth movements and military training.
1. **Evidence** ([notebook 01](notebooks/01_evidence.ipynb)): what independent investigators have documented, from the Yale Humanitarian Research Lab's 2024 report.
2. **Policy timeline** ([notebook 02](notebooks/02_policy_timeline.ipynb)): Russian laws and decrees on children next to the main international responses.
3. **Narratives** ([notebook 03](notebooks/03_narratives.ipynb)): Russian official and state-media statements, each coded by narrative, analysed over time and before and after the ICC warrants.

## First findings (evidence and timeline)

- **Different numbers count different things.** About 1.6 million children live under occupation and are exposed to indoctrination and militarisation. More than 20,000 have been deported or forcibly transferred, and more than 2,100 returned. Yale's 314 are only the children investigators could trace by name into Russia's adoption and fostering system: a verified minimum for one part of the programme, not the total ([chart](figures/fig0a_where_314_fits.png)).
- **Most deported children were not sent to families.** They went to camps, boarding schools, sanatoria and re-education or military-training programmes. At least 175 such facilities had been identified by the end of 2025. In occupied territory, more than 344,600 children take part in the state youth movement "Movement of the First" (Russia's own figure), more than 44,000 in the military-patriotic movement Yunarmiya, and at least 479 cadet classes prepare pupils for military careers ([chart](figures/fig0b_beyond_adoption.png)).

![Where the 314 fits](figures/fig0a_where_314_fits.png)

- **Of 314 children** Yale researchers identified in Russia's adoption and fostering system, at least **208 (66%)** were placed with Russian citizens or given a Russian guardian, at least **122 (39%)** were taken from institutions in Ukraine, and at least **67 (21%)** were given Russian citizenship. Yale assesses the true numbers are significantly higher ([chart](figures/fig1_evidence_314_children.png)).
- **Russia's own figure exceeds what investigators could verify.** Lvova-Belova claimed 380 children were placed under guardianship with Russian citizens; Yale could individually identify 166 ([chart](figures/fig2_claim_vs_verified.png)). The official claim confirms the practice rather than contradicting the evidence.
- **The legal framework built up through 2022:** a decree simplifying citizenship for children from Ukraine (May), a state youth movement (July), annexation (September), a "traditional values" decree (November), then an education law for annexed regions (February 2023), weeks before the ICC warrants ([chart](figures/fig3_policy_timeline.png)).

![Policy timeline](figures/fig3_policy_timeline.png)

## Narrative categories

From an analysis of Russian messaging ahead of the International Coalition for the Return of Ukrainian Children meeting, refined in [`data/codebook/narratives.csv`](data/codebook/narratives.csv):

| Code | Narrative |
|---|---|
| N0 | Denial ("we didn't kidnap anyone") |
| N1 | Rescue or evacuation |
| N2 | The children are "really Russian" |
| N3 | Benign care: safe, happy children; camps as holidays |
| N4 | Discrediting accountability: the ICC as political |
| N5 | Children as bargaining chips in exchanges |

## Data

See [`data/README.md`](data/README.md) for every source. In short:
- **Scale and scope:** figures on deportations, returns, occupation, camps and militarisation, from the Georgetown ICJI report (2026), Yale and the article, each with its kind (verified, reported, estimate or Russia's own figure).
- **Yale Humanitarian Research Lab (2024):** aggregate figures, transcribed by hand with page numbers.
- **Georgetown ICJI interim report (2026) and Yale:** Russian laws and decrees, with links to the official texts.
- **Statements:** collected and coded by Daria Samarska (in progress), using the [coding guide](data/codebook/README.md).

The source reports are copyrighted and are linked, not included.

## How to reproduce

```
pip install -r requirements.txt
jupyter notebook
```

Run the notebooks in order, 00 to 03.

Print-ready versions of the scale chart and the policy timeline, sized for an A4 page in a Times-style font with no title inside the image, are made by `python scripts/paper_figures.py` and saved in `figures/paper/`.

## Limitations

- Yale's counts cover only children whose identities could be confirmed; they are minimums.
- The timeline is a selection of events, not a complete list of Russian legislation.
- Narrative coding involves judgement. The coding guide sets rules, and a re-coding check measures consistency.

## Ethics

Aggregate figures only. The project does not use, store or publish information about individual children.

## Next steps

- Collect and code at least 50 Russian statements (starting with the EUvsDisinfo database).
- Add the UN General Assembly resolution, the OSCE Moscow Mechanism report and the coalition's Brussels meeting to the timeline.
- Compare narratives by language: does Russia tell domestic and international audiences different stories?

## Author

Daria Samarska

_Development note: notebook code and data documentation were written with Claude (Anthropic). Research design, narrative categories and statement coding: Daria Samarska._

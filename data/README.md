# Data

## Sources (cited, not redistributed)

The reports below are copyrighted, so this repository does not include them. Download them from the links, and if you want local copies, keep them in `data/private/`, which is never uploaded.

| Source | Use in this project | Link |
|---|---|---|
| Raymond, Hathaway, Howarth et al., *Russia's Systematic Program of Coerced Adoption and Fostering of Ukraine's Children*, Humanitarian Research Lab at Yale School of Public Health, 3 December 2024 | Aggregate figures on identified children (`raw/evidence_yale_2024.csv`) | https://conflictobservatory.org |
| International Criminal Justice Initiative (Georgetown University Law Center), *Indoctrination and Militarization of Ukrainian Children by the Russian Federation: An Analysis under International Law*, interim report, 16 September 2026 | Russian laws and decrees cited in its footnotes (`raw/policy_timeline.csv`) | _add link once public_ |
| Article on Russian narratives about deported Ukrainian children, ahead of the International Coalition for the Return of Ukrainian Children ministerial meeting in Brussels | The narrative categories in `codebook/narratives.csv` | _add link_ |

## Files

### `raw/scale_and_scope.csv`
Figures that put the project's numbers in context: children under occupation, deportations and transfers, returns, children traced into adoption, and the wider system of camps, youth movements, cadet classes and military training. Transcribed by hand with the source page and exact wording. The `kind` column records how each figure was produced: verified individually, reported, estimate, or self-reported by a Russian organisation (which may be inflated or incomplete).

The returns figure comes from the article; add its link. The Georgetown report's figures are themselves drawn from monitoring by Almenda, the OSCE Moscow Mechanism and Russian organisations' own reports.

### `raw/evidence_yale_2024.csv`
Aggregate figures transcribed by hand from the Yale report, with the PDF page and the report's own wording for each, so every number can be checked. **Aggregate counts only: no information about individual children.**

Watch the denominators: some figures refer to all 314 children, others only to the 148 listed in Russia's databases or the 166 placed directly with Russian citizens. The `denominator` and `group` columns record this.

Note: in the report's Figure 4.1, the numbers in brackets after each Russian region are map labels, not counts of children.

### `raw/policy_timeline.csv`
Russian laws and decrees, and international responses, with the official source for each where available. Checked by hand against the reports' footnotes.

### `codebook/narratives.csv`
The narrative categories used to label statements. See [`codebook/README.md`](codebook/README.md).

### `coded/statements.csv`
Russian official and state-media statements, each labelled with its narratives. **Collected and coded by Daria Samarska.** Starts empty; see the coding guide.

### `processed/`
Created by the notebooks. Do not edit by hand.

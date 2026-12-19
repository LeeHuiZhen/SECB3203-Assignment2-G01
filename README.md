# Expression Analysis Toolkit (SECB3203 Assignment 2)

> Replace the text in this template. The README must let a stranger install, run and test the
> project with the exact commands below. All data are synthetic teaching data, not experimental data.

## Group

- Group ID: <G01>
- Members: <WANG RONGYING(X26EC0010)>, <full name (matric)>, <full name (matric)>

## What this project does

<This toolkit cleans and processes synthetic gene expression data. The ExpressionDataset class ensures consistent storage of expression matrix and sample metadata, and protects the original raw data from accidental modification. The analysis pipeline integrates metadata, computes summary statistics, ranks genes, and exports processed tables and final results into output files.>

## Set up

```
python -m venv .venv
<activate command for your system>
pip install -r requirements.txt
```

## Run

the `results/` folder will contain exported expression CSV, grouped summary table, and ranked gene table for downstream inspection and visualisation.

## Test and lint

```
python -m pytest
ruff check src
```

## Our parameters
Our pseudocount, min_cpm, min_samples and top_n are in data/params.json.
- pseudocount: **<0.5>**
- min_cpm: **<8000>**
- min_samples: **<6>**
- top_n: **<7>**
They are read by main() and passed to the methods; they are not typed into the methods.

## Design
ExpressionDataset protects the original data by always returning copies instead of modifying internal stored data in-place. Data tables and metadata handling rely on pandas for table operations, while numerical calculations for expression values use NumPy for efficient computation.

## Results and interpretation
Detailed analysis explanation can be found in `docs/interpretation.md`. The highest-ranked gene from the count-based ranking is **<TOPGENE>**.

## Limitations
This project works only with the provided synthetic teaching dataset and may not handle large real experimental datasets well. It does not calculate statistical p-values for differential expression, so statistical significance cannot be evaluated.

## Who did what

| Member | Main contributions | Commits |
|---|---|---|
| **<WANG RONGYING>** | `with_metadata`, `group_summary`, `to_csv`, `export_ranking`, metadata integration, CSV export, corresponding unit tests, documentation | **<5>** |
| <Lee Hui Zhen> | ... | ... |
| <luqman> | ... | ... |
| <MENMBER 4> | ... | ... |

## AI use
See AI_USE_LOG.md. AI was used to guide function design and draft documentation; all code and outputs were reviewed and verified manually before committing.

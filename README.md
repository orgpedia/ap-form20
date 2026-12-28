# ap-form20

Andhra Pradesh's Form 20s, the final result sheets of its elections: every candidate's votes at every
polling station, each traceable to the cell of the page it was read from. Made from
[orgpedia/template.ec-form20](https://github.com/orgpedia/template.ec-form20) (its spec.md); the code is the
`ecform20` package there, and docflow and GovDoc from [orgpedia/doc](https://github.com/orgpedia/doc).

The sources and the GovDoc files are on the HuggingFace dataset
[Orgpedia/ec-form20](https://huggingface.co/datasets/Orgpedia/ec-form20), in `pdfs/ap/` and
`govdocs/ap/`, a zip an election.

    cp env.example .env      # and fill it in
    make install
    make list_all pull_hf import flow
    make help                # every target

The elections are in `state.yml`; what this state decides for itself is in `SPEC.md`.

<!-- csv:start -->
## The votes, as CSV

`csv/<election>/` has a file a constituency: a line a polling station, a column a candidate. Every line says whether the constituency's
votes agree with the Election Commission's (`check`: `pass`, `near` within 1%, `fail`, `cannot`). [csv/README.md](csv/README.md) has the columns.

| Election | Constituencies | Polling stations | Verified (pass or near) |
|---|---:|---:|---:|
| [Lok Sabha 2014](csv/ge-2014/summary.csv) | 165 | 36,963 | 19,626 |
| [Lok Sabha 2019](csv/ge-2019/summary.csv) | 161 | 35,514 | 20,132 |

<!-- csv:end -->

## Status

<!-- status:start -->
| Election | Counted on | Sources | Downloaded | Read | Waiting for OCR | On the dataset | archive.org | Wayback |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Andhra Pradesh Assembly 2004 |  | 294 | 292 | 292 | 0 | 292 | 0 | 0 |
| Andhra Pradesh Assembly 2009 |  | 294 | 294 | 293 | 1 | 294 | 0 | 0 |
| Andhra Pradesh Assembly 2019 |  | 175 | 175 | 0 | 1 | 1 | 0 | 0 |
| Lok Sabha 2004 |  | 292 | 0 | 0 | 0 | 0 | 0 | 0 |
| Lok Sabha 2009 |  | 283 | 0 | 0 | 0 | 0 | 0 | 0 |
| Lok Sabha 2014 |  | 175 | 175 | 165 | 0 | 175 | 0 | 0 |
| Lok Sabha 2019 |  | 200 | 200 | 161 | 39 | 200 | 0 | 0 |
| Lok Sabha 2024 | 2024-06-04 | 25 | 25 | 0 | 25 | 25 | 0 | 0 |
| **all** | | **1738** | **1161** | **911** | **66** | **987** | **0** | **0** |

_Written by `make status`._
<!-- status:end -->

**Licences.** The Form 20s are the Election Commission's and the Chief Electoral Officers' publications. The text of
scanned pages is read by IndicOCR (Bodhan AI) and is under the Indic Open Model License (attribution, share-alike).

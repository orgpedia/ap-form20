# form20/build_doc_

Each Form 20's GovDoc file, as printed (template.ec-form20 spec.md §E7): the text layer of born-digital pages (free),
and the tables of scanned pages read by IndicOCR in strips of rows (paid, by batch), then the Form's own arithmetic.

    make flow                the listed Forms; the scanned pages wait (nothing paid)
    make ocr                 how many strips wait, and their price
    make ocr PAY=1           sent to IndicOCR; waits up to 8 hours through every round
    make report sample       the arithmetic by election (review/f20_rows.md); review lists for Studio
    make export              the GovDoc files moved to export/form20/build_doc_/, links left

`src/flow.yml` is rendered by copier from states.yml; `conf/` holds a person's edits; `output/` the status records
(committed) and links to the GovDoc files; `batches.json` the model batches and their cost (committed).

<!-- issues -->
## Issues

Over 977 files (written by `docflow export`).

| Step | Issue | Severity | Files | Share | Count |
|---|---|---|--:|--:|--:|
| text | `core:text_left` | info | 360 | 36.8% | 5,197 |
| text | `core:text_unread` | warning | 50 | 5.1% | 772 |
| table_check | `core:table_total` | warning | 274 | 28.0% | 3,576 |
| table_check | `core:table_column_empty` | info | 67 | 6.9% | 692 |
| table_check | `core:cell_spill` | warning | 36 | 3.7% | 461 |
| table_check | `core:table_rows_missing` | warning | 132 | 13.5% | 310 |
| scan_split | `f20:scan_loop` | warning | 20 | 2.0% | 170 |
| scan_split | `f20:scan_no_rows` | info | 34 | 3.5% | 52 |
| scan_split | `f20:scan_cut` | warning | 10 | 1.0% | 19 |
| scan_split | `f20:scan_text_dropped` | info | 2 | 0.2% | 5 |
| check | `f20:column_sum` | error | 388 | 39.7% | 5,103 |
| check | `f20:row_sum` | error | 231 | 23.6% | 3,926 |
| check | `f20:rows_checked` | info | 911 | 93.2% | 911 |
| check | `f20:pages_out_of_order` | info | 14 | 1.4% | 14 |
| check | `f20:no_vote_table` | error | 6 | 0.6% | 6 |
<!-- /issues -->

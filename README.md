# showcase-fatturapa-price-drift

Commercial audit workflow that compares each month of Italian FatturaPA XML (.xml and signed .xml.p7m) supplier invoices against a rolling 90-day baseline to surface silent cost changes in euros.

> Source policy: The production parsing, item-normalization, fuzzy clustering, and DuckDB drift-scoring engine runs privately. This repository publishes only the data contract, output schema, and synthetic sample results. No open-source reuse license is granted.

## What it flags

- PRICE_UP: Unit price increases above threshold versus the supplier's rolling 90-day median.
- DISCOUNT_DROPPED: Recurring invoice line discounts (ScontoMaggiorazione, type SC) missing in the latest period.
- NEW_FEE: First-time ancillary charges (shipping, handling, urgent delivery, payment fees) absent in the prior 90 days.
- VAT_SHIFT: Changes in AliquotaIVA on previously seen items from the same supplier.

Each finding includes a confidence level (HIGH for exact supplier item codes, MEDIUM for normalized description matches) and an invoice-to-invoice audit trail (ref_invoice -> current_invoice).

## Synthetic sample output

Generated from 4 synthetic FatturaPA invoices (3 historical baseline months + 1 current month):

Anomalie rilevate: 4 | Impatto netto stimato: 91.00 EUR

| supplier_name | voce | drift_type | storico | attuale | euro_impact | confidence | verifica |
| :--- | :--- | :--- | ---: | ---: | ---: | :--- | :--- |
| Fornitore Alfa Srl | Cartucce toner nero laser pro | PRICE_UP | 40.0 | 46.0 | 60.0 | HIGH | FT-003 -> FT-004 |
| Fornitore Alfa Srl | Spese trasporto espresso urgente | NEW_FEE | 0.0 | 35.0 | 35.0 | MEDIUM | nuova -> FT-004 |
| Fornitore Alfa Srl | Carta A4 80gr risma 500 fogli | VAT_SHIFT | 22.0 | 10.0 | -24.0 | HIGH | FT-003 -> FT-004 |
| Fornitore Alfa Srl | Manutenzione stampanti dicembre | DISCOUNT_DROPPED | 10.0 | 0.0 | 20.0 | HIGH | FT-003 -> FT-004 |

## Request a sample check

Send an anonymized batch of 50–100 invoice lines (.zip, .xml, or .xml.p7m) to receive a two-sheet Excel report (Riepilogo and Anomalie). Source code licensing for internal deployment is available under a dedicated commercial agreement.

Contact: zbassma03@gmail.com

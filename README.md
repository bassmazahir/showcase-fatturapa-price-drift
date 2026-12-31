showcase-fatturapa-price-drift
Commercial audit workflow that compares each month of Italian FatturaPA XML (.xml and signed .xml.p7m) supplier invoices against a rolling 90-day baseline to surface silent cost changes in euros.
Source policy: The production parsing, item-normalization, fuzzy clustering, and DuckDB drift-scoring engine runs privately. This repository publishes only the data contract, output schema, and synthetic sample results. No open-source reuse license is granted.
What it flags
PRICE_UP: Unit price increases above threshold versus the supplier's rolling 90-day median.
DISCOUNT_DROPPED: Recurring invoice line discounts (ScontoMaggiorazione, type SC) missing in the latest period.
NEW_FEE: First-time ancillary charges (shipping, handling, urgent delivery, payment fees) absent in the prior 90 days.
VAT_SHIFT: Changes in AliquotaIVA on previously seen items from the same supplier.
Each finding includes a confidence level (HIGH for exact supplier item codes, MEDIUM for normalized description matches) and an invoice-to-invoice audit trail (ref_invoice -> current_invoice).
Synthetic sample output
Generated from 4 synthetic FatturaPA invoices (3 historical baseline months + 1 current month):
Anomalie rilevate: 4 | Impatto netto stimato: 91.00 EUR
supplier_namevocedrift_typestoricoattualeeuro_impactconfidenceverificaFornitore Alfa SrlCartucce toner nero laser proPRICE_UP40.046.060.0HIGHFT-003 -> FT-004Fornitore Alfa SrlSpese trasporto espresso urgenteNEW_FEE0.035.035.0MEDIUMnuova -> FT-004Fornitore Alfa SrlCarta A4 80gr risma 500 fogliVAT_SHIFT22.010.0-24.0HIGHFT-003 -> FT-004Fornitore Alfa SrlManutenzione stampanti dicembreDISCOUNT_DROPPED10.00.020.0HIGHFT-003 -> FT-004Synthetic sample outputEsporta in Fogli
Request a sample check
Send an anonymized batch of 50–100 invoice lines (.zip, .xml, or .xml.p7m) to receive a two-sheet Excel report (Riepilogo and Anomalie). Source code licensing for internal deployment is available under a dedicated commercial agreement.
Contact: zbassma03@gmail.com

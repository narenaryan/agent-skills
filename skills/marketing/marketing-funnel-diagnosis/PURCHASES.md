# Reconcile web purchases

A dashboard, event capture, and paid-order ledger observe different stages.
Do not change campaign spend because a dashboard changed while the ledger did
not, or use the ledger alone to claim attribution recovered.

1. Write down the property/stream, purchase definition, order time zone,
   collection sources, reporting lag and consent scope. Start with authorized
   read-only evidence; keep immature periods or expected exclusions separate.
   Treat refunds as a separate event/amount, not as a second purchase. Compare
   value in the same currency and on the same tax/shipping basis. GA4 purchase
   value sums item price times quantity, excluding tax and shipping. An order
   charged 16.20 USD (15.00 item value + 1.20 tax) should report 15.00 as
   purchase value and 1.20 separately as tax.
2. From the paid-order ledger derive the intended transaction ID for each
   eligible order. If order numbers repeat across storefronts, namespace the
   IDs before collection, consistently across sources. Do not strip meaningful
   case or leading zeros or use email as the ID. Capture a limited set of
   controlled order-to-event examples with authorized test instrumentation.
3. Keep these cases separate: paid order with no matched event, malformed ID,
   one order emitted more than once, multiple different orders carrying the
   same ID, extra IDs not belonging to a scoped paid order, and conflicting
   payloads for an otherwise matching ID. A collision makes an ID-only join
   ambiguous; raw capture with known test receipts can distinguish it from a
   retry. An extra event might reflect a window, sandbox, or scope mismatch;
   don't call it fraud. If the event can't be linked independently, don't
   guess which order produced it. After a corroborated match, compare the
   captured currency and value against the normalized ledger fields as a
   separate check. Identical retries can all carry the wrong amount.
4. Compare the captured payload and processed result separately. Google's
   web gtag.js validation guide says a second ecommerce event with the
   same transaction ID is ignored even if its values changed. Do not assume a
   changed replay repairs the first payload. Google documents a same-event,
   same-property rule for Data Manager API plus other sources; do not
   generalize this to other transports, app-stream processing, or exports.
5. Fix only the measured instrumentation defect, subject to authorization.
   Verify new captures and matured processed data before deciding whether
   the business conversion rate changed. Do not replay production conversions
   just to make totals agree.

## Sources and validation

Reviewed December 4, 2026. Google’s [transaction ID guidance](https://support.google.com/analytics/answer/12313109)
covers nonempty, order-specific IDs and web deduplication.
[Validate ecommerce setup](https://developers.google.com/analytics/devguides/collection/ga4/validate-ecommerce)
describes repeat delivery not correcting changed values.
[GA4 purchase parameters](https://developers.google.com/analytics/devguides/collection/ga4/reference/events#purchase)
specifies what goes into purchase value.
[Web purchase diagnostics](https://support.google.com/analytics/answer/16729583)
documents missing/invalid IDs, reuse across user identifiers and source overlap.
[Data Manager API: send events](https://developers.google.com/data-manager/api/devguides/events/analytics/online/send-events)
documents the scope of its multi-source deduplication, not a universal
warehouse contract.

Run the synthetic fixture from the repository root:

```sh
python3 skills/marketing/marketing-funnel-diagnosis/reconcile_purchases.py
```

It models local capture arithmetic and joins, not GA4 processing. For
example, two eligible orders and two captures pass a row-count comparison
even when both captures are for the first order. The fixture keeps missing,
extra and conflicting evidence visible. It compares the already normalized
ledger value, not the total charged and not the provider’s reported revenue. Its controlled receipt key is already
known; a real capture without such a key needs independent corroboration.
No live analytics data, attribution, retention or revenue uplift was tested.

# Data checks and findings

The synthetic data contains 60 unique orders and 76 shipment records. Three shipments have missing receipt dates. Two orders have no shipment at all. These orders remain in the denominator. An undated receipt cannot establish delivery by the deadline.

## Hand check

Each supplier has 12 orders. Subtract the IDs in the second column to get the on-time count. Subtract the partially filled orders as well to get the OTIF count. All IDs below omit the PO prefix.

| Supplier | No dated receipt by deadline | Partial at deadline | On time | In full on time |
| --- | --- | --- | ---: | ---: |
| Arun Paper | 106 | 112 | 11 | 10 |
| Banyan Tools | None | 114, 115, 118, 124 | 12 | 8 |
| Cedar Packs | 125, 131, 136 | 129 | 9 | 8 |
| Delta Cables | 140, 144, 146, 148 | 141 | 8 | 7 |
| Elm Parts | 152, 153, 156, 158, 159 | 149, 154 | 7 | 5 |

PO101 arrived two days early. Both parts of PO103 arrived by the deadline. PO112 received only 20 of 40 units by 26 March. PO131 has an undated receipt and PO148 has none.

## Results

47 of 60 orders had an on-time receipt. Only 38 were complete on time. Arun Paper led with 10 complete orders. Banyan Tools and Cedar Packs tied with eight each, but the causes were different. Banyan had four partial orders while Cedar had three without a timely receipt. Review split shipments with Banyan and missing dates with Cedar before drawing conclusions about delays.

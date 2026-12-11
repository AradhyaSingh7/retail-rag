---
doc_id: manual-logistics-reverse-shipping
title: Operational Manual: Reverse Logistics and Customer Return Workflows
doc_type: logistics_manual
effective_date: 2018-03-01
synthetic: true
---

# Operational Manual: Reverse Logistics and Customer Return Workflows

## 1. Reverse Shipping Authorization and Return Label Generation

The reverse logistics framework facilitates the transit of returnable physical merchandise from customer residences back to merchant warehouses or centralized marketplace triage facilities. When a customer initiates an authorized return request through the buyer portal within the designated 30-day post-delivery window, the platform automated reverse logistics module verifies return eligibility against item category, sales classification, and payment records. 

Upon authorization, the system generates a standardized reverse postal authorization code (e-ticket de postagem reversa dos Correios) or an electronic transport docket for private freight forwarders. The reverse shipping authorization voucher carries a fixed validity lifespan of 10 calendar days from the date of generation. Customers are instructed to package the merchandise securely and present the authorized package alongside the issued e-ticket at any licensed Correios postal branch nationwide. 

If the customer fails to drop off the parcel within the 10-day authorization window, the reverse postage code expires automatically. Expired return authorizations cannot be systematically renewed for discretionary remorse returns; ticket renewal is permitted exclusively for active warranty defect investigations validated by customer service supervisors. For standard return-eligible orders valued under R$ 100.00, a standardized return restocking fee of R$ 15.00 is billed against the customer refund settlement. For orders valued at or above R$ 100.00, return reverse logistics freight is covered by the marketplace platform subsidy fund.

## 2. Inbound Reception, Weight Audit, and Physical Inspection Protocols

Upon physical arrival of reverse shipments at the designated sorting hub or seller intake depot, operational receiving personnel must complete an inbound verification audit within 48 business hours of receipt. Inbound processing follows a strict three-phase verification protocol designed to prevent transit fraud and unverified buyer claims.

First, intake staff verify external parcel integrity, confirming the original postal tracking barcode matches the active return authorization docket. Second, intake personnel perform an automated weight verification scan. The measured intake gross weight is compared against the dispatch gross weight recorded during original outward transit. If the measured return package weight deviates by more than 15% from the original dispatch weight, the parcel is flagged as a suspected fraudulent return and transferred to the physical security quarantine section for mandatory supervisor unboxing.

Third, the merchandise undergoes physical condition inspection. The verification inspector evaluates whether the item has been subjected to residential wear, consumer wash cycles, surface abrasion, mounting clamp installation, or deliberate cosmetic alteration. The inspector cross-examines the manufacturer serial number, IMEI code, or printed circuit board identifiers against the exact serial numbers registered on the Danfe tax receipt issued during initial dispatch. If serial identifiers match and the item satisfies restock criteria, the return is formally approved in the logistics warehouse management system (WMS).

## 3. Dispute Mediation: Empty Parcel and Fraud Resolution

In scenarios where a reverse logistics shipment arrives containing bricks, trash, scrap paper, counterfeit items, or broken unrelated personal belongings, receiving merchants must not reject parcel receipt from the courier. Merchants are required to accept custody, document the delivery, and immediately initiate an administrative seller mediation claim within 5 business days of parcel receipt.

To open an admissible mediation dispute, the merchant must submit comprehensive forensic documentation via the seller mediation dashboard, including:
- A continuous, unedited video recording showing package intake, tracking label clarity, box unsealing, and immediate physical extraction of foreign contents.
- Clear photographic close-ups of the external carrier shipping label, displaying the printed postal code, tracking code, and origin postal stamp.
- A scanned copy of the official postal receipt stub (comprovante de postagem reversa) indicating the recorded intake weight logged at the sending postal agency.
- A formal sworn declaration from the receiving warehouse inventory supervisor detailing the discovered discrepancy.

The platform disputes unit reviews submitted documentation within 3 business days. If the weight recorded at initial postal intake matches the anomalous inbound weight, the dispute is escalated against postal logistics partners for mail theft or parcel tampering. If the postal intake weight confirms that the parcel was under-weight upon drop-off by the buyer, the buyer's account is permanently suspended for mail fraud, and the merchant is granted 100% financial reimbursement from the marketplace carrier indemnity pool.

## 4. Heavy Freight Reverse Pickups and Specialized Transport

Merchandise exceeding 30 kg in physical gross weight, or items whose cumulative linear dimensions (height + width + length) exceed 200 cm—such as double-door refrigerators, assembled wardrobes, treadmills, and sectional sofas—cannot be processed through regular Correios reverse postal drop-offs. These oversized consignments require specialized curbside reverse freight collection managed by regional transportadoras.

Upon customer submission of an approved return request for heavy freight merchandise, the logistics engine assigns a specialized freight pickup docket within 3 business days. The assigned transportadora coordinates an on-site pickup appointment with the customer, offering a scheduled pickup window within 7 to 14 business days depending on regional geographic access. The freight driver is authorized to inspect exterior packaging at the residential doorstep. If the customer presents heavy merchandise without adequate protective cardboard packaging or protective bubble wrapping, the courier must decline pickup and instruct the customer to pack the merchandise properly.

Once collected, the driver provides the customer with a physical stamped collection manifesto (canhoto de coleta). The carrier maintains a long-haul return transit SLA of up to 20 business days to return oversized freight back to the seller's distribution warehouse. Merchant inspection windows for heavy freight are extended to 5 business days following delivery to allow for technical diagnostic testing of motors, compressors, and structural wood frames.

## 5. Salvage Inventory, Restocking Charges, and Scrap Liquidation

Merchandise returned due to minor cosmetic box damage or non-defective remorse that cannot be returned to original "A-Grade" retail status due to torn exterior packaging must be classified under secondary inventory streams. Merchants maintaining platform warehouse storage agreements can elect to direct returned items into three designated operational pathways:

1. **Restocking and Repackaging:** Items displaying zero operational defects and immaculate physical condition are repackaged using standardized brown cartons, relabeled with new marketplace internal SKU barcodes, and returned to active catalog stock under refurbished or open-box promotional listings.
2. **Merchant Return Repatriation:** Merchants may request bi-monthly bulk return shipments where all accrued returns held at central platform hubs are consolidated onto pallets and shipped back to the seller's primary corporate address. Freight charges for bulk repatriation are billed at a subsidized rate of R$ 3.80 per kilogram.
3. **Scrap and Material Recycling Liquidation:** If returned merchandise has sustained total functional destruction, or if repair costs exceed 60% of the manufacturer suggested retail price, the merchant can instruct the platform triage hub to discard the unit. Disposal follows Brazilian National Solid Waste Policy (Política Nacional de Resíduos Sólidos - Lei 12.305/2010), directing electronic circuit boards and hazardous plastics to licensed environmental recycling partners. Disposal processing fees are billed to the seller at a flat rate of R$ 12.00 per standard electrical appliance.
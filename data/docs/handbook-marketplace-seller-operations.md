---
doc_id: handbook-marketplace-seller-operations
title: Comprehensive Marketplace Seller Operations and Governance Handbook
doc_type: operational_handbook
effective_date: 2018-03-01
synthetic: true
---

# Comprehensive Marketplace Seller Operations and Governance Handbook

## 1. Merchant Account Onboarding and Verification

All merchant organizations operating within the marketplace ecosystem must successfully undergo rigorous identity validation and regulatory clearance prior to catalog indexing. Onboarding entities are required to furnish active corporate registration documentation under the Brazilian National Registry of Legal Entities (CNPJ), active State Registration (Inscrição Estadual) within their respective federative unit, and verified banking settlement credentials associated directly with the primary corporate CNPJ. Individual registrations (CPF-only merchant accounts) are strictly prohibited across all commercial retail categories.

The platform compliance desk conducts an initial documentary review within 5 business days following registration package submission. Approved merchant accounts are initialized under probationary Tier 1 status. During the initial 90-day probationary window, merchant shops are subject to an order volume cap of 50 fulfilled orders per calendar day. Once a merchant establishes consistent adherence to performance benchmarks—manifested by an Order Defect Rate (ODR) below 1.5% and on-time fulfillment rates exceeding 97.0% across at least 150 unique transactions—the account automatically transitions to unrestricted Tier 2 commercial status.

Failure to furnish valid electronic tax reporting keys, municipal licenses for hazardous or chemical catalog distribution (such as perfumery, cleaning supplies, and automotive lubricants), or documentation confirming authorized manufacturer distributorship leads to immediate onboarding rejection. Resubmissions following verification denial require a mandatory 30-calendar-day waiting period.

## 2. Catalog Standards and Tax Documentation (Danfe) Compliance

Marketplace listings must provide comprehensive, unambiguous product specifications that accurately convey physical attributes, compatibility, and origin. Merchants must ensure every catalog SKU includes standardized Brazilian metric measurements (centimeters for dimensions, kilograms for physical gross shipping weight), precise material breakdowns, and official regulatory homologation credentials where legally mandated, including INMETRO compliance certificates for children's toys and automotive components, or ANATEL process identifiers for telecommunications equipment.

Every outgoing dispatch must be legally supported by a valid electronic fiscal invoice (Nota Fiscal Eletrônica - NF-e). Merchants are obligated to generate and securely attach the simplified Danfe tax document (DANFE Simplificada) to the exterior of each transit package in a transparent, moisture-sealed adhesive envelope. Parcels presented at regional logistics transit hubs lacking physical Danfe envelopes are barred from cross-dock ingestion and held in administrative quarantine for up to 48 hours. If the merchant fails to issue a corrective digital tax key within this 48-hour SLA, the inventory is routed back to the merchant origin address at the merchant's sole expense.

Deliberate catalog discrepancies—including manipulating packaging dimensions to depress computed freight tariffs, listing unbranded replicas under authentic manufacturer trademark categories, or posting phantom stock feeds—incur immediate punitive financial deductions. The platform assesses a flat administrative correction fee of R$ 50.00 per miscategorized listing and reserves the legal authority to purge deceptive listings from index caching without prior warning.

## 3. Order Processing SLAs and Warehouse Dispatch Timelines

Operational excellence across consumer fulfillment relies on strict adherence to merchant handling windows. Upon receipt of confirmed payment notification from the marketplace payment processing gateway, merchants must pick, pack, and transition the order to carrier-ready status within a maximum handling lead time of 24 business hours. For partner merchants utilizing priority fulfillment corridors in Greater São Paulo and Metropolitan Rio de Janeiro, target handling intervals are calibrated to 12 business hours to facilitate same-day linehaul departures.

When an order is prepped and boxed, the merchant must generate the carrier dispatch manifest and barcode tracking label via the seller dashboard. The initial physical carrier acceptance scan (primeiro bip de postagem) must register within 48 business hours of initial order creation. Orders that show zero dispatch scans after 72 business hours are automatically flagged by platform monitoring systems. Unless the merchant has registered an active regional logistical exception waiver, unfulfilled orders reaching 96 business hours are systematically canceled by the marketplace engine, triggering a 100% customer refund and levying an unfulfilled order cancellation penalty of R$ 25.00 against the delinquent seller's balance.

Merchants encountering operational bottlenecks, supply shortages, or unexpected factory equipment shutdowns must immediately adjust available digital inventory counts. Inventory adjustments must propagate across platform APIs within 4 hours of discovery. If an unmanaged stockout results in a monthly seller cancellation rate exceeding 3.0% of total processed gross merchandise value, the seller's storefront is placed under administrative suspension for 10 business days.

## 4. Financial Settlements, Chargebacks, and Reserve Holds

Financial balances originating from confirmed customer transactions are disbursed bi-weekly according to the marketplace payout calendar. Standard merchant settlements occur on the 1st and 16th calendar days of each month, or the immediately succeeding business day if dates coincide with national bank holidays. Payout balances represent settled customer transaction values minus platform commission tariffs (ranging from 12% to 18% depending on merchandise category), reverse logistics deductions, and administrative service fees.

To insulate the platform against unresolved buyer warranty disputes and sudden merchant insolvency, all newly onboarded merchants maintain an automatic rolling reserve hold. The platform withholds 10% of gross transaction values for a rolling duration of 30 calendar days following customer delivery confirmation. For established merchants maintaining sustained Tier 2 status for over 180 consecutive days with an ODR below 1.0%, the rolling reserve requirement is reduced to 3% of gross volume.

Merchant accounts subject to credit card chargeback notifications must submit counter-evidence within 5 business days of electronic notification. Valid counter-evidence consists of the official signed carrier delivery receipt bearing the recipient's signature and national identification number (RG), the accompanying Danfe tax invoice, and customer messaging logs. If an unverified chargeback is awarded to the cardholder by the acquiring bank, the transaction amount and a R$ 20.00 chargeback handling fee are charged against the merchant's upcoming disbursement balance.

## 5. Performance Metrics and Account Suspension Thresholds

Platform monitoring engines continuously evaluate merchant performance across four core operational metrics:

- **Order Defect Rate (ODR):** Computed as the proportion of total orders receiving negative buyer ratings (1 or 2 stars), formal post-delivery defect dispute tickets, or administrative chargebacks over a rolling 60-day period. The maximum allowable ODR threshold is 2.0%.
- **Late Dispatch Rate (LDR):** The percentage of merchant dispatches where the first carrier ingestion scan occurred after the mandatory 48-hour SLA. LDR must remain strictly below 4.0%.
- **Pre-Fulfillment Cancellation Rate (CR):** The proportion of orders canceled by the seller or auto-canceled due to stockouts. CR must remain below 2.0%.
- **Customer Inquiry Response Time:** Merchants must respond to direct customer pre-sale or dispute inquiries within 24 business hours. Response rates below 90.0% trigger algorithmic penalties in search visibility.

Sellers breaching performance standards receive a Stage 1 Warning Notice requiring submission of a corrective action plan (Plano de Ação Corretiva - PAC) within 7 calendar days. Failure to formulate a workable PAC, or continuous underperformance persisting across two consecutive assessment cycles, elevates the account to Stage 2 Suspension, freezing payouts and delisting active catalog entries for 30 calendar days. Catastrophic infractions—such as documented sale of counterfeit merchandise, deliberate fraudulent empty-box dispatches, or persistent tax invoice evasion—result in permanent platform termination and forfeiture of pending settlement balances to the platform dispute escrow reserve.
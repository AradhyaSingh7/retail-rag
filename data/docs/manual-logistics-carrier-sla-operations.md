---
doc_id: manual-logistics-carrier-sla-operations
title: Logistics Operations Manual: Carrier Service Level Agreements and Transit Audits
doc_type: logistics_manual
effective_date: 2018-03-01
synthetic: true
---

# Logistics Operations Manual: Carrier Service Level Agreements and Transit Audits

## 1. Integrated Carrier Network Architecture and Routing Protocols

Platform logistics connects third-party merchants to customers using an integrated multimodal transport network. Carrier allocation is determined by an automated dynamic routing engine at checkout, evaluating package physical weight, cubic dimensions, regional origin/destination postal codes, and active carrier transit SLAs. The network incorporates three primary carrier groups:

1. **National Postal Service (Correios):** Standard logistics provider for small and medium parcels (Tier 1 and Tier 2, up to 10 kg) servicing all domestic Brazilian postal codes. Correios handles both PAC (economic standard delivery) and SEDEX (express priority delivery).
2. **Regional Commercial Freight Forwarders (Transportadoras):** Specialized commercial road hauliers contracted to service high-volume freight lanes between the South, Southeast, and Midwest. These carriers manage pallets, heavy parcels (over 30 kg), and oversized freight.
3. **Same-Day Local Couriers (Entrega Expressa Urbana):** Metropolitan motorcycle and van couriers operating within Greater São Paulo and Rio de Janeiro capital limits, providing same-day or next-business-day delivery for eligible local orders placed before 12:00 PM.

Carriers must maintain electronic EDI integrations with the platform logistics message broker, transmitting tracking scans (NOTFIS, OCOREN, CONEMB standards) within a maximum latency of 2 hours from physical occurrence.

## 2. Ingestion SLAs, First-Scan Rules, and Transit Performance Benchmarks

Carrier operational performance is benchmarked against strict contractual service level agreements (SLAs). Key carrier performance metrics include:
- **Intake Scan SLA (Primeiro Bip de Coleta):** For scheduled warehouse pickups, carriers must perform the initial physical package barcode scan within 24 hours of merchant manifest generation. For drop-offs at carrier agencies, the scan must register at the time of intake.
- **Linehaul Inter-Hub Transit SLA:** Long-haul highway transit between primary regional hubs must meet target transfer windows:
  - São Paulo Hub (Cajamar) to Rio de Janeiro Hub: Maximum 24 hours.
  - São Paulo Hub to Curitiba Hub: Maximum 36 hours.
  - São Paulo Hub to Salvador Hub: Maximum 72 hours.
  - São Paulo Hub to Recife Hub: Maximum 96 hours.
  - São Paulo Hub to Belém Hub: Maximum 120 hours.

Carriers must maintain an overall on-time delivery rate (OTD) of at least 95.0% across all assigned lanes. Monthly OTD performance below 92.0% triggers financial penalties under carrier master agreements, with the platform withholding 5.0% of monthly freight disbursement billings. Continued failure to meet targets across two consecutive months leads to route volume reduction on affected corridors.

## 3. Delivery Attempt Protocols and Consignee Absence Workflows

Carriers must follow standardized procedures for consignee absence or restricted access:
- **Attempt Protocols:** Commercial transportadoras and Correios must perform up to three distinct delivery attempts on separate business days before initiating return transit.
- **Address Notices:** Following a failed delivery attempt due to recipient absence, the courier must leave a physical or electronic notification notice (Aviso de Tentativa de Entrega) detailing the attempt timestamp and scheduled re-attempt date.
- **Agency Redirection:** Following three unsuccessful delivery attempts, parcels handled by Correios are transferred to the nearest postal distribution branch (Agência de Correios Comunitária) for pickup within 7 calendar days. If the customer does not collect the parcel within this 7-day period, reverse transit back to the merchant triggers automatically.
- **Proof of Delivery (POD):** Upon delivery completion, couriers must collect a signed physical delivery receipt (canhoto assinado) or capture an electronic proof of delivery (e-POD) containing the recipient's legible signature, printed full name, and national ID number (RG/CPF).

Parcels confirmed as delivered without a verifiable signature stub or e-POD are considered unverified deliveries. If the buyer reports non-receipt on an unverified delivery, the carrier must provide verified signed documentation within 3 business days; otherwise, the full merchandise value and freight costs are debited against carrier insurance settlement balances.

## 4. Lost Cargo, Theft Escalations, and Postal Restitution Procedures

When parcels encounter transit anomalies, tracking interruptions, or cargo loss incidents, logistics operations enforces formal investigation protocols:
- **Tracking Interruption Thresholds:** A shipment is flagged for automated investigation if no intermediate tracking events register for 7 business days on Southeastern corridors or 10 business days on Northern/Northeastern corridors.
- **Lost Cargo Protocol (Processo de Extravio):** Logistics operations opens a carrier investigation docket. The carrier is granted 3 business days to confirm parcel status or provide a location update. If the carrier fails to confirm parcel location within 3 business days, the parcel is declared officially lost (Objeto Extraviado).
- **Insurance Indemnification:** Declared-value insurance is mandatory across all marketplace consignments. For verified lost cargo or documented highway theft, the carrier must reimburse 100% of the invoice declared merchandise value (Valor Declarado na Danfe) plus baseline freight charges within 30 calendar days of loss confirmation.

Platform systems automatically trigger customer compensation (replacement order dispatch or 100% refund) immediately upon carrier loss confirmation, without requiring customers to wait for carrier insurance indemnification payouts.

## 5. Dangerous Goods, Fragile Handling, and Hazardous Packaging Standards

To ensure transport safety and comply with National Land Transport Agency regulations (ANTT - Resolução nº 5.848/2019), carriers enforce packaging restrictions for hazardous and fragile goods:
- **Liquids and Cosmetics:** Fragrances, lotions, and liquid chemicals must ship in primary containers with leak-proof cap seals, wrapped in at least 20 mm bubble wrap cushioning, and packed inside sturdy corrugated shipping boxes. Total liquid volume per parcel must not exceed 2.0 liters for postal transit.
- **Lithium Batteries and Cellular Handsets:** Mobile devices, power banks, and electronics containing lithium-ion batteries must comply with UN 3481 transport standards. Equipment must be powered off, packaged to prevent short-circuits, and bear external UN lithium battery handling warning labels.
- **Fragile Glassware and Ceramics:** Cookware, lighting fixtures, and mirrors require double-walled corrugated outer packaging and minimum 50 mm corner edge protectors. Packages containing glass must bear "Frágil" handling labels on at least two opposing carton faces.

Carriers are authorized to refuse intake of parcels exhibiting leaks, chemical odors, inadequate structural cushioning, or damaged outer cartons. If a leaking parcel causes transit damage to neighboring shipments during linehaul transit, the originating merchant assumes 100% financial liability for all damaged parcels.
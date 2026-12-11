---
doc_id: playbook-customer-service-escalations
title: Customer Service Operations Playbook and Dispute Escalation Matrix
doc_type: service_playbook
effective_date: 2018-03-01
synthetic: true
---

# Customer Service Operations Playbook and Dispute Escalation Matrix

## 1. Tier 1 Support Guidelines and Initial Triage SLAs

Frontline customer service representatives (Tier 1 Support) serve as the primary contact point for buyers navigating purchase inquiries, delivery status questions, and initial dispute notifications. Support interactions are managed via asynchronous support tickets and real-time portal chat. Tier 1 representatives are bound by strict operational service level agreements: initial customer ticket responses must occur within 2 business hours during operating shifts (Monday through Saturday, 08:00 to 20:00 Brasília time), with an overall first-contact resolution (FCR) target of 70%.

Tier 1 agents handle standard transactional inquiries governed by explicit operational protocols:
- **Order Modification:** Agents must inform buyers that active delivery addresses and Danfe invoice recipient data cannot be altered after payment authorization. If an inquiry is received within the 2-hour automated pre-dispatch window, agents instruct the buyer to initiate self-service order cancellation directly via the user portal.
- **Delivery Inquiries:** For orders in standard transit, agents confirm expected carrier delivery dates. Agents must not open courier investigation tickets unless transit tracking shows zero intermediate updates for more than 7 business days in Southeastern corridors or 10 business days in Northern/Northeastern corridors.
- **Return Requests:** Agents guide buyers through the automated return authorization dashboard, confirming whether the purchased item is standard-priced or classified as final-sale clearance merchandise under the 2018 guidelines.

Tier 1 representatives possess financial settlement authority allowing direct issuance of goodwill customer appeasement vouchers up to a maximum limit of R$ 25.00 for minor shipping delays exceeding 5 business days past the scheduled arrival SLA. Any financial concession exceeding R$ 25.00, or cases involving claims of transit property damage, requires procedural escalation to Tier 2 Operations.

## 2. Escalation Tier 2: Carrier Investigations and Lost Transit Protocol

When a parcel remains stalled in transit without intermediate carrier scans beyond allowable operational margins, or when a shipment is marked "Entregue" (Delivered) by the carrier but disputed by the buyer, the issue is escalated to Tier 2 Logistics Operations. Tier 2 specialists manage formal communication channels with partner shipping services and carrier accounts.

Upon receipt of an "Order Not Received" escalation, Tier 2 specialists initiate a formal carrier investigation docket (Protocolo de Averiguação de Extravio). The carrier is granted an SLA of 3 business days to retrieve and supply the digital image of the signed delivery receipt stub (canhoto assinado), verifying the recipient's legible signature, documented full name, and national identity card number (RG). 

If the carrier produces a verified signature matching the customer or an authorized building concierge (porteiro), the claim is closed with documented delivery confirmation. The specialist transmits the signed receipt image to the customer and guides them through building reception protocols. 

Conversely, if the carrier admits parcel loss, fails to produce the signed stub within 3 business days, or confirms delivery to an incorrect postal address, the parcel is officially reclassified as lost transit (objeto extraviado). Tier 2 specialists immediately authorize customer remediation, allowing the customer to choose between an immediate priority replacement dispatch or a 100% full refund encompassing merchandise and outward freight costs. The platform billing module simultaneously assesses a carrier insurance debit to recover transaction costs from the logistics carrier.

## 3. Escalation Tier 3: High-Value Claims, Bodily Injury, and Legal Threats

Tier 3 escalations encompass catastrophic operational incidents, consumer protection notifications filed via external public portals (such as Procon or Consumidor.gov.br), formal legal notices (Processos Judiciais via Juizado Especial Cível), and product safety defects involving bodily injury or property damage. These escalations are managed exclusively by Senior Resolution Specialists collaborating with Platform Legal Compliance.

Any customer interaction involving explicit mentions of formal legal counsel, regulatory agency complaint filings, or electrical/chemical product safety incidents (such as exploding battery packs, electrical house fires, or severe dermatological reactions to cosmetic items) must be transferred to Tier 3 within 1 business hour. Direct communication between frontline representatives and the customer is frozen, and all ticket commentary is restricted to internal confidential logs.

The Tier 3 Resolution Specialist conducts an end-to-end incident audit, reviewing catalog listing disclosures, seller ANVISA/INMETRO safety certificates, Danfe invoicing authenticity, and carrier transit logs. For external Procon regulatory complaints, the team operates under a strict statutory administrative deadline of 10 calendar days to furnish formal legal contestations or approved settlement proposals. Tier 3 specialists have discretionary settlement authority up to R$ 2,500.00 to resolve complex legal disputes and authorize direct bank wire indemnifications.

## 4. Goodwill Appeasements, Wallet Reimbursements, and Refund Processing

When customer friction arises from systemic platform failures—such as platform gateway outages, seller inventory inaccuracies, or widespread sorting center strikes—operational specialists are empowered to apply compensatory goodwill solutions to preserve platform loyalty. Goodwill resolutions must follow structured compensation matrices:

| Incident Category | Severity Threshold | Authorized Remediation | Approval SLA |
| :--- | :--- | :--- | :--- |
| **Outward Delivery Delay** | 5 to 9 business days late | R$ 15.00 platform credit voucher | Tier 1 (Immediate) |
| **Severe Delivery Delay** | > 10 business days late | R$ 35.00 platform credit voucher | Tier 2 (24 Hours) |
| **Seller Stockout Cancellation** | Unilateral seller cancel | 10% discount coupon (capped at R$ 50) | Tier 1 (Immediate) |
| **Damaged Transit / Incomplete** | Broken cosmetic component | Partial refund up to 30% of SKU value | Tier 2 (24 Hours) |
| **Major Defect / Safety Flaw** | Critical device failure | 100% refund + R$ 100.00 goodwill voucher | Tier 3 (48 Hours) |

Approved monetary refunds are routed to the platform financial settlement pipeline. For purchases executed via Boleto Bancário, the customer receives an encrypted digital form to input valid personal bank account details (matching the order CPF). Financial transfers to customer bank accounts are executed via TED/DOC within 5 business days of banking details validation. For credit card transactions, charge reversal requests are transmitted to card acquiring networks within 2 business days; posting across customer monthly card statements remains subject to card issuing bank cycles (typically 1 to 2 subsequent billing cycles).

## 5. Fraud Prevention and Abuse Mitigation Protocols

Customer service agents represent the final line of defense against serial return fraud, buyer chargeback abuse, and organized wardrobing schemes. The customer resolution portal integrates automated fraud detection markers, flagging user accounts that present abnormal behavioral profiles.

Accounts exhibiting any of the following patterns are systematically tagged for administrative review:
- Claiming non-receipt on more than 20% of total lifetime platform orders.
- Submitting damaged transit claims on more than 3 consecutive purchases.
- Initiating return requests where returned merchandise weights consistently trigger the >15% discrepancy threshold during warehouse intake.
- Maintaining a return-to-order ratio exceeding 35% across a 90-day shopping period.

When a flagged user submits a new dispute, standard automated refund pathways are suspended. The ticket requires mandatory Tier 2 inspection. The customer must submit unboxing video footage and present a notarized statement of non-receipt. If investigations confirm deliberate fraud or serial bad-faith return abuse, the platform trust and safety division enacts immediate account termination, cancels open pending orders, and records the associated CPF and delivery address within the platform risk prevention blacklist.
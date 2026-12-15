# Tasklane Support Policy Handbook

_Synthetic policies for a fictional product. Generated from facts.json (policy-gen-v3)._


## 1.1 Plans and pricing overview

### Rule Definition

Tasklane offers four distinct subscription tiers to accommodate varying customer needs: Starter, Team, Business, and Enterprise. Support agents must understand the structural components of each tier to accurately guide customers through billing inquiries, plan comparisons, and subscription modifications. 

The baseline pricing schedule for our tiers is structured on a per-user, per-month basis:
- **Starter plan:** EUR 9 per user per month.
- **Team plan:** EUR 19 per user per month.
- **Business plan:** EUR 39 per user per month.
- **Enterprise plan:** Custom pricing agreed upon in a written contract.

All subscriptions operate on either a monthly or annual billing cycle. Choosing annual billing provides a 20% discount compared to monthly billing rates. It is a mandatory financial and compliance rule that all prices listed above and quoted by support agents exclude Value Added Tax (VAT). VAT is calculated and applied at checkout based on the customer’s geographic location and business tax status. Support agents must never quote tax-inclusive totals unless explicitly calculating the final invoice summary using the automated billing system's tax engine.

---

### Policy Reasoning

A clear, transparent, and strictly enforced pricing policy prevents revenue leakage, ensures tax compliance, and maintains trust with our customer base. Because Tasklane operates across multiple international jurisdictions, quoting prices exclusive of VAT is a legal necessity to ensure proper local tax collection. 

Furthermore, offering a 20% discount for annual commitments incentivizes long-term retention while balancing upfront cash flow for the company. By standardizing these tiers and strictly adhering to the authorized pricing metrics, support agents protect company margins and prevent unauthorized discounting or pricing confusion in customer communications.

---

### Step-by-Step Procedure for Support Agents

When handling a customer inquiry regarding plans and pricing, agents must follow this structured procedure:

1. **Verify Customer Account Details:** Access the internal admin dashboard and locate the customer’s account using their registered email address. Review their current subscription tier, billing frequency, and seat count.
2. **Identify the Customer's Goal:** Determine whether the customer is asking for a general overview, inquiring about an upgrade or downgrade, or questioning a line item on their invoice.
3. **Reference the Official Pricing Matrix:** Ensure all quotes match the authorized figures: Starter at EUR 9 per user per month, Team at EUR 19 per user per month, Business at EUR 39 per user per month, and custom Enterprise pricing via written contract.
4. **Apply Billing Cadence Rules:** If the customer asks about annual billing, explicitly explain that opting for the annual cycle grants a 20% discount compared to the monthly billing rate.
5. **Address Tax Compliance:** Remind the customer that all stated figures exclude VAT. Direct them to their billing settings page where their local tax rate will be dynamically calculated and added at checkout.
6. **Execute or Direct:** If the customer wishes to change plans, guide them through the self-service billing portal within Tasklane settings. For Enterprise inquiries, gather their requirements and escalate the ticket to the account management team.
7. **Document the Interaction:** Leave a detailed internal note in the support ticketing system summarizing the pricing options provided to the customer.

---

### Typical Customer Situations and Edge Cases

#### Situation A: The customer asks for a breakdown of all available plans.
*Context:* A prospective or existing user wants a side-by-side comparison of costs before deciding whether to upgrade.
*Resolution:* The agent outlines the four plans clearly, highlighting the exact per-user monthly costs and the impact of the annual billing discount. The agent ensures the exclusion of VAT is stated upfront.

#### Situation B: Inquiries regarding the Enterprise plan.
*Context:* A large organization with complex procurement needs asks for a rate card for the Enterprise tier.
*Resolution:* The agent explains that Enterprise pricing is custom and requires a formal, written contract. The agent collects the organization's projected user count and specific requirements, then routes the lead to the sales or account management team. Do not attempt to estimate or quote a placeholder price for Enterprise accounts.

#### Situation C: Calculating the annual billing discount.
*Context:* A customer wants to know how the 20% discount applies to their Team plan subscription of multiple users.
*Resolution:* The agent explains that the annual billing cycle reduces the standard monthly rate by 20%. The agent should explain the percentage mechanism clearly without inventing external mathematical formulas or unauthorized promotional rates.

#### Situation D: Questions regarding VAT on invoices.
*Context:* A customer notices that the final invoice total is higher than the base tier price and believes they have been overcharged.
*Resolution:* The agent validates that the base price matches the tier rate (e.g., EUR 39 per user per month for Business) and calmly explains that all published prices exclude VAT. The agent reviews the customer's billing address to confirm that local VAT was correctly applied to the subtotal.

---

### Example Phrasing for Support Agents

**Explaining standard tier pricing and the annual discount:**
> "Thank you for reaching out about Tasklane's pricing structure. We offer four tiers to suit your needs: our Starter plan is EUR 9 per user per month, our Team plan is EUR 19 per user per month, and our Business plan is EUR 39 per user per month. If you choose to pay on an annual billing cycle, you will receive a 20% discount compared to our monthly billing rate. Please note that all of these prices exclude VAT, which is calculated at checkout based on your location."

**Handling an Enterprise plan inquiry:**
> "Our Enterprise plan is designed for organizations requiring tailored agreements and custom integrations. Because of this, Enterprise plan pricing is custom and agreed upon in a written contract. I would be happy to connect you with our account management team to discuss a custom proposal tailored to your organization's specific scale."

**Clarifying VAT on invoices:**
> "I understand you are checking the total on your recent invoice. Our listed rates—such as EUR 19 per user per month for the Team plan—exclude VAT. The additional amount you see on your final invoice represents the applicable VAT required for your region, which is automatically added at checkout."


## 1.2 Free trial

### Rule and Policy Overview

The Tasklane free trial policy is designed to give prospective customers unhindered access to our platform’s advanced capabilities, empowering them to evaluate the software thoroughly before committing financial resources. 

Under this policy, new workspaces get a 14-day free trial of the Business plan. This trial period automatically commences the moment a new workspace is provisioned within the Tasklane ecosystem. To lower the barrier to entry and respect user privacy, no payment method is required to start a trial. Users are never subjected to automatic credit card charges upon the expiration of their evaluation period, eliminating unexpected billing events and trust friction.

To accommodate complex evaluation cycles, internal stakeholders reviewing software, or unexpected delays during proof-of-concept testing, a trial can be extended once by 7 days on request to support. This extension must be handled manually by support personnel according to the verification procedures detailed below.

At the end of the trial the workspace moves to the free read-only mode unless a paid plan is chosen. In read-only mode, users retain full visibility into their historical boards, tasks, and documentation, but creation, modification, deletion, and collaboration actions are suspended until an active subscription is applied.

---

### Reasoning

Providing a 14-day evaluation of the Business plan allows teams to test Tasklane's premium collaboration and automation features under real-world operating conditions. Requiring no upfront payment method drastically increases initial conversion rates and reassures prospective clients that Tasklane operates with transparency and integrity. 

By utilizing a read-only state rather than an immediate data wipe or account deletion at the end of the trial, we protect user work product and maintain a clear pathway for conversion. Users who need extra time to secure budget approval or complete technical reviews can rely on the single 7-day extension, balancing flexibility with strict policy governance to prevent indefinite free usage of enterprise-grade features.

---

### Step-by-Step Procedure for Support Agents

When interacting with workspace administrators regarding trial inquiries, extensions, or expiration states, support agents must execute the following protocol precisely:

1. **Verify Workspace Status:**
   * Locate the customer workspace in the internal administration panel using the administrator's email address or workspace UUID.
   * Confirm the current status of the workspace, checking the exact number of days remaining on the active trial or confirming if the trial has already expired.

2. **Handling Trial Inquiries and Extension Requests:**
   * If a user requests more time to evaluate the platform, check the internal workspace logs to determine if a trial extension has already been granted.
   * **Condition A (No prior extension):** If the workspace has never received an extension, you are authorized to apply a single 7-day extension to the trial period via the administrative toolset.
   * **Condition B (Prior extension exists):** If the workspace has already received a 7-day extension, politely decline any further trial extensions. Explain that company policy permits only one extension per workspace and guide the user toward selecting a paid plan or transitioning to the free read-only mode.

3. **Explaining Read-Only Mode and Plan Selection:**
   * If a trial has concluded without a paid plan selection, inform the user that their workspace has transitioned to the free read-only mode.
   * Assure the user that their data is secure and intact.
   * Instruct the administrator on how to navigate to the billing settings within Tasklane to select a paid plan and restore full write access to the workspace.

---

### Typical Customer Situations and Edge Cases

#### Situation 1: The "No Credit Card Required" Inquiry
A prospective user contacts support expressing concern that they will be automatically billed after signing up because they were not prompted for a credit card.
* **Resolution:** Agents should reassure the customer that Tasklane never requires a payment method to start a trial. Explain that no financial details are held on file, meaning zero risk of accidental charges. Emphasize that when the trial concludes, the workspace simply moves to the free read-only mode unless a paid plan is chosen.

#### Situation 2: Requesting Multiple Trial Extensions
An administrator asks for a second or third trial extension because their internal procurement department is slow to approve the software purchase.
* **Resolution:** Agents must enforce the single-extension rule. Even if procurement delays are ongoing, policy dictates that a trial can be extended only once by 7 days on request to support. Agents should empathize with the administrative delay, grant the single extension if not already used, and offer to provide formal documentation or security overviews to help accelerate the customer's internal purchasing process.

#### Situation 3: Panic Over Read-Only Transition
An administrator panics because their workspace suddenly restricted editing capabilities, fearing their data was deleted.
* **Resolution:** Agents must immediately de-escalate the situation. Confirm that no data loss has occurred. Clarify that at the end of the trial the workspace moves to the free read-only mode unless a paid plan is chosen. Guide them step-by-step to the billing portal to complete their subscription purchase, which instantly restores full interactive access.

---

### Example Phrasing for Support Agents

#### Granting a Trial Extension (First Time Request)
> "Hello [Customer Name],
> 
> I understand your team needs a bit more time to finalize your evaluation of Tasklane's Business plan features. I am happy to help. 
> 
> Under our support guidelines, a trial can be extended once by 7 days on request to support. I have successfully applied this single 7-day extension to your workspace. Your trial is now active for the extended duration. 
> 
> Please note that no payment method is required to keep testing the platform during this period. Whenever you are ready to secure your workspace for the long term, you can select a paid plan from your billing settings. Let me know if you need assistance with any feature evaluations!"

#### Denying a Second Trial Extension
> "Hi [Customer Name],
> 
> Thank you for reaching out. I see that your workspace has already utilized its one-time trial extension. Per our company policy, a trial can be extended once by 7 days on request to support, and additional extensions cannot be applied.
> 
> Because your initial trial and extension have now concluded, your workspace moves to the free read-only mode unless a paid plan is chosen. Rest assured, all of your boards and tasks remain completely safe and visible. 
> 
> To restore full editing and collaboration capabilities right away, please navigate to your workspace billing settings and choose your preferred paid plan. Please let me know if you have any questions about our pricing tiers."

#### Explaining Read-Only Mode Post-Trial
> "Hello [Customer Name],
> 
> Thanks for contacting Tasklane support. I can confirm that your workspace trial has ended, and as a result, the workspace moves to the free read-only mode unless a paid plan is chosen.
> 
> This means your data is fully preserved and you can view all your existing boards and projects, but making edits or creating new items is currently paused. Because no payment method was required to start your trial, no charges have been made to you.
> 
> If you would like to resume full access to all features, simply log in as an administrator, head over to the billing section, and select a paid plan. Please let me know if you need any guidance getting that set up!"


## 1.3 Seats and user management for billing

### Rule Explanation
Tasklane operates on a per-user billing architecture where financial charges are tied directly to active user seats within an organization’s account. This model ensures that organizations pay strictly for the administrative and collaborative capacity they utilize. 

Billing is calculated per active user (seat). When administrators alter their organization's seat count during an active billing cycle, specific financial and structural adjustments occur. If seats are added mid-cycle, the system charges for those new seats on a pro-rata basis, accounting precisely for the remaining days of the current billing period. Conversely, if seats are removed mid-cycle, no financial refunds or credits are issued. Instead, the reduction is logged, and the lower seat count applies starting from the next billing period. 

To support collaborative workflows without inflating subscription costs, Tasklane includes provisions for guest access. Guest users with view-only access are entirely free. Organizations may maintain up to 10 guests per paid seat without incurring additional charges.

### Policy Reasoning
This policy balances financial predictability for Tasklane with administrative flexibility for our customers. Pro-rata charging for added seats allows organizations to scale their workforce instantly as business needs demand, without waiting for a billing cycle to reset, while ensuring Tasklane is fairly compensated for active resources. 

The non-refundable nature of mid-cycle seat removals prevents complex retroactive accounting, ledger adjustments, and credit-management overhead, while guaranteeing that customers retain full access to the seats they have already paid for until the current billing period concludes. Finally, the generous guest-to-paid-seat ratio acknowledges that modern projects require extensive stakeholder visibility without requiring every reviewing participant to hold a full paid seat.

### Step-by-Step Procedure for Support Agents
When handling inquiries regarding seats, user additions, removals, or guest allowances, support agents must adhere to the following workflow:

1. **Verify Account Context:** Authenticate the user and open their organization profile in the internal billing dashboard to inspect the current seat count, active user roster, and billing renewal date.
2. **Identify the Customer's Request:** Determine whether the customer is adding seats, removing seats, inquiring about mid-cycle charges, or asking about guest user allowances.
3. **Address Seat Additions:** If the customer has added or wishes to add seats mid-cycle, inform them that billing is per active user (seat), and explain that seats added mid-cycle are charged pro rata for the remaining days of the billing period.
4. **Address Seat Removals:** If the customer has removed or wishes to remove seats mid-cycle, clarify that seats removed mid-cycle are not refunded. Confirm that the lower seat count applies from the next billing period, and assure them that the removed users retain access until that cycle ends.
5. **Address Guest User Limits:** If the customer asks about collaborative viewers, explain that guest users with view-only access are free. Verify their paid seat count and calculate their eligible guest limit by multiplying their paid seats by 10 to confirm they are within policy limits.
6. **Document and Resolve:** Log the interaction in the customer support ticket, summarizing the billing explanations provided, and close the ticket if no further backend adjustments are required.

### Typical Customer Situations and Edge Cases

#### Situation A: Pro-Rata Confusion Upon Adding Seats
*Customer Scenario:* A customer adds three new team members halfway through their monthly billing cycle and notices an immediate, smaller charge on their account. They contact support believing they have been overcharged for a full month.
*Agent Handling:* Acknowledge the user's confusion politely. Explain that billing is per active user (seat), and clarify that because the seats were added mid-cycle, they were charged pro rata for the remaining days of the billing period. Reassure them that the next full invoice will reflect the new total seat count for a full cycle.

#### Situation B: Expecting a Refund for Removed Seats
*Customer Scenario:* An organization terminates two employees and removes their seats from Tasklane two days after a new billing period begins. They request a partial refund for the remaining days of the month.
*Agent Handling:* Empathetically decline the refund request while citing policy. Explain clearly that seats removed mid-cycle are not refunded, but assure the customer that the lower seat count applies from the next billing period, meaning they will not be billed for those two seats when the cycle renews.

#### Situation C: Exceeding the Guest Limit Ratio
*Customer Scenario:* A customer with five paid seats attempts to add 60 view-only guest users to their account and asks why they are being prompted to purchase additional paid seats.
*Agent Handling:* Explain that guest users with view-only access are free, up to 10 guests per paid seat. Calculate their current limit (5 paid seats $\times$ 10 = 50 allowed free guests) and explain that adding 60 guests exceeds their current structural allowance of 50. Advise them that they can either reduce their guest count to fit within the limit or purchase additional paid seats to unlock more guest capacity.

### Example Phrasing for Agents

* Explaining mid-active billing additions:
  > "Because billing is per active user (seat) in Tasklane, when you add new seats mid-cycle, those additions are charged pro rata for the remaining days of your current billing period. This ensures you only pay for the exact time those team members had access during this cycle."

* Explaining mid-cycle removals and lack of refunds:
  > "I understand you recently removed seats from your account. Please note that seats removed mid-cycle are not refunded; however, the lower seat count will automatically apply from your next billing period so that you will not be charged for them moving forward."

* Explaining guest user policies:
  > "Guest users with view-only access are completely free of charge, up to a limit of 10 guests per paid seat in your organization. This allows you to share your workspace widely with stakeholders without needing to purchase a full seat for every viewer."


## 1.4 Plan upgrades and downgrades

This section defines the internal support policies, operational workflows, and customer communication guidelines for handling subscription tier modifications within Tasklane. As our customers scale their operations or adjust their toolsets, maintaining precise financial and functional continuity is critical. Support agents must execute these procedures with accuracy, empathy, and adherence to the structured rules outlined below.

### 1. Subscription Modification Rules

All plan changes requested by customers must align strictly with Tasklane’s core platform capabilities and billing architecture. Agents are strictly prohibited from making manual exceptions to these operational parameters.

#### 1.1 Upgrades
When a customer transitions from a lower tier to a higher tier, the upgrade takes effect immediately. The platform automatically recalculates the subscription cost for the remainder of the billing cycle, and the price difference is charged pro rata to the customer's payment method on file. The customer gains instant access to all features, limits, and collaboration tools associated with the new plan without disruption to their workspace.

#### 1.2 Downgrades
When a customer transitions from a higher tier to a lower tier, the downgrade takes effect at the start of the next billing period. The customer retains full access to their current plan's features and limits until the conclusion of the active billing cycle. 

#### 1.3 Mid-Term Annual Downgrades
If a customer downgrades an annual plan mid-term, the billing engine calculates the unused difference of the annual subscription value. This remaining balance is converted into account credit within the Tasklane billing system, rather than being issued as a cash refund. This credit is automatically applied toward future invoices, renewals, or subscription modifications on the account.

#### 1.4 Feature Access Post-Downgrade
When a downgrade officially takes effect at the start of the next billing period, any features, integrations, or workspace capacities that are unavailable on the lower plan do not vanish immediately, nor are they deleted. Instead, they become read-only. Users retain the ability to view, export, and reference historical data associated with those features, but they cannot create new instances, edit restricted configurations, or utilize active automation rules tied exclusively to the higher tier.

---

### 2. Operational Procedures for Support Agents

When a customer contacts the support desk requesting a change to their subscription tier, agents must execute the following step-by-step workflow to ensure proper handling and transparent communication.

#### Step 1: Verify Account Identity and Permissions
1. Confirm the identity of the user requesting the change. The requester must be listed as the Account Owner or an active Billing Administrator within the Tasklane workspace settings.
2. Access the internal administrative dashboard and locate the customer’s organization profile.
3. Review the current subscription status, billing cycle (monthly or annual), and current payment method validity.

#### Step 2: Determine Modification Type and Explain Terms
1. **For Upgrades:** Inform the customer that upgrades take effect immediately. Clearly state that the price difference will be charged pro rata for the remainder of the current billing cycle so there are no unexpected charges.
2. **For Downgrades:** Inform the customer that downgrades take effect at the start of the next billing period. Ensure they understand that they will continue to enjoy their current feature set until that date.
3. **For Mid-Term Annual Downgrades:** Explicitly notify the customer that downgrading an annual plan mid-term converts the unused difference into account credit, rather than cash. Confirm that this credit will remain on their account to offset future billing cycles.
4. **For Feature Transitions:** Remind the customer that features unavailable on the lower plan will become read-only once the downgrade takes effect. Advise them to export any necessary data or adjust their workflows prior to the effective date.

#### Step 3: Execute the Modification in the Admin Tool
1. Navigate to the billing management module within the user profile.
2. Select the requested target plan.
3. Confirm the preview screen reflects the correct behavior (immediate pro-rata charge for upgrades; scheduled shift at the next billing period for downgrades).
4. Save the configuration and generate an automated confirmation receipt for the customer's records.

#### Step 4: Document the Interaction
1. Log a detailed internal note in the support ticketing system summarizing the customer's request, the plan tiers involved, and the specific disclosures made regarding pro-rata charges, credit conversion, or read-only feature states.

---

### 3. Customer Situations and Edge Cases

Support agents frequently encounter complex scenarios involving subscription modifications. The following guidelines dictate how to handle typical edge cases while maintaining compliance with Tasklane policy.

#### Scenario A: The Customer Requests a Cash Refund for an Annual Downgrade
* **Context:** A customer on an annual plan downgraded mid-term expects a direct refund to their credit card or bank account for the remaining months.
* **Resolution:** Politely decline the cash refund request by referencing company policy. Explain that downgrading an annual plan mid-term converts the unused difference into account credit, not cash. Reassure the customer that this credit remains securely attached to their workspace and will automatically apply to future invoices.

#### Scenario B: Confusion Over Immediate vs. Delayed Plan Implementation
* **Context:** A customer downgrades their plan mid-month and contacts support because they still see and can use the higher-tier features. They worry they are still being billed incorrectly.
* **Resolution:** Clarify that downgrades take effect at the start of the next billing period. Explain that they are currently utilizing the remaining time on their paid billing cycle. Reiterate that once the next billing period begins, their plan will transition, and features unavailable on the lower plan will become read-only.

#### Scenario C: Managing Workspace Workflows Prior to Read-Only Restrictions
* **Context:** A customer scheduled for a downgrade is anxious about losing access to advanced boards or automations that are restricted on their upcoming lower plan.
* **Resolution:** Emphasize that features unavailable on the lower plan become read-only after a downgrade—meaning their historical data is safe and accessible for viewing and exporting. Encourage them to archive unnecessary boards, export required reports, or adjust their operational dependencies before the next billing period commences.

---

### 4. Example Agent Phrasing

Agents should utilize clear, professional, and reassuring language when discussing billing changes. Below are approved phrasing templates for common customer interactions.

#### Upgrades
> "I can certainly help you upgrade your Tasklane workspace to the higher plan right now. Upgrades take effect immediately, and the system will automatically calculate the price difference, charging you on a pro-rata basis for the remainder of your current billing cycle. You will have instant access to all new features as soon as I apply this change."

#### Downgrades (Standard)
> "I have processed your request to move to the lower plan. Please note that downgrades take effect at the start of the next billing period. You will continue to have full access to your current plan's features until that cycle concludes. Once the next billing period begins, features unavailable on the lower plan will become read-only, meaning your data remains safe for viewing and exporting, though you will no longer be able to edit those specific restricted items."

#### Annual Plan Mid-Term Downgrades
> "Because you are currently on an annual plan and downgrading mid-term, please note that the unused difference of your subscription will be converted into account credit, rather than issued as cash. This credit will securely remain on your Tasklane account and automatically apply toward your future renewals or invoice costs when the next billing period begins."


## 1.5 Discount programs

### Purpose and Rule Definition

The purpose of this policy is to establish clear and consistent guidelines for handling customer inquiries regarding price reductions, promotional pricing, and educational or charitable concessions within Tasklane. As a standard SaaS platform, Tasklane occasionally extends preferential pricing structures to qualified entities and individuals to support community engagement, education, and social good. 

Support agents must strictly adhere to the established eligibility frameworks and operational boundaries regarding price adjustments. Under no circumstances may an agent independently create, approve, apply, or promise any discount to a customer account. All inquiries concerning price reductions must be evaluated against our official criteria and, if appropriate, routed through the correct internal channels.

The core rules governing our pricing concessions are defined as follows:
* **Non-Profit Organizations:** Verified non-profit organizations receive a 50% discount applicable strictly to the Team and Business plans.
* **Students and Educators:** Verified students and educators receive the Team plan completely free for 12 months.
* **Exclusivity of Offers:** Discounts cannot be combined with each other. A customer may only utilize a single promotional offer, non-profit rate, or educational benefit at any given time. Stacking multiple price concessions is strictly prohibited.
* **Agent Authority Limits:** Support agents cannot create or promise any discount. All discount requests and verification materials must be forwarded directly to the Sales team for review and processing.

### Reasoning

These rigid operational parameters exist to maintain financial accuracy, ensure equitable treatment across our entire user base, and protect revenue streams while fulfilling our corporate social responsibility commitments. Allowing front-line support staff to negotiate or invent bespoke pricing creates significant audit vulnerabilities, inconsistencies in billing, and administrative overhead for our finance department. 

Furthermore, strict enforcement of the non-combination rule ensures that promotional margins remain sustainable. Educational and charitable concessions are meticulously budgeted; permitting multiple simultaneous reductions would undermine the financial viability of our service tiers. By centralizing all discount creation and application within the Sales team, Tasklane ensures that every price modification undergoes proper verification, contractual review, and authorized entry into our billing systems.

### Step-by-Step Procedure for Support Agents

When a customer contacts the support desk asking about price reductions, agents must execute the following sequential workflow:

1. **Acknowledge and Categorize:** Greet the customer professionally and identify the specific category of their request (i.e., whether they are inquiring as a non-profit organization, a student, or an educator).
2. **Review Eligibility Rules:** Verify that the customer’s inquiry aligns with our established offerings. Explain the available programs clearly:
   * Inform verified non-profit organizations that they are eligible for a 50% discount on the Team and Business plans.
   * Inform verified students and educators that they are eligible to receive the Team plan free for 12 months.
3. **Enforce the Non-Combination Policy:** If the customer asks to apply multiple concessions simultaneously (such as combining a promotional campaign with a non-profit rate), firmly state that discounts cannot be combined with each other.
4. **Collect Necessary Documentation:** Request the standard verification materials required to substantiate their status (such as official non-profit registration documents, valid institutional email addresses, or current student/educator identification credentials). Emphasize that support agents do not evaluate these documents for final approval.
5. **State the Agent Limitation:** Explicitly manage customer expectations by informing them that support agents cannot create or promise any discount. 
6. **Escalate to Sales:** Route the ticket, along with all collected documentation and notes regarding the customer's requested plan, to the Sales team for final review and processing. Provide the customer with an estimated timeframe for Sales team outreach.

### Typical Customer Situations and Edge Cases

Support agents will frequently encounter nuanced customer scenarios requiring careful navigation. Below are common situations and instructions on how to handle them:

* **The Existing Subscriber Requesting a Retroactive Discount:** A customer who has already paid full price for a Team or Business plan contacts support after discovering the non-profit program, asking for a refund of past months. 
  * *Handling:* Explain that price adjustments and promotional rates are prospective rather than retroactive. Forward the request to the Sales team to evaluate whether a future adjustment can be applied to their billing cycle upon successful verification.
* **The Mixed Organization (Educational Non-Profit):** An entity that operates as both an educational institution and a registered non-profit asks to apply both the 50% non-profit discount and the free 12-month educational Team plan concurrently.
  * *Handling:* Politely reiterate that discounts cannot be combined with each other. Advise the customer to choose the single program that best suits their needs, and forward their preference along with their verification files to the Sales team.
* **The Unverified Informal Group:** A group of students using Tasklane for a club or personal project asks for the free educational plan, but they lack official institutional documentation or valid educational email domains.
  * *Handling:* Clarify that the program requires formal verification as a student or educator. If they cannot provide the necessary credentials, explain that they do not qualify for the 12-month free Team plan, but direct them to standard pricing tiers or forward them to Sales if they believe their situation warrants an exception review.
* **Demanding Customers Pressuring Agents for Instant Approvals:** A customer threatens to cancel their subscription immediately unless the support agent promises a special discount on the spot.
  * *Handling:* Maintain a calm, empathetic, but resolute demeanor. Reiterate the internal policy boundary clearly: support agents cannot create or promise any discount under any circumstances. Reassure the customer that the Sales team is empowered to review their case upon escalation.

### Example Phrasing for Support Agents

Agents should utilize professional, empathetic, and unambiguous language when communicating discount policies to customers. Below are approved phrasing examples for various interactions:

* **Explaining Non-Profit Rates:**
  > "We deeply value the work that charitable organizations do. Please note that verified non-profit organizations get a 50% discount on Team and Business plans. I would be happy to collect your verification documentation and forward your request to our Sales team for processing."

* **Explaining Student and Educator Benefits:**
  > "Thank you for reaching out regarding our educational programs. Verified students and educators get the Team plan free for 12 months. To help you get started, please provide your institutional credentials, and I will route your details directly to our Sales team for review."

* **Enforcing the Non-Combination Rule:**
  > "I understand you are looking to maximize your savings on your upcoming subscription. However, please be advised that discounts cannot be combined with each other. You are welcome to select either the non-profit rate or the educational program, and I will gladly have our Sales team apply your preferred option once verified."

* **Setting Boundaries on Agent Authority:**
  > "While I completely understand your desire to secure this pricing today, support agents cannot create or promise any discount. All pricing decisions and promotional applications are handled exclusively by our Sales team. I have successfully escalated your file to them, and a representative will reach out to you shortly to discuss your options."


## 2.1 Invoices and billing cycle

### Policy Overview
This section outlines the operational standards and agent procedures governing billing cycles and invoice management for Tasklane subscriptions. Ensuring accuracy, consistency, and promptness in handling billing inquiries is essential for maintaining financial compliance and customer trust. Support agents must adhere strictly to the established guidelines regarding billing dates, invoice distribution, and the parameters for invoice modifications.

### Billing Cycle Mechanics
Tasklane operates on a predictable, automated billing schedule designed to align with the customer's initial engagement with the platform. 

* **Rule:** Monthly plans are billed on the same calendar day each month as the original purchase date.
* **Reasoning:** This automated schedule ensures consistency and predictability for the customer while preventing discrepancies in subscription duration. Aligning renewals with the initial purchase date eliminates arbitrary billing periods and simplifies accounting reconciliations for both Tasklane and our customers.

### Invoice Distribution and Access
Transparency and accessibility are core principles of Tasklane’s financial administration. Customers must have unhindered access to their transaction records for internal accounting, tax compliance, and auditing purposes.

* **Rule:** Invoices are emailed to the billing contact and are available in Settings > Billing.
* **Reasoning:** Providing dual access points—direct email delivery and self-service retrieval within the platform—reduces administrative friction. The billing contact receives immediate notification of transactions, while the web application provides a secure, centralized archive accessible at any time.

### Invoice Modification and Re-issuance Parameters
Business details, legal entity names, and billing addresses frequently change. Tasklane accommodates requests to update invoice documentation to reflect accurate corporate information, subject to a strict temporal limitation.

* **Rule:** Invoices can be re-issued with corrected company details within 90 days of the invoice date.
* **Rule:** Invoices older than 90 days cannot be changed.
* **Reasoning:** Enforcing a strict timeframe ensures alignment with standard financial closing periods, tax reporting requirements, and internal accounting controls. Allowing retrospective changes beyond the established window compromises the integrity of historical financial ledgers and can violate regulatory compliance standards.

---

### Step-by-Step Agent Procedure

When handling customer inquiries related to billing cycles, invoice retrieval, or requests for invoice corrections, support agents must execute the following workflow:

1. **Verify Customer Identity and Role:**
   * Confirm that the requester is listed as the designated billing contact or an authorized account administrator before disclosing or modifying financial information.

2. **Address Billing Cycle Inquiries:**
   * Review the account’s subscription history in the internal billing tool to identify the original purchase date.
   * Explain to the customer that monthly plans are billed on the same calendar day each month as the original purchase date.

3. **Guide Customers on Invoice Access:**
   * Direct the customer to retrieve their documents independently by navigating to **Settings > Billing** within the Tasklane application.
   * Confirm that invoices are also systematically emailed to the designated billing contact upon each renewal cycle.

4. **Evaluate Invoice Correction Requests:**
   * If a customer requests updated company details on an invoice, locate the specific invoice and check the date of issuance.
   * **Path A (Within the permitted window):** If the request is made within 90 days of the invoice date, collect the corrected company details (legal name, address, tax identification number if applicable), update the billing profile, and generate a re-issued invoice.
   * **Path B (Outside the permitted window):** If the invoice date is older than 90 days, politely decline the modification request, citing financial compliance policy. Explain that invoices older than 90 days cannot be changed. Offer to update the billing profile for all future invoices.

---

### Typical Customer Situations and Edge Cases

#### Situation 1: Inquiries Concerning Renewal Dates
* **Customer Context:** A customer notices their credit card was charged on a specific day of the month and wants to know why the renewal date shifted or if it can be changed to the first of the month.
* **Agent Handling:** Validate the original purchase date. Explain that monthly plans are billed on the same calendar day each month as the original purchase date. If the customer insists on changing their billing date, inform them that Tasklane’s automated system does not currently support custom billing date selection, but reassure them of the predictability of their current cycle.

#### Situation 2: Request for Missing Invoices
* **Customer Context:** A newly appointed finance manager states they did not receive historical invoices and cannot find them.
* **Agent Handling:** Verify that their email address is designated as the billing contact. Instruct them that invoices are emailed to the billing contact and are available in Settings > Billing. Guide them step-by-step through the application interface to download the required documents.

#### Situation 3: Request to Update Company Name on Old Invoices
* **Customer Context:** A company underwent a corporate restructuring eight months ago and wants all past invoices re-issued under the new entity name.
* **Agent Handling:** Check the issuance dates of the requested invoices. Confirm that these documents are older than 90 days. Politely inform the customer that invoices older than 90 days cannot be changed due to accounting policies. Update the account details in the billing settings so that all current and future invoices reflect the new entity name.

---

### Example Phrasing for Support Agents

#### Explaining the Billing Cycle:
> "I understand you are looking to clarify your upcoming renewal charge. Tasklane operates on an automated schedule where monthly plans are billed on the same calendar day each month as your original purchase date. This ensures your billing period remains consistent every single month."

#### Directing to Invoice Access:
> "You can easily access and download all of your current and past documentation at any time. Invoices are emailed directly to your billing contact upon renewal, and they are also permanently available for you to download by going to **Settings > Billing** in your Tasklane dashboard."

#### Granting an Invoice Correction Request:
> "I can certainly update your company name and address on this invoice for you. Since this invoice was issued within the last 90 days, I have successfully updated your details and generated a re-issued invoice, which is now available in your billing portal."

#### Denying an Invoice Correction Request for Old Invoices:
> "Thank you for reaching out with your updated company details. I have updated your account profile so that all future invoices will reflect your new information. However, regarding your request to update invoices issued more than 90 days ago, our financial policy dictates that invoices older than 90 days cannot be changed. I apologize for any inconvenience this may cause with your internal auditing."


## 2.2 Payment methods

### Rule overview

This section establishes the definitive policy regarding accepted payment methods for Tasklane subscriptions and services. Support agents must strictly adhere to these rules when assisting customers with billing inquiries, payment method updates, and contractual terms. Financial security and regulatory compliance dictate that we maintain strict boundaries around how payment data is collected, transmitted, and processed. 

The accepted payment methods for Tasklane are credit and debit cards (Visa, Mastercard, American Express) and SEPA Direct Debit. 

Alternative payment mechanisms, such as bank transfer against invoice, are strictly restricted. Payment by bank transfer against invoice is available only for Enterprise and for annual contracts of at least EUR 5000. Under no circumstances may support agents authorize invoice-based billing or bank transfers for accounts that do not meet these criteria.

### Reasoning

The policy governing payment methods is designed to balance customer convenience with uncompromising security and financial risk mitigation. 

Restricting standard digital payments to major credit and debit cards (Visa, Mastercard, American Express) and SEPA Direct Debit ensures that transactions are automated, highly traceable, and compliant with regional financial regulations. Automated recurring billing drastically reduces involuntary churn caused by expired or failed manual payments, ensuring uninterrupted service for our users.

The strict limitation on bank transfers against invoice—restricting them exclusively to Enterprise customers with annual contracts of at least EUR 5000—is a necessary credit risk and operational control. Manual invoicing requires accounts receivable oversight, incurs higher administrative overhead, and carries a higher risk of payment delays. Limiting this facility to high-value Enterprise contracts ensures that our financial operations remain scalable while accommodating the procurement and accounting requirements of large organizations.

Finally, the rules prohibiting the collection of card details via email or chat, and ensuring that card details are stored by the payment processor rather than by Tasklane, are paramount for data protection and compliance. Tasklane never asks customers to send card numbers by email or chat. Card details are stored by the payment processor, not by Tasklane. By removing Tasklane servers and employees from the direct handling and storage of sensitive cardholder data, we drastically minimize our PCI-DSS (Payment Card Industry Data Security Standard) scope, protect our customers from identity theft and fraud, and maintain absolute trust in our platform's security architecture.

### Step-by-step procedure for support agents

When a customer contacts support regarding payment methods, agents must follow this structured procedure:

1. **Verify Customer Identity and Account Tier:**
   - Access the customer's account in the internal admin panel.
   - Confirm the user's authorization level to make billing changes.
   - Note the current subscription plan (e.g., Self-Serve, Professional, Enterprise) and the contract value and duration.

2. **Assess the Request Against Accepted Methods:**
   - If the customer wishes to pay via credit or debit card (Visa, Mastercard, American Express) or SEPA Direct Debit, direct them to the self-service billing portal within their account settings.
   - If the customer requests payment via bank transfer against invoice, verify if they meet the eligibility criteria (must be an Enterprise customer with an annual contract of at least EUR 5000).

3. **Handle Invoice and Bank Transfer Requests:**
   - If the customer meets the criteria for bank transfer against invoice, escalate the ticket to the Finance and Billing team to generate the custom invoice and initiate the contracting process.
   - If the customer *does not* meet the criteria, politely explain the eligibility requirements and guide them back to automated payment methods.

4. **Address Card Update Inquiries Securely:**
   - If a customer attempts to provide credit or debit card details (such as a full card number, CVV, or expiration date) via email, support ticket, or live chat, **do not accept, view, or record** the information.
   - Immediately instruct the customer to delete the message or redact the sensitive data.
   - Remind the customer of our security policy: Tasklane never asks customers to send card numbers by email or chat, and card details are stored by the payment processor, not by Tasklane.
   - Provide the direct, secure link to the self-service billing portal where they can input their card details independently.

5. **Document the Interaction:**
   - Leave a clear internal note in the CRM detailing the customer's request and the resolution provided. Ensure no sensitive financial data is ever copied into ticket notes.

### Typical customer situations and edge cases

**Situation 1: Standard card update via chat**
A customer realizes their credit card is expiring and types their new Visa card number directly into the live chat window for the agent to update. 
*Agent Action:* The agent must immediately halt the conversation, inform the customer that card numbers cannot be accepted via chat, and provide the secure portal link.

**Situation 2: Growing mid-market customer requesting invoicing**
A Professional tier customer with a monthly subscription reaches out asking if they can pay their upcoming bill via bank transfer against an invoice because their corporate accounting department does not use credit cards.
*Agent Action:* The agent must explain that bank transfer against invoice is available only for Enterprise and for annual contracts of at least EUR 5000. Since the customer does not meet these criteria, the agent must guide them to use an accepted credit or debit card (Visa, Mastercard, American Express) or SEPA Direct Debit.

**Situation 3: Enterprise customer renewing an annual contract**
An existing Enterprise customer whose annual contract value exceeds EUR 5000 wants to renew and continue paying via bank transfer against invoice.
*Agent Action:* Verify the contract value and tier. Because they satisfy the criteria, the agent confirms that bank transfer against invoice is permitted and routes the request to the billing team to issue the renewal invoice.

**Edge Case: Customer refuses to use the self-service portal**
A customer insists that an agent process their card payment over the phone or via email because they are experiencing technical difficulties with the web portal.
*Agent Action:* Reiterate that Tasklane never asks customers to send card numbers by email or chat, and that card details are stored by the payment processor, not by Tasklane. Offer to troubleshoot the technical issue preventing them from accessing the self-service billing portal, or invite them to try an alternative accepted method such as SEPA Direct Debit. Under no circumstances should an agent take card details verbally or manually input them on behalf of the customer.

### Example phrasing

Agents should use the following approved phrasing when communicating these policies to customers:

* **When directing a customer to update card details:**
  "To update your payment method, please log in to your Tasklane account and navigate to the Billing section of your settings. You can securely add or update your credit or debit card (Visa, Mastercard, American Express) or SEPA Direct Debit directly through our payment portal."

* **When a customer attempts to send card details via email or chat:**
  "Please remove the card details from your message immediately. For your security, Tasklane never asks customers to send card numbers by email or chat. Furthermore, card details are stored securely by our payment processor, not by Tasklane. Please use the secure billing link in your account settings to update your payment information."

* **When declining an invoice or bank transfer request from an ineligible customer:**
  "We understand that your finance team prefers paying via bank transfer against an invoice. However, payment by bank transfer against invoice is available only for Enterprise and for annual contracts of at least EUR 5000. For your current plan, please complete your payment using one of our standard accepted methods: a credit or debit card (Visa, Mastercard, American Express) or SEPA Direct Debit."

* **When confirming eligibility for an Enterprise invoice:**
  "Because your account is on the Enterprise tier with an annual contract of at least EUR 5000, you are eligible to pay via bank transfer against invoice. I will forward your request to our billing team to prepare your invoice documentation."


## 2.3 Failed payments and suspension

This section outlines the internal support policy and standardized operational procedures for handling billing failures, automated payment retry schedules, workspace suspension states, data retention periods, and restoration protocols within Tasklane. Support agents must adhere strictly to these guidelines when communicating with customers regarding payment failures to ensure consistency, security, and compliance with company policy.

### 1. Policy Rationale

Payment failures can occur for various reasons, including expired credit cards, insufficient funds, or automated fraud prevention blocks by banking institutions. Tasklane balances customer convenience with operational sustainability by providing a structured grace period before restricting account access. This approach minimizes accidental service disruptions while protecting the company from prolonged unpaid usage of cloud infrastructure.

### 2. Automated Retry Schedule and Customer Notifications

When an automated invoice collection attempt fails, the system initiates a standardized recovery protocol. Agents must understand this timeline to accurately inform customers of their account status:

*   **Initial Failure and Retry Cadence:** If a payment fails, Tasklane retries the charge 3 times over 9 days. 
*   **Customer Communication:** The designated billing contact receives an email notification after each failed attempt. These automated notices inform the billing contact of the specific failure, prompt them to update their payment method, and outline the timeline for potential service restrictions.

### 3. Workspace Suspension and Read-Only Mode

If all automated collection attempts are exhausted without a successful transaction, access controls on the workspace are automatically modified.

*   **Suspension Trigger:** After the last failed retry, the workspace is suspended to read-only mode. 
*   **Functional Impact:** In read-only mode, users retain the ability to view existing tasks, projects, and documents, but cannot create new items, edit existing entries, or invite new members. This ensures that organizational data remains accessible for export or review while preventing further resource consumption until the account is brought into good standing.

### 4. Restoration Protocol

Restoring full functionality to a suspended workspace is contingent upon the successful processing of outstanding invoices.

*   **Restoration Timeline:** A suspended workspace is restored within 1 hour after a successful payment is processed by the system.
*   **Agent Intervention:** If a customer contacts support stating they have updated their billing details and settled the invoice, agents must verify the payment status in the internal billing dashboard. If the payment has cleared, agents should inform the customer of the restoration timeline and monitor the account to ensure access is fully reinstated within the designated window.

### 5. Long-Term Non-Payment and Data Deletion

Prolonged non-payment requires the systematic deallocation of server resources and permanent removal of inactive data to comply with data minimization principles and storage management protocols.

*   **Deletion Schedule:** A workspace that remains unpaid for 60 days after suspension is scheduled for deletion.
*   **Irreversibility:** Once the deletion process is executed following this period, all workspace data, user associations, and project histories are permanently erased and cannot be recovered. Agents must communicate this risk clearly if a customer reaches out during the suspension period inquiring about account longevity.

---

### 6. Step-by-Step Support Agent Procedure

When handling inquiries related to failed payments and workspace suspension, agents must execute the following workflow:

1.  **Verify Customer Identity:** Confirm that the user contacting support is authorized as an administrator or billing contact for the affected workspace.
2.  **Review Billing Logs:** Check the internal billing dashboard to identify the number of failed retry attempts and the current status of the workspace (active, suspended to read-only mode, or scheduled for deletion).
3.  **Diagnose the Failure:** Determine the reason for the payment failure (e.g., insufficient funds, card expiration) and advise the customer to update their payment credentials via the billing settings menu.
4.  **Process Manual Payments (If Applicable):** If the customer provides updated payment information and requests an immediate charge, trigger a manual collection attempt through the internal payment gateway.
5.  **Set Expectations:** Clearly explain the restoration window following a successful payment or outline the timeline regarding workspace deletion if the account has been suspended for an extended period.

---

### 7. Typical Customer Situations and Edge Cases

#### Scenario A: The customer claims they updated their card, but the workspace is still suspended.
*   **Context:** The customer updated their payment method in the user interface, but the outstanding invoice has not yet been processed against the new card.
*   **Resolution:** Verify the new payment method in the internal billing system, manually trigger the invoice payment, and inform the customer that their workspace will be restored within 1 hour after a successful payment.

#### Scenario B: The customer asks for an extension beyond the standard retry window.
*   **Context:** A billing contact states their company's accounting department requires more time to process the invoice and requests that suspension be delayed.
*   **Resolution:** Explain that the automated payment retry schedule and suspension protocols are system-enforced and cannot be manually paused or extended by support agents. Advise the customer to settle the balance using an alternate payment method to avoid suspension.

#### Scenario C: A customer contacts support regarding a workspace that has been unpaid for over 60 days.
*   **Context:** The customer attempts to access a workspace that was suspended and subsequently scheduled for deletion or deleted due to prolonged non-payment.
*   **Resolution:** Inform the customer of the 60-day deletion policy for unpaid suspended workspaces. If the data has already been permanently deleted, explain that recovery is impossible and offer assistance in establishing a new workspace.

---

### 8. Example Agent Phrasing

Agents should utilize the following approved phrasing when communicating these policies to customers:

*   *Explaining the retry policy:* "I see that your recent payment attempt was unsuccessful. Please note that if a payment fails, Tasklane retries the charge 3 times over 9 days, and the billing contact receives an email after each failed attempt."
*   *Explaining workspace suspension:* "Because our automated retry attempts were unsuccessful, your workspace has been suspended to read-only mode. You can still view your data, but active editing is temporarily restricted."
*   *Explaining restoration:* "Once a successful payment is processed, your workspace is restored within 1 hour, granting full access back to all team members."
*   *Explaining the deletion policy:* "Please be aware that a workspace that remains unpaid for 60 days after suspension is scheduled for deletion. To prevent permanent data loss, we recommend updating your payment method as soon as possible."


## 2.4 Duplicate and incorrect charges

### 1. Overview and Policy Rule

Billing accuracy is critical to maintaining customer trust in Tasklane. When financial discrepancies arise—specifically regarding duplicate payments or incorrect billing amounts—Support Agents must handle inquiries with empathy, precision, and adherence to established financial workflows. 

The core rules governing this policy are strict and non-negotiable:
* A confirmed duplicate charge is refunded in full.
* Customers must report an incorrect charge within 60 days of the charge date.
* Agents must confirm the duplicate in the billing system before confirming a refund to the customer.
* Refunds of duplicate charges arrive within 5 to 10 business days depending on the bank.

---

### 2. Policy Reasoning

Financial errors cause immediate distress to customers and represent a critical failure point in the user experience. By guaranteeing that a confirmed duplicate charge is refunded in full, Tasklane demonstrates accountability and protects the customer from bearing the financial burden of a system or processing error. 

Establishing a cutoff window is equally essential for financial auditing and reconciliation. Requiring that customers must report an incorrect charge within 60 days of the charge date ensures that investigations remain manageable, transaction logs are readily accessible within standard banking frameworks, and accounts do not remain exposed to indefinite liability. 

Requiring agents to verify discrepancies prior to making commitments protects the company from issuing unauthorized refunds while setting clear, reliable expectations regarding the timeline of funds returning to the customer.

---

### 3. Step-by-Step Procedure for Support Agents

When a customer contacts Tasklane regarding a duplicate or incorrect charge, agents must execute the following procedure in exact sequence:

1. **Acknowledge and Validate:** Greet the customer professionally, validate their concern, and gather the necessary transaction details (invoice number, date of charge, exact amount, and the last four digits of the payment card if applicable).
2. **Examine the Timeline:** Verify the date of the charge against the current date. Ensure that the customer is reporting an incorrect charge within 60 days of the charge date. If the request falls outside this window, refer to escalation guidelines.
3. **Audit the Billing System:** Search the internal billing system to locate the transaction history for the account. Agents must confirm the duplicate in the billing system before confirming a refund to the customer. Cross-reference transaction IDs to ensure two distinct charges occurred for a single service period or action.
4. **Initiate the Refund (If Confirmed):** Once the duplication is verified in the billing system, process the transaction reversal for the duplicate amount.
5. **Set Proper Expectations:** Inform the customer that a confirmed duplicate charge is refunded in full, and clearly state that refunds of duplicate charges arrive within 5 to 10 business days depending on the bank.
6. **Document the Interaction:** Log the reason for the refund, the transaction IDs, and the date of communication in the customer’s support ticket.

---

### 4. Typical Customer Situations and Edge Cases

#### Situation A: Standard Duplicate Charge
A customer notices that their monthly subscription invoice was billed twice on the exact same day for the exact same amount. 
* **Handling:** The agent inspects the billing system, verifies the double entry under the customer's account history, processes a full reversal, and reassures the customer regarding the timeframe.

#### Situation B: Delayed Inquiry (Outside the Window)
A customer contacts Support stating they noticed an incorrect charge on their account statement, but upon checking the invoice date, the charge occurred several months ago.
* **Handling:** Because customers must report an incorrect charge within 60 days of the charge date, the agent must politely inform the customer that the request falls outside the eligible reporting window, while offering to review current account settings to prevent future confusion.

#### Situation C: Pending vs. Posted Transactions
A customer contacts Tasklane because they see two identical charges on their online banking portal, assuming they have been billed twice.
* **Handling:** The agent checks the billing system. Often, one entry is a temporary authorization hold and the other is the settled charge. If the billing system only shows a single successful transaction, the agent explains that the duplicate view is a temporary bank pending hold that will drop off automatically, distinguishing it from an actual system-confirmed duplicate charge.

---

### 5. Example Phrasing for Support Agents

Agents should utilize clear, reassuring, and policy-accurate language when communicating with customers regarding billing errors. 

**When confirming a duplicate charge and initiating a refund:**
> "Thank you for bringing this to our attention. I have reviewed your account details and successfully confirmed the duplicate charge in our billing system. Because a confirmed duplicate charge is refunded in full, I have processed a complete refund for the extra transaction. Please note that refunds of duplicate charges arrive within 5 to 10 business days depending on the bank."

**When declining a request submitted outside the allowed timeframe:**
> "Thank you for reaching out to Tasklane Support regarding your billing history. Per our company policy, customers must report an incorrect charge within 60 days of the charge date. Because the transaction in question occurred outside of this reporting window, we are unable to process a refund for this specific charge. However, I am more than happy to review your current subscription settings to ensure everything is correct moving forward."

**When explaining a pending authorization vs. a duplicate charge:**
> "I understand seeing multiple entries on your bank statement can be concerning. I have checked our billing system and verified that only a single payment was processed on our end. Financial institutions sometimes display temporary authorization holds alongside settled charges, which can look like a duplicate. Rest assured, you have only been billed once for this cycle."


## 2.5 VAT and tax

### 1. Overview and Core Rule

At Tasklane, compliance with international tax regulations is a foundational requirement for billing operations. Navigating Value Added Tax (VAT) and related indirect taxes requires strict adherence to statutory guidelines to ensure accurate financial reporting and legal compliance across all operating jurisdictions. 

The core operational rule governing all transactions within the platform is that **VAT is charged according to the customer's country.** The system automatically determines the applicable tax rate and regulatory framework based on the geographic location associated with the customer's billing profile. Support agents must understand that tax calculations are dynamically applied at the point of invoice generation and are strictly tied to the verified location of the buyer.

### 2. Reasoning

Tax jurisdictions mandate that digital services and software-as-a-service (SaaS) products be taxed in the jurisdiction where the customer resides or is established. Failure to apply the correct tax rules exposes Tasklane to severe financial penalties, audits, and legal liabilities from local tax authorities. By tying tax application directly to the customer's country, Tasklane ensures full adherence to international commerce laws, maintains transparent pricing structures, and upholds corporate accountability. 

Furthermore, enforcing strict documentation standards—such as validating tax identification numbers—protects both Tasklane and its enterprise clients from improper tax assessments and ensures that exemptions are applied strictly within the boundaries of the law.

### 3. Step-by-Step Procedure for Support Agents

When a customer contacts the support team with questions regarding VAT, tax calculations, or invoice discrepancies, agents must follow this sequential procedure:

1. **Verify Customer Location:** Access the customer’s billing profile within the internal admin dashboard. Confirm the country selected in the billing address settings.
2. **Review Invoice Details:** Examine the specific invoice in question to determine whether VAT was applied and, if so, at what rate and under what jurisdictional logic.
3. **Check for Business Status and Tax IDs:** If the customer claims business status, inspect the profile to see if a valid tax identification number has been successfully submitted and verified.
4. **Determine Reverse Charge Eligibility:** If the customer is an **EU business customer with a valid VAT ID**, verify that the ID has passed validation checks. Ensure they are **invoiced with reverse charge**.
5. **Evaluate Timing of Updates:** If a customer states they added a tax ID after an invoice was issued, verify the exact timestamp of the tax ID addition relative to the generation date of the disputed invoice. Apply the rule that **a VAT ID added after an invoice is issued applies only to future invoices**.
6. **Communicate Resolution:** Provide a clear, polite, and policy-backed explanation to the customer using the approved phrasing guidelines.

### 4. Typical Customer Situations and Edge Cases

Support agents frequently encounter specific scenarios regarding taxation. Understanding these edge cases ensures consistent and accurate handling:

* **Standard Consumer Purchases:** An individual customer residing in a country with a digital service tax contacts support questioning why tax was added to their subscription. The agent must explain that VAT is charged according to the customer's country, meaning local statutory taxes must be collected on all consumer transactions.
* **EU Business Transactions:** An enterprise customer located within the European Union asks why they are being charged VAT despite being a registered company. The agent must investigate whether a valid VAT ID has been entered into the system. If the ID is valid and verified, the agent confirms that EU business customers with a valid VAT ID are invoiced with reverse charge.
* **Retroactive Tax ID Additions (The Most Common Edge Case):** A customer contacts support stating: *"I forgot to add my company's VAT ID when my last invoice was generated. Can you void and reissue that invoice with reverse charge?"* 
  * *Agent Action:* The agent must firmly yet politely decline to alter or reissue the past invoice. The agent must explain that a VAT ID added after an invoice is issued applies only to future invoices. Past invoices cannot be modified retroactively because the transaction tax status was legally locked at the moment of issuance based on the profile data present at that exact time.
* **Invalid or Unverified VAT IDs:** A customer attempts to input a tax identification number that fails automated syntax or database validation checks. The agent must advise the customer to verify the number with their local tax authority, as the system cannot apply reverse charge procedures until the identifier is officially validated.

### 5. Example Phrasing for Support Agents

Agents must maintain a professional, empathetic, and definitive tone when addressing tax inquiries. Below are approved examples of how to address common customer communications:

* **Explaining standard tax application:**
  > "Thank you for reaching out to Tasklane support. Please note that VAT is charged according to the customer's country. Our billing system automatically applies the local tax rate corresponding to the geographic location registered on your account profile."

* **Explaining EU business reverse charge:**
  > "I have verified your account details and confirmed that your EU business VAT ID is valid. Moving forward, as EU business customers with a valid VAT ID are invoiced with reverse charge, your subsequent bills will reflect this tax treatment."

* **Addressing retroactive tax ID requests:**
  > "I understand you would like to apply your tax ID to your most recent invoice. However, our billing policy dictates that a VAT ID added after an invoice is issued applies only to future invoices. We are unable to retroactively alter or reissue past invoices. Rest assured, your newly added tax ID is active and will correctly apply reverse charge to all upcoming invoices generated on your account."


## 2.6 Price changes

### 1. Overview and Policy Rule

Tasklane occasionally adjusts its subscription pricing to reflect the continuous enhancement of our product capabilities, the expansion of our infrastructure, and the delivery of high-tier customer support. While pricing adjustments are sometimes necessary for business growth and innovation, Tasklane remains committed to absolute transparency and fairness in our communications with all active subscribers.

The foundational rule governing all subscription price modifications is twofold:
1. Customers are notified of price changes at least 30 days in advance by email.
2. Annual plans keep their price until the end of the current annual term.

Support agents must understand these parameters thoroughly. Under no circumstances should an agent apply an unannounced price change, misinform a customer regarding the advance notice period, or prematurely alter the billing rate for a subscriber currently locked into an annual commitment. 

---

### 2. Underlying Reasoning

The operational reasoning behind this policy is twofold: building long-term trust and maintaining contractual integrity. 

Providing advance notification via email ensures that no customer is subjected to unexpected charges on their billing statement. A transparent notification window allows subscribers ample time to review their account parameters, evaluate their usage, and make informed financial decisions regarding their Tasklane subscription. 

Furthermore, honoring the existing price for annual plans through the remainder of their active billing cycle respects the upfront financial commitment made by those customers. Annual subscribers pay for a full term in advance; therefore, altering their pricing mid-cycle would breach the implied value of their upfront agreement. Protecting this term integrity reduces customer churn, minimizes billing disputes, and empowers support agents to deliver confident, empathetic resolutions.

---

### 3. Step-by-Step Procedure for Support Agents

When a customer contacts the support desk with questions, concerns, or disputes regarding a price change, agents must execute the following step-by-step procedure:

1. **Verify Customer Account and Plan Type:**
   Open the customer profile in the internal billing and CRM dashboard. Confirm whether the customer is on a monthly or an annual subscription plan. Check the exact renewal date and the date the subscription term began.

2. **Confirm Notification Dispatch:**
   Check the customer communication logs to verify that the automated or targeted price change notification email was dispatched to the account owner. Ensure that the timestamp of the email confirms it was sent at least 30 days in advance of the upcoming billing change.

3. **Assess Plan-Specific Application:**
   * If the customer is on a **monthly plan**, verify that the price change takes effect only after the required advance notice period has fully elapsed.
   * If the customer is on an **annual plan**, verify that their current rate is locked in and unchanged until the exact end of their current annual term. 

4. **Listen Actively and Empathize:**
   Acknowledge the customer’s reaction to the price update with professional empathy. Validate their inquiry without immediately conceding to unauthorized discounts or exemptions.

5. **Explain the Policy Clearly:**
   Clearly communicate the two core tenets of the price change policy: the advance notice requirement and the protection of annual plan pricing through the end of the current term. 

6. **Offer Plan Alternatives if Necessary:**
   If a customer expresses financial strain due to an upcoming monthly price change, guide them through available account management options, such as reviewing feature utilization or exploring alternative billing structures available within standard product tiers.

7. **Document the Interaction:**
   Log all customer communications, objections, and resolutions within the support ticket. If a billing exception or adjustment is legitimately required due to a system error, escalate the ticket to the Billing Tier-2 queue with complete documentation.

---

### Typical Customer Situations and Edge Cases

#### Situation A: The Monthly Subscriber Questioning the Timeline
* **Scenario:** A monthly subscriber contacts support claiming they were surprised by an upcoming price increase and feel they were not given enough time to plan.
* **Agent Handling:** The agent must verify the email dispatch date in the system logs. If the email was sent in accordance with the requirement, the agent should politely inform the customer of the exact date the notification was sent and reiterate that customers are notified of price changes at least 30 days in advance by email. If the system logs show a failure in notification delivery, the agent must escalate the case to the billing supervisor for review.

#### Situation B: The Annual Subscriber Concerned About Immediate Billing Increases
* **Scenario:** An annual subscriber sees news of a general price increase and contacts support, worried that their credit card will be charged the higher rate on their next standard monthly invoice or before their year is up.
* **Agent Handling:** The agent should immediately reassure the customer. Because annual plans keep their price until the end of the current annual term, the customer's current pricing remains completely secure until their annual renewal date arrives. 

#### Situation C: Edge Case – Mid-Term Annual Renewal Inquiries
* **Scenario:** An annual subscriber who renewed their plan shortly before a price change announcement asks if the new price applies to them now.
* **Agent Handling:** The agent must confirm that because they are on an annual plan, they keep their price until the end of the current annual term. The new price will only be evaluated when their annual subscription naturally reaches its expiration and automatic renewal date.

---

### Example Phrasing for Support Agents

Agents should use professional, clear, and reassuring language when discussing price changes with customers. Below are approved phrasing examples for common scenarios:

* **When explaining advance notice to a monthly subscriber:**
  > "I completely understand that any change to your software budget requires careful planning. Please know that we always ensure customers are notified of price changes at least 30 days in advance by email so you have adequate time to review your billing details before the update takes effect on your account."

* **When reassuring an annual subscriber:**
  > "I can certainly clear that up for you. Because you are on an annual plan, you keep your price until the end of your current annual term. Your current rate is securely locked in for the remainder of this billing cycle."

* **When addressing general concerns about the value of Tasklane:**
  > "We deeply value your partnership and your continued use of Tasklane. Our team is dedicated to continuously improving the platform, and notifications regarding pricing updates are sent out well in advance—specifically, customers are notified of price changes at least 30 days in advance by email—to maintain complete transparency with our valued users."


## 3.1 Refund policy for monthly plans

### Rule Statement

Tasklane maintains a strict, transparent, and fair approach to billing inquiries regarding our monthly subscription plans. Support agents must adhere strictly to the established timeline for monthly subscription refunds. A monthly subscription payment can be refunded if requested within 7 days of the charge. Conversely, after 7 days monthly payments are not refundable. When a refund is approved under this policy, refunds are issued to the original payment method. Furthermore, customers must be informed that refunds arrive within 5 to 10 business days depending on their financial institution. No exceptions, partial refunds outside the specified timeline, or alternative payout methods may be authorized by support agents.

### Policy Reasoning

The 7-day window balances customer satisfaction with the operational realities of SaaS billing. Allowing a brief period to request a refund protects users who experience accidental renewals, immediate dissatisfaction following a billing cycle transition, or unintended plan tier selections. Simultaneously, the strict cutoff after 7 days ensures financial predictability, prevents abuse of our subscription terms, and aligns with standard digital service consumption models where active access is granted continuously. Processing all returns back to the original payment method ensures compliance with anti-fraud regulations, maintains pristine financial audit trails, and protects both Tasklane and the cardholder from unauthorized diversions of funds. Setting clear expectations regarding the arrival timeframe minimizes duplicate tickets regarding bank processing delays.

### Step-by-Step Procedure for Support Agents

When a customer submits a request for a refund on a monthly subscription, support agents must execute the following protocol sequentially:

1. **Verify the Transaction Date:** Access the billing dashboard in the internal admin tool. Locate the specific monthly subscription charge in question and note the exact date and timestamp of the transaction.
2. **Calculate the Elapsed Time:** Compare the transaction date and time against the timestamp of the customer’s incoming refund request. 
3. **Determine Eligibility:** 
   * If the request is received within 7 days of the charge, the transaction is fully eligible for a refund. Proceed to step 4.
   * If the request is received after 7 days, the transaction is ineligible. Proceed to step 5.
4. **Process Eligible Refunds:** 
   * Navigate to the payment gateway integration within the billing tool.
   * Select the transaction and initiate a full refund. 
   * Confirm that the system designates the original payment method as the destination for the returned funds.
   * Add an internal case note documenting the refund reason and approval.
   * Reply to the customer using the approved phrasing, explicitly confirming that the refund has been initiated and noting the arrival timeframe.
5. **Handle Ineligible Requests:**
   * Compose a polite, empathetic response explaining that the request falls outside the eligible window.
   * Clearly state the policy parameter regarding the 7-day limit.
   * Add an internal case note documenting the denial.

### Typical Customer Situations and Edge Cases

#### Scenario A: The Immediate Renewal Inquiry
A customer notices that their monthly subscription renewed automatically yesterday. They intended to cancel prior to the renewal but forgot, and they have not used Tasklane at all during the new billing cycle. 
* **Handling:** The request is well within the timeframe. The agent must verify the charge occurred within 7 days, process the refund immediately to the original payment method, and inform the customer about the 5 to 10 business days arrival window.

#### Scenario B: The Late Notice
A customer contacts support requesting a refund for a monthly payment that was processed 10 days ago. They state they were traveling and only just checked their bank statement.
* **Handling:** Although the customer's circumstance is understandable, the agent must enforce the rule. Because the request arrived after 7 days, the payment is not refundable. The agent must decline the refund politely, citing the policy parameters, but may offer assistance with canceling future renewals.

#### Scenario C: Request for Alternative Payout
A customer qualifies for a refund within the 7-day window, but their credit card has since expired, or they closed the original bank account. They request that the refund be sent via a wire transfer, PayPal, or a gift card.
* **Handling:** The agent must explain that security protocols dictate that refunds are issued to the original payment method. The customer should be advised to contact their banking institution regarding incoming funds directed to a closed account or expired card, as banks typically route these back to the cardholder's active account or issue a check.

#### Scenario D: Timezone Discrepancies
A customer claims they submitted a refund request on the seventh day, but due to timezone differences between the customer's local time and the server timestamp, the system logs the request on the eighth day.
* **Handling:** Agents should review the precise timestamps. If the customer's submission falls within the 7-day window when calculated using the customer's local time zone, agents should extend grace, treat the request as eligible, and process the refund. If it falls definitively outside on both counts, treat it as ineligible.

### Example Phrasing for Agents

#### For an eligible refund request:
> "Hello [Customer Name], thank you for reaching out to Tasklane Support. I have reviewed your recent monthly subscription charge and verified that your request was submitted within 7 days of the transaction. I have successfully processed your refund. Please note that refunds are issued to the original payment method and typically arrive within 5 to 10 business days. Please let us know if you need help with anything else."

#### For an ineligible refund request (after the 7-day limit):
> "Hello [Customer Name], thank you for contacting Tasklane. I have checked the details of your account regarding your recent monthly subscription charge. Because your request was submitted after 7 days from the charge date, monthly payments are not refundable per our billing policy. I understand this may not be the outcome you were hoping for, and I would be more than happy to help you manage your subscription settings so you can prevent future renewals moving forward."


## 3.2 Refund policy for annual plans

Tasklane’s annual subscription model provides customers with uninterrupted access to our platform for a full term while offering a cost-saving alternative to monthly billing. Because financial commitments for annual plans involve significant billing cycles and accounting allocations, support agents must enforce our refund guidelines consistently, fairly, and transparently. This section outlines the official rules, operational procedures, customer communication strategies, and edge-case handling protocols for managing annual plan refund requests.

### 1. Core Policy Rules

Support agents must adhere strictly to the following parameters when evaluating any annual subscription refund request:

*   **The 30-Day Full Refund Window:** An annual subscription can be fully refunded if requested within 30 days of purchase. This applies to both new annual purchases and automatic renewals of existing annual plans. 
*   **Finality After 30 Days:** After 30 days, annual subscriptions are not refundable, including partial or pro-rata refunds. No exceptions, partial credits, or balance transfers may be issued once this window has closed.
*   **Cancellation of Future Renewal:** After 30 days, a customer may cancel renewal; the plan stays active until the end of the term. The customer retains full access to all Tasklane features paid for during the current billing cycle, but their account will not auto-renew when the current term expires.

### 2. Underlying Reasoning

Our refund framework balances customer satisfaction with sustainable business operations. The initial 30-day window acts as an evaluation period, giving teams sufficient time to test Tasklane, deploy workflows, and ensure the platform fits their organizational needs. If a customer determines within this timeframe that Tasklane is not right for them, a full refund removes financial friction. 

Conversely, maintaining a strict non-refundable policy after the initial 30 days protects the predictability of our revenue model and prevents abuse of our billing system. Calculating pro-rata refunds introduces accounting complexities, currency fluctuation risks, and operational overhead that detract from our primary mission of supporting users. Offering cancellation without a refund after the 30-day mark ensures that customers still receive the full value of the service they paid for while giving them complete control over their future billing preferences.

### 3. Step-by-Step Procedure for Support Agents

When a customer submits a ticket or chat request regarding an annual subscription refund, agents must follow this sequential workflow:

1.  **Verify Account and Transaction Details:** Locate the customer’s account in the internal billing dashboard. Confirm the exact date and timestamp of the annual plan purchase or most recent renewal.
2.  **Calculate the Elapsed Time:** Determine the exact number of days between the purchase/renewal date and the date the customer submitted the refund request. 
3.  **Evaluate Against the 30-Day Window:**
    *   *If the request is within 30 days:* Proceed to process a full refund through the payment gateway. Notify the customer that the full amount has been returned to their original payment method. Confirm whether they would like to cancel their account immediately or downgrade to a free tier.
    *   *If the request is after 30 days:* Inform the customer politely that the refund window has closed. Explain that annual subscriptions are not refundable after this period, and that partial or pro-rata refunds are not available.
4.  **Offer Renewal Cancellation (If Applicable):** For requests occurring after 30 days, offer to cancel the upcoming auto-renewal on the customer's behalf. Explicitly assure the user that their plan stays active until the end of the term, allowing them continued access to Tasklane.
5.  **Document the Interaction:** Leave clear, concise internal notes on the support ticket detailing the transaction date, the outcome of the request, and any actions taken regarding the account's renewal status.

### 4. Typical Customer Situations and Edge Cases

Support agents will frequently encounter nuanced scenarios when handling annual billing inquiries. Agents must apply the core rules to these common situations:

*   **Situation A: The "Forgot to Cancel" Renewal.** A customer contacts support stating they were automatically billed for their annual renewal today, but they intended to cancel beforehand. 
    *   *Handling:* Check the date of the renewal charge. If the charge occurred within 30 days of the renewal date, process a full refund immediately and assist them with disabling auto-renewal or closing the account. If the charge occurred after 30 days (which is technically impossible for a *new* renewal charge, but refers to cases where the renewal notification was ignored), the standard rules apply based on the transaction date.
*   宁**Situation B: Organizational Changes or Low Usage.** A customer requests a refund four months into their annual term because their company downsized, changed software stacks, or simply did not use Tasklane.
    *   *Handling:* Empathize with their business situation, but firmly decline the refund due to the expiration of the 30-day window. Reiterate that after 30 days annual subscriptions are not refundable, including partial or pro-rata refunds. Pivot the conversation to offering cancellation of their renewal so they will not be billed next year, while emphasizing that their plan stays active until the end of the term.
*   **Situation C: Accidental Double Purchase.** A customer mistakenly purchases two annual plans instead of one.
    *   *Handling:* Treat the secondary accidental transaction as eligible for a full refund regardless of minor timing variations, provided it is identified promptly, as this is a billing error rather than a standard refund request. Coordinate with the billing tier leads if gateway limits require specialized intervention.

### 5. Example Phrasing for Support Agents

Agents must maintain a professional, empathetic, and firm tone. Below are approved templates for responding to customers:

#### Example 1: Approving a refund within the 30-day window
> "Hello [Customer Name], thank you for reaching out. I have reviewed your account and confirmed that your annual plan was purchased within the last 30 days. As requested, I have processed a full refund to your original payment method. Please allow a few business days for the funds to appear on your statement. While your subscription is now canceled, we appreciate you giving Tasklane a try."

#### Example 2: Declining a refund after the 30-day window and offering renewal cancellation
> "Hello [Customer Name], thank you for getting in touch with us. I understand you are requesting a refund for your annual subscription. Because your purchase was made more than 30 days ago, our policy states that annual subscriptions are not refundable, and we cannot offer partial or pro-rata refunds after this period. 
> 
> However, I want to ensure you are not caught off guard by future billings. I would be happy to cancel your renewal right now. Your plan stays active until the end of the term, meaning you and your team will maintain full access to Tasklane for all the time you have already paid for, and you will not be automatically billed again next year. Please let me know if you would like me to proceed with canceling your future renewal."


## 3.3 Non-refundable items

### 1. Policy Rule
Tasklane maintains a clear and equitable policy regarding the non-refundable nature of specific system add-ons, credits, and professional services. While our general subscription terms provide allowances for standard refunds, certain transactional components involve immediate resource allocation, third-party delivery costs, or dedicated labor that cannot be reversed or reclaimed once utilized. 

The application of this policy governs three distinct categories within the Tasklane ecosystem:
*   Add-on purchases, including extra storage and SMS notification credits, are strictly non-refundable once used.
*   Unused SMS credits qualify for a refund only if the request is made within 14 days of purchase.
*   Fees assessed for professional services, such as onboarding and training, are non-refundable once the session took place.

Support agents must evaluate each customer inquiry regarding these items against these criteria before escalating or processing any financial adjustments in the billing dashboard.

### 2. Underlying Reasoning
The operational rationale behind classifying these items as non-refundable centers on resource consumption and service delivery. When a customer allocates extra storage or consumes SMS notification credits, Tasklane immediately incurs infrastructure, bandwidth, and telecommunication carrier expenses. Because these digital resources are expended in real-time to support the customer's workspace operations, they cannot be returned to inventory. 

Similarly, professional services represent dedicated, highly specialized human capital. Once an onboarding or training session takes place, the expert time, preparation, and delivery have been fully expended. Protecting Tasklane against post-service refund requests ensures that our consultants and trainers are compensated fairly for completed engagements. 

Conversely, the exception provided for unused SMS credits reflects our commitment to customer fairness. If a customer purchases SMS notification credits in error and does not consume them, and they reach out within 14 days of purchase, Tasklane can safely credit the account without absorbing unrecoverable telecommunication costs.

### 3. Step-by-Step Procedure for Support Agents
When a customer contacts Tasklane Support requesting a refund for an add-on, SMS credit balance, or professional service fee, agents must adhere strictly to the following workflow:

1.  **Verify the Transaction and Usage:** Open the customer’s account in the billing management system. Locate the specific invoice or transaction ID associated with the refund request.
2.  **Check the Timeline:** Review the purchase date of the item to determine if it falls within the allowable window for unused items.
3.  **Evaluate Consumption Status:** 
    *   For extra storage: Check if the storage capacity has been utilized within the workspace.
    *   For SMS notification credits: Check the current credit balance against the original purchased amount to determine if any portion has been consumed.
    *   For professional services (onboarding, training): Check the CRM or support notes to confirm the exact date and time the session took place.
4.  **Determine Eligibility:**
    *   *Eligible:* Unused SMS credits purchased within 14 days. Proceed to step 5a.
    *   *Ineligible:* Used add-on purchases (extra storage, SMS credits), unused SMS credits past 14 days, or professional services where the session took place. Proceed to step 5b.
5.  **Execute the Action:**
    *   *5a (Eligible):* Process the refund for the unused SMS credits through the billing system, returning the funds to the original payment method, and notify the customer of the successful credit removal and refund.
    *   *5b (Ineligible):* Deny the refund request politely, clearly citing the policy parameters regarding consumption or service completion.
6.  **Document the Interaction:** Log all findings, system checks, and the final outcome in the support ticket notes for audit tracking.

### 4. Typical Customer Situations and Edge Cases

#### Situation A: The Accidental SMS Purchase
A customer purchases a bundle of SMS notification credits, realizes they bought the wrong tier, and contacts support the next day without having sent any messages. 
*   *Resolution:* Because the SMS credits are completely unused and the request is made within 14 days of purchase, the agent approves the refund in full.

#### Situation B: Partial SMS Usage
A customer purchases SMS notification credits, uses a fraction of them to send campaign alerts, and then requests a full refund for the remaining bundle because campaign performance was unsatisfactory.
*   *Resolution:* Add-on purchases, including SMS notification credits, are non-refundable once used. The agent must decline the refund for the used portion, though they may explain the policy regarding the remaining balance if it is still within the timeframe (noting that partial refunds on partially used bundles are generally restricted, or processing a refund strictly for the untouched portion if system capabilities allow, provided the initial purchase date constraint is met. *Note:* If any part of the bundle is used, the rule states "once used", meaning mixed bundles require careful handling. If the item overall has been touched, standard practice treats the consumed portion as non-refundable).

#### Situation C: Extra Storage Utilization
A customer upgrades their workspace with extra storage to upload large project files. A week later, they decide to downgrade and demand a refund for the storage add-on fee.
*   *Resolution:* Because the extra storage was provisioned and utilized by the workspace, the add-on purchase is non-refundable. The agent denies the refund and assists the customer with scheduling the add-on cancellation for the next billing cycle.

#### Situation D: Disputed Professional Services
A customer attends an onboarding or training session with a Tasklane specialist. Afterward, they express dissatisfaction with the tips provided and request a refund of the professional services fee.
*   *Resolution:* Fees for professional services, such as onboarding and training, are non-refundable once the session took place. The agent denies the refund and offers to schedule a follow-up consultation or provide supplemental documentation to address the customer's specific workflow concerns.

#### Edge Case: Rescheduled Professional Services
A customer pays for onboarding, but the session has not yet taken place because it was rescheduled for a future date. The customer requests a refund prior to the session occurring.
*   *Resolution:* Since the session has not yet taken place, the restriction "once the session took place" does not apply. The agent may coordinate a cancellation and refund or reschedule the session according to the customer's preference.

### 5. Example Phrasing for Agents

#### Approving an Eligible Refund (Unused SMS Credits within 14 Days)
> "Hello [Customer Name], 
> 
> Thank you for reaching out to Tasklane Support. I have reviewed your account regarding the SMS notification credits purchased on [Date]. I can see that these credits remain entirely unused and that your request falls within our 14-day evaluation window. 
> 
> I have successfully processed a full refund for this purchase to your original payment method. You should see the funds reflected in your account within your bank's standard processing timeframe. Please let us know if you need assistance purchasing the correct credit tier for your workspace."

#### Denying an Ineligible Refund (Used Add-on / Completed Professional Services)
> "Hello [Customer Name], 
> 
> Thank you for contacting Tasklane Support. I understand you are requesting a refund for your recent [extra storage add-on / onboarding session]. 
> 
> Per our support policies, add-on purchases like extra storage are non-refundable once used, and fees for professional services such as training are non-refundable once the session has taken place. Because our team delivered the session on [Date] / your workspace actively utilized the storage capacity, we are unable to issue a refund for this transaction. 
> 
> We remain committed to helping you maximize your workspace efficiency. If you have any further questions about configuring your current setup, please let us know and we will be happy to assist."


## 3.4 Refund exceptions and approvals

### Rule and Policy Overview

The primary objective of Tasklane's billing operations is to maintain fairness, consistency, and compliance with our stated terms of service. Our standard refund windows are designed to cover the vast majority of customer billing inquiries and unexpected account changes. However, Tier-1 and Tier-2 Support agents will occasionally encounter scenarios where a customer requests a refund outside of these standard parameters. 

To maintain financial integrity and operational control, any refund outside the standard refund windows requires approval from a Support Team Lead. Support agents are strictly prohibited from issuing or authorizing out-of-policy refunds autonomously. Furthermore, agents must not promise an exception refund before approval; they may only say the request has been escalated. Team Leads respond to exception requests within 2 business days.

### Reasoning

Enforcing a strict approval gate for non-standard refunds protects Tasklane from financial leakage and prevents inconsistent customer experiences. If individual agents were permitted to grant out-of-policy refunds at their discretion, it would create internal auditing vulnerabilities, encourage policy circumvention by customers, and lead to inequitable treatment across our user base. Requiring Support Team Lead oversight ensures that every exception is evaluated against business precedent, account history, and valid extenuating circumstances. Additionally, strictly regulating agent phrasing prevents the creation of binding verbal commitments that cannot be honored, thereby mitigating customer frustration and managing expectations appropriately.

### Step-by-Step Procedure for Support Agents

When a customer requests a refund that falls outside the standard refund windows, support agents must execute the following protocol:

1. **Acknowledge and Validate:** Review the customer’s billing history and identify the specific transaction in question. Acknowledge the customer's message promptly, demonstrating empathy and active listening without making any commitments regarding the outcome.
2. **Identify the Policy Deviation:** Confirm that the request indeed falls outside the standard refund windows. Do not debate the standard policy with the customer; simply note that the request requires special review.
3. **Draft the Internal Escalation:** Gather all relevant context, including the account ID, transaction date, invoice amount, customer reasoning, and any pertinent ticket history. Submit this information to the Support Team Lead queue following internal routing protocols.
4. **Communicate Escalation to the Customer:** Reply to the customer using approved phrasing only. Explicitly state that the request has been escalated for specialized review. Do not use words like "guarantee," "definitely," "approve," or "sure."
5. **Monitor the Timeline:** Ensure the customer understands the response window. Team Leads respond to exception requests within 2 business days. If the Team Lead has not provided a decision by the end of this window, post an internal reminder in the escalation channel.
6. **Execute the Decision:** 
   * If approved by the Team Lead, process the refund through the billing dashboard, add an internal audit note to the CRM, and notify the customer of the successful processing.
   * If denied by the Team Lead, draft a polite, professional message communicating the final decision based on leadership review, ensuring no false hopes are maintained.

### Typical Customer Situations and Edge Cases

Support agents frequently encounter complex scenarios that test the boundaries of standard policy. Understanding these edge cases ensures consistent handling:

* **The "Unused Account" Argument:** A customer realizes months after renewal that their team stopped using Tasklane, and they request a full refund for the entire billing cycle because no licenses were actively utilized. Because this falls outside the standard refund windows, the agent must escalate the request to a Support Team Lead.
* **Billing Errors Due to Downtime or Outages:** A customer experiences a severe service disruption and demands a refund for the current billing period. While standard refund windows normally apply, widespread service impacts often warrant leadership review for potential billing adjustments. The agent must escalate the request and await a ruling.
* **Missed Renewal Notifications:** A customer claims they did not receive the automatic renewal notification and missed the standard cancellation window by a small margin. Although the request technically sits outside the standard refund windows, it represents a common candidate for exception review. The agent must not grant the refund directly, but must escalate it to a Support Team Lead.
* **Unauthorized Internal Purchases:** An employee who lacked administrative authority purchased an upgraded plan or added seats without company authorization. The finance department contacts Tasklane requesting an immediate refund outside the standard windows. The agent must collect the corporate verification details and escalate the case to leadership.

### Example Phrasing for Support Agents

Agents must maintain strict adherence to approved communication guidelines when handling exception requests. Below are examples of compliant versus non-compliant phrasing.

* **Compliant Phrasing (Required):**
  > *"Thank you for providing the details regarding your billing situation. Because your request falls outside our standard refund windows, I cannot process this refund directly. However, I have escalated your request to a Support Team Lead for a thorough review. Team Leads respond to exception requests within 2 business days, and I will follow up with you as soon as I have an update."*

* **Compliant Phrasing (Follow-up after escalation):**
  > *"Thank you for your patience while my leadership team reviewed your account. I have received approval from my Support Team Lead to issue this exception refund. Please allow a few business days for the funds to reflect on your original payment method."*

* **Non-Compliant Phrasing (Strictly Prohibited):**
  > *"Don't worry about being outside the refund window; I’m sure my manager will approve this for you. I'll get your refund processed shortly."*
  *(Violation: The agent is promising an exception before approval.)*

* **Non-Compliant Phrasing (Strictly Prohibited):**
  > *"We usually don't do this, but I'll make an exception and approve this refund for you right now."*
  *(Violation: Agents must not promise or grant exception refunds without Team Lead approval.)*


## 3.5 Chargebacks

### Policy Overview
A chargeback occurs when a cardholder contacts their issuing bank to reverse a payment made to Tasklane. This action bypasses our normal billing, cancellation, and refund workflows. While chargebacks are a recognized mechanism for resolving fraudulent transactions, they are frequently used as a shortcut for subscription cancellations or out-of-policy refund requests. 

When a chargeback is initiated, the financial institution places provisional funds into dispute, incurring administrative overhead, processing risks, and direct costs for Tasklane. To protect the platform's financial integrity and ensure fair resource allocation, strict operational procedures must be followed by all Support agents upon notification of a payment dispute. 

It is the policy of Tasklane that if a customer opens a chargeback, the workspace is suspended until the dispute is resolved. This suspension protects company resources from being utilized while the transaction value is contested. Furthermore, agents should encourage customers to contact support before opening a chargeback, ensuring that billing inquiries are handled through direct communication channels rather than adversarial banking disputes. Finally, to deter fraudulent or frivolous chargeback claims, a chargeback fee of EUR 15 is charged if the dispute is decided in Tasklane's favour.

---

### Reasoning and Business Impact
The decision to suspend a workspace immediately upon the initiation of a chargeback is rooted in financial risk mitigation. Providing continuous access to a SaaS workspace while the underlying subscription fee is under dispute exposes Tasklane to unrecoverable service costs. Suspending the workspace signals to the customer that the active subscription status is directly tied to the contested payment.

Encouraging customers to utilize support channels before involving their bank is vital for customer retention and operational efficiency. Many chargebacks arise from misunderstandings regarding automatic renewals, unread cancellation policies, or lack of awareness about direct refund options. By resolving these matters internally, we preserve the customer relationship and avoid unnecessary banking fees. 

The implementation of the chargeback fee of EUR 15 if the dispute is decided in Tasklane's favour covers a portion of the administrative and processing costs levied by payment processors when a merchant must defend a valid transaction. It reinforces the validity of our Terms of Service, which state that users must reach out to our billing team prior to initiating bank-level interventions.

---

### Step-by-Step Support Procedure

When an agent is alerted to a chargeback or handles a customer inquiry regarding a pending dispute, the following procedure must be executed precisely:

1. **Verify Dispute Notification:** Check the payment gateway dashboard to confirm the charge of a disputed transaction and identify the affected Tasklane account and workspace identifier.
2. **Check Workspace Status:** Confirm that the system has automatically suspended the workspace. If the system has failed to automate this action, manually update the workspace status to "Suspended" in the internal admin panel.
3. **Review Transaction History:** Gather all relevant logs, including the user's initial purchase timestamp, terms of service acceptance logs, invoice delivery confirmations, and any prior communication between the customer and Support.
4. **Compile Documentation for Finance:** Package the gathered logs, terms of service agreements, and proof of service delivery into the designated internal compliance format and submit it to the Finance team to contest the chargeback with the payment processor.
5. **Respond to the Customer:** Send a formal, polite, and firm notification to the customer explaining the workspace suspension, reiterating company billing policies, and outlining the financial implications of the ongoing dispute.

---

### Typical Customer Situations and Edge Cases

#### Situation A: The Unaware Customer
A customer notices a recurring subscription charge on their bank statement, does not recognize the company name or forgot they subscribed, and immediately files a chargeback with their bank without contacting Tasklane. 
* **Handling:** Once the bank notification arrives, the workspace is suspended. When the customer contacts support wondering why their workspace is locked, the agent must explain that a formal payment dispute was registered, resulting in the automated suspension. The agent should educate the customer on our communication channels, noting that agents should encourage customers to contact support before opening a chargeback for any future billing clarifications.

#### Situation B: The Lost Dispute and Fee Application
A customer files a chargeback claiming unauthorized use, but our internal logs prove the account was actively used by the cardholder throughout the billing period. The payment processor rules in favour of Tasklane.
* **Handling:** Upon receiving the win notification from the payment processor, the Finance team confirms the outcome. In accordance with our financial policy, a chargeback fee of EUR 15 is charged if the dispute is decided in Tasklane's favour. The support agent notifies the customer of the resolved dispute, applies the fee to their account balance, and informs them that the workspace will remain suspended until both the original disputed amount and the fee are fully settled.

#### Situation C: Customer Wants to Drop the Dispute Directly
A customer contacts support stating they accidentally filed a chargeback through their mobile banking app instead of emailing us, and they wish to withdraw the dispute immediately to restore their access.
* **Handling:** The agent should provide clear instructions on how the customer can contact their bank to cancel or withdraw the chargeback. The agent must inform the customer that while we appreciate their proactive outreach, the workspace cannot be unsuspended until the payment gateway officially confirms that the chargeback has been dropped and the disputed funds are released back to Tasklane.

---

### Example Phrasing for Agents

#### Informing a Customer of Suspension Due to a Chargeback
> "Hello [Customer Name],
> 
> We have received notification from our payment processor that a chargeback has been initiated for your recent Tasklane invoice. In accordance with our billing policies, if a customer opens a chargeback, the workspace is suspended until the dispute is resolved. 
> 
> We always strive to resolve billing questions quickly and fairly. Moving forward, agents should encourage customers to contact support before opening a chargeback so we can assist you directly. If you wish to resolve this matter or withdraw the dispute with your bank, please let us know how we can help you."

#### Notifying a Customer Regarding a Won Dispute and Fee Application
> "Hello [Customer Name],
> 
> We are writing to inform you that the payment dispute regarding your Tasklane subscription has been reviewed by the financial institutions and decided in Tasklane's favour. 
> 
> Because the dispute was resolved in our favour, a chargeback fee of EUR 15 is charged to your account, alongside the contested transaction amount. Your workspace will remain suspended until these balances are successfully settled. Please reach out if you have any questions regarding the status of your account."


## 4.1 Cancellation

### 1. Rule Explanation

The Tasklane cancellation policy governs how workspace subscriptions are terminated and ensures a transparent, predictable offboarding experience for our customers while protecting recurring revenue operations. Under this policy, customers can cancel their subscription at any time directly through the platform interface by navigating to **Settings > Billing**. 

Upon initiating a cancellation, the subscription remains fully active until the conclusion of the current billing period. Workspace access, data integrity, and premium features are preserved without interruption for the remainder of the paid duration. Tasklane does not levy cancellation penalties, nor does the system accelerate the expiration of the current billing cycle upon request. 

To maintain account security and prevent unauthorized disruptions to billing structures, strict permissions govern who may execute this action. Only the designated workspace owner or a designated billing admin possesses the authorization to cancel a subscription. Support agents must verify the identity and role of any user requesting assistance with cancellation to ensure compliance with this access control protocol.

Furthermore, cancellation of a subscription is strictly prospective and does not trigger an automatic refund. The cancellation process merely stops the recurring renewal for subsequent billing cycles. Financial restitution for the current or past billing periods is governed exclusively by separate terms and does not occur as a standard outcome of cancelling a subscription. Specifically, cancellation does not trigger a refund except within the refund windows of sections 3.1 and 3.2.

---

### 2. Underlying Reasoning

The operational reasoning behind this policy rests on three core pillars: user autonomy, revenue predictability, and fraud mitigation. 

First, empowering users to cancel autonomously via **Settings > Billing** reduces friction and honors modern SaaS expectations regarding user control. Customers should never feel trapped in a subscription or forced to interact with support solely to terminate future billing. 

Second, allowing access to continue until the end of the current billing period respects the exchange of value already transacted. The customer has paid for a specific block of time; maintaining access through that period fulfills our service obligation and eliminates the administrative burden of calculating prorated manual credits or partial refunds for unused days.

Third, restricting cancellation privileges strictly to the workspace owner and billing admins protects organizations from unauthorized disruptions caused by unauthorized team members, disgruntled standard users, or compromised accounts. Unauthorized cancellations could lead to unexpected downtime, loss of premium feature access, and data archiving protocols that disrupt business operations. 

Finally, decoupling cancellation from automatic refunds prevents financial discrepancies and ensures that refund requests are handled deliberately through the appropriate designated channels and timeframes, rather than conflating the cessation of future billing with the reversal of past charges.

---

### 3. Step-by-Step Procedure for Support Agents

When a customer contacts support regarding the cancellation of their Tasklane workspace, agents must execute the following step-by-step workflow:

1. **Verify User Identity and Permissions:**
   * Confirm the identity of the user reaching out via support channels.
   * Check the user's role within the Tasklane workspace. Verify that the user is either the workspace owner or a billing admin.
   * *If the user is a standard member or guest:* Politely inform them that security protocols require a workspace owner or billing admin to perform this action. Offer to guide them on how to request that their internal administrator handle the cancellation.

2. **Direct the User to the Self-Service Portal:**
   * Instruct the user to log into their Tasklane account.
   * Guide them to navigate to **Settings > Billing**.
   * Direct them to locate the subscription management section and select the option to cancel the subscription.

3. **Clarify Effective Dates and Access:**
   * Reassure the user that once they confirm the cancellation in **Settings > Billing**, their workspace and all associated features will remain fully active until the end of the current billing period.
   * Explicitly communicate that no further charges will occur after this period concludes.

4. **Address Refund Inquiries (If Applicable):**
   * If the customer asks if cancelling will result in money being returned to them, state clearly that cancellation does not trigger a refund.
   * Review the timing of the original purchase against the guidelines set forth in the refund windows of sections 3.1 and 3.2 to determine if a separate refund request can be evaluated.

5. **Document the Interaction:**
   * Log the support interaction in the CRM, noting whether the user successfully navigated to **Settings > Billing** or if additional guidance was provided.

---

### 4. Typical Customer Situations and Edge Cases

#### Scenario A: The Standard Self-Service Cancellation
* **Situation:** A workspace owner decides to stop using Tasklane and navigates to **Settings > Billing** independently. They complete the workflow and ask support via email if they will lose access immediately.
* **Resolution:** The agent confirms that the cancellation was registered successfully and reassures the customer that access will continue uninterrupted until the end of the current billing period.

#### Scenario B: The Non-Admin Request
* **Situation:** A team member who holds a standard member role emails support demanding that the workspace subscription be cancelled immediately.
* **Resolution:** The agent identifies that the user lacks the required permissions. The agent explains that only the workspace owner or a billing admin can cancel a subscription, and advises the user to contact their internal administrator to execute the cancellation in **Settings > Billing**.

#### Scenario C: Misunderstanding Refunds Upon Cancellation
* **Situation:** A workspace owner cancels their subscription through **Settings > Billing** mid-way through their billing period and immediately opens a support ticket demanding a refund for the remaining unused days.
* **Resolution:** The agent explains that cancellation takes effect at the end of the current billing period and does not trigger a refund. The agent then checks the original transaction date against the criteria outlined in the refund windows of sections 3.1 and 3.2 to see if an eligible refund window applies. If the window has passed, the agent politely denies the refund request while confirming that access remains active through the paid period.

---

### 5. Example Phrasing for Support Agents

#### Directing to Self-Service:
> "Hello [Customer Name], I understand you would like to cancel your Tasklane subscription. You can easily manage this yourself at any time by logging into your account, navigating to **Settings > Billing**, and selecting the option to cancel. Please note that only the workspace owner or a billing admin has the permissions required to complete this step."

#### Explaining Effective Dates:
> "I can confirm that your cancellation request has been successfully processed through **Settings > Billing**. Your subscription will remain fully active until the end of your current billing period, after which no further charges will be applied to your account."

#### Addressing Refund Expectations:
> "I see that you have completed the cancellation process in **Settings > Billing**, and your access will continue through the end of your current billing period. Please keep in mind that cancellation does not trigger a refund. However, I can review your account against the refund windows of sections 3.1 and 3.2 to see if your initial purchase qualifies for a separate refund request."

#### Refusing Unauthorized Requests:
> "Thank you for reaching out to Tasklane Support. For security purposes, subscription changes—including cancellations—can only be performed by the workspace owner or a billing admin within **Settings > Billing**. Could you please coordinate with your workspace administrator to complete this action, or have them reach out to us directly?"


## 4.2 Data retention after cancellation

### 1. Rule Explanation
When a customer decides to cancel their subscription to Tasklane, their workspace does not vanish instantly, nor is it locked away permanently without recourse. The Tasklane platform enforces a strict data retention and grace period policy designed to balance system resource management with customer data security and business continuity. 

After a workspace cancellation takes effect, all workspace data is kept for 60 days in read-only mode. During this 60-day window, the designated workspace owner retains the capability to access the workspace solely to reactivate the workspace or export the data. Once this 60-day period expires, the data is permanently deleted from all active and backup storage tiers and cannot be restored under any circumstances. Support agents must strictly adhere to these timelines and communicate them clearly and empathetically to customers inquiring about their post-cancellation status.

### 2. Policy Reasoning
This policy is established for several critical operational, legal, and technical reasons:
* **Resource Optimization:** Maintaining inactive workspaces indefinitely incurs significant storage, database, and infrastructure costs. A defined retention window allows Tasklane to reclaim system resources responsibly.
* **Customer Grace Period:** Cancellations often happen due to administrative oversights, budget reallocations, or transient business changes. Providing a 60-day window ensures that customers who realize they need their historical data or wish to reverse their cancellation have ample opportunity to do so without immediate penalty.
* **Data Privacy and Compliance:** Retaining user data indefinitely after a contract termination violates data minimization principles and various global privacy regulations. Permanent deletion after a finite, predictable period ensures Tasklane remains compliant with data protection standards.
* **Technical Finality:** Setting a hard limit on data recovery prevents endless internal escalations and unrealistic customer expectations regarding data retrieval from long-term archives.

### 3. Step-by-Step Procedure for Support Agents
When a customer contacts support regarding data access, workspace reactivation, or data retrieval following a cancellation, agents must follow this sequential procedure:

1. **Verify Workspace Status and Ownership:**
   * Locate the customer account in the internal admin tool using their email address or workspace ID.
   * Confirm that the workspace is indeed in the post-cancellation state and check the exact number of days remaining in the retention window.
   * Verify that the incoming requester is authenticated as the designated **workspace owner**. (Note: Non-owner members cannot reactivate workspaces or trigger bulk exports).

2. **Assess the Current Phase of the 60-Day Window:**
   * **If within the 60-day read-only window:** Inform the customer that their data is intact, secure, and accessible in read-only mode.
   * **If the 60 days have passed:** Inform the customer that the workspace and all associated data have been permanently deleted from Tasklane servers and cannot be recovered.

3. **Guide the Customer Based on Their Objective:**
   * **For Reactivation:** Instruct the workspace owner to log into their Tasklane account, navigate to the billing or subscription settings within the read-only workspace, and complete the reactivation process by updating their payment details.
   * **For Data Export:** Instruct the workspace owner to log into the read-only workspace and utilize the built-in export tools to download their historical project boards, tasks, and attachments. 

4. **Document the Interaction:**
   * Log all steps, customer communications, and outcomes in the support ticketing system under the appropriate category.

### 4. Typical Customer Situations and Edge Cases

#### Situation A: The Panic-Stricken Customer (Within the Window)
A customer contacts support panicking because they canceled their subscription last week and can no longer edit tasks or assign projects to team members. They fear their historical project planning is lost forever.
* **Resolution:** The agent reassures the customer, explains that the workspace is operating in read-only mode for their safety, and guides them on how to either export their data or reactivate the workspace to resume full functionality.

#### Situation B: The Non-Owner Requesting an Export
A regular team member (not the workspace owner) reaches out asking for a complete data export of a canceled workspace because the original owner has left the company.
* **Resolution:** The agent explains that security protocols dictate that only the designated workspace owner can manage billing, reactivation, or workspace-wide data exports. The agent must guide the organization on how to establish ownership transfer protocols if feasible, or inform them of the limitations regarding non-owner permissions.

#### Situation C: The Late Inquiry (After the Window)
A customer contacts support requesting access to a workspace that was canceled several months ago, well beyond the standard retention period. They urgently need past project records for an audit.
* **Resolution:** The agent must firmly yet politely inform the customer that after 60 days, the data is permanently deleted and cannot be restored. The agent should express regret for any inconvenience but clearly reiterate that no internal backups or administrative overrides exist to reverse this deletion.

### 5. Example Phrasing for Agents

#### Informing a customer about the read-only status and export/reactivation options:
> "Hello [Customer Name], 
> 
> I understand you have questions regarding your recent cancellation of the [Workspace Name] workspace. Please rest assured that your workspace data is kept for 60 days in read-only mode. 
> 
> During these 60 days, as the workspace owner, you can log in at any time to reactivate the workspace if you wish to resume your subscription, or you can use our built-in tools to export all of your data. Please let me know if you need any assistance locating the export options!"

#### Explaining the permanent deletion rule after the expiration of the window:
> "Hello [Customer Name], 
> 
> Thank you for reaching out to Tasklane support. I have looked into the status of the [Workspace Name] workspace. Because the cancellation took place more than 60 days ago, please note that after 60 days the data is permanently deleted and cannot be restored. 
> 
> Because our systems automatically purge this information to protect your privacy and adhere to our data retention policies, we unfortunately have no way to retrieve or recover these records. I sincerely apologize for any inconvenience this may cause your team."


## 4.3 Retention offers

### Rule and Policy Overview

When a customer expresses an intent to cancel their Tasklane subscription, support agents must handle the interaction with care, empathy, and strict adherence to internal escalation boundaries. The primary objective of the Support team during a cancellation request is to understand the customer's underlying motivation, provide immediate technical or account assistance where appropriate, and determine whether a non-financial alternative can resolve their current challenges. 

It is the official policy of Tasklane that retention offers—such as custom pricing adjustments, promotional discounts, or tailored contract modifications—are strictly reserved for and made exclusively by the Customer Success team. Support agents are explicitly prohibited from making retention offers, extending discounts, or negotiating financial terms under any circumstances. Attempting to negotiate financial retention terms directly as a support agent creates compliance risks and inconsistencies across customer accounts.

However, support agents are empowered to offer operational alternatives that do not involve financial negotiations. Specifically, support agents may offer to pause the subscription instead of cancelling. This provides customers who are experiencing a temporary business slowdown, seasonal hiatus, or short-term project delay with a viable path to retain their data and workspace integrity without incurring ongoing subscription costs.

### Reasoning

The operational separation between the Support team and the Customer Success team ensures that financial decisions are managed by personnel equipped with the appropriate account analytics and authorization metrics. Handing off financial discussions to Customer Success protects Tasklane’s revenue integrity and ensures that customers receive structured, high-value consultations regarding their utilization of Tasklane. 

Conversely, empowering support agents to offer a subscription pause provides an immediate, frictionless solution for customers who do not necessarily want to leave Tasklane permanently, but simply need temporary relief. By offering a pause, support agents can successfully retain accounts that might otherwise be lost due to short-term budgetary constraints or temporary operational pauses, thereby improving overall customer lifetime value while maintaining strict adherence to company authorization limits.

### Step-by-Step Procedure for Support Agents

When a customer contacts support requesting a cancellation, agents must follow this structured procedure:

1. **Acknowledge and Empathize:** Respond to the customer promptly. Acknowledge their request to cancel without being defensive. Express a sincere desire to understand what led to this decision.
2. **Diagnose the Root Cause:** Ask open-ended questions to identify why the customer is leaving. Common reasons include a lack of current projects, budget reviews, or temporary team restructuring. 
3. **Assess Eligibility for Retention Offers:** 
   * If the customer's motivation is strictly financial or requires a pricing concession, do **not** attempt to negotiate. Instead, inform the customer that you are connecting them with the Customer Success team, who can review their account and discuss available options. Seamlessly transfer or escalate the ticket to the Customer Success queue.
   * If the customer indicates a temporary lull in work, a seasonal shutdown, or a short-term need to reduce overhead without losing their workspace configuration, proceed to step four.
4. **Offer the Pause Alternative:** Explain the pause policy to the customer as a flexible alternative to permanent cancellation. Clearly articulate how pausing affects their workspace.
5. **Execute the Pause (If Accepted):** If the customer agrees to pause their subscription, apply the pause configuration to their account in accordance with the system guidelines. Ensure the workspace state is updated to reflect the agreed-upon duration.
6. **Confirm and Close:** Send a confirmation message outlining the details of the pause, when billing will automatically resume, and how to reactivate the workspace early if needed. If the customer declines the pause and insists on immediate cancellation, process the cancellation request according to standard account termination protocols.

### Typical Customer Situations and Edge Cases

#### Situation A: The Seasonal Business
A customer running a fiscal-year-end project management cycle states they will not be using Tasklane for the next quarter, but intend to return next season. 
* **Handling:** This is an ideal scenario for a subscription pause. The agent explains that instead of deleting data and cancelling entirely, the workspace can be paused, saving them the administrative overhead of rebuilding their setup later.

#### Situation B: The Budget Reduction Request
A customer states they love Tasklane but their department budget was cut, and they ask if support can offer a discount to keep them on board.
* **Handling:** The support agent must recognize that a discount constitutes a retention offer. The agent must decline to make a financial offer, explain that such requests are handled by the Customer Success team, and escalate the ticket accordingly. The agent may still mention the subscription pause as an immediate operational option while the Customer Success review is pending.

#### Edge Case: Repeat Pause Requests
A customer reaches out requesting a second pause for their workspace within the same annual cycle.
* **Handling:** Agents must verify the account's historical pause status. A subscription can be paused once per year for up to 3 months; paused workspaces are read-only and not billed. If the account has already utilized its pause allotment for the current year, the agent must inform the customer of this limit and explain that further pauses are unavailable, while offering the option to proceed with cancellation or maintain the active subscription.

### Example Phrasing for Support Agents

Agents should utilize clear, professional language when discussing cancellation alternatives and escalation paths. Below are approved phrasing examples for common scenarios:

* **When introducing the pause option:**
  > "I completely understand that your team has a slower period coming up and you are looking to reduce overhead. Instead of cancelling your account and losing your workspace history, I can offer to pause your subscription. A subscription can be paused once per year for up to 3 months; paused workspaces are read-only and not billed. Your data will remain safely stored, and billing will automatically pause until you are ready to resume work."

* **When handling a request for a discount or financial concession:**
  > "Thank you for sharing your budget concerns with us. While I am not authorized to provide pricing adjustments or retention offers directly from the Support team, I want to make sure your request is reviewed properly. I am going to connect you with our Customer Success team, who specializes in tailoring account arrangements, and they will reach out to discuss what options may be available for your workspace."

* **When addressing the pause limit edge case:**
  > "I see that your workspace has already utilized its scheduled pause for this annual cycle. Because a subscription can be paused once per year for up to 3 months, I am unable to apply another pause to this account at this time. We can either keep your subscription active as-is, or I can assist you with processing your cancellation request today."


## 5.1 Login and password reset

### Rule and Policy Statement

Authentication security is a critical pillar of the Tasklane platform architecture. To protect user data and ensure enterprise-grade security compliance, Tasklane enforces strict protocol regarding account access, authentication failures, and credential recovery. 

Under no circumstances may support agents ask for, store, transmit, or accept a customer's password. Tasklane support agents are technically incapable of manually resetting a password on behalf of a user. Instead, agents are strictly limited to triggering a new automated password reset email through the system backend. 

To safeguard accounts against unauthorized access and brute-force attacks, the Tasklane platform automatically enforces specific threshold limits. After 5 failed login attempts, the target account is locked for 15 minutes. When a user requests a credential recovery mechanism, password reset links are valid for 30 minutes. Agents must strictly adhere to these parameters when advising customers.

---

### Reasoning

The primary motivation behind these policies is security posture and data integrity. By prohibiting support agents from handling or resetting passwords directly, Tasklane eliminates internal vectors for social engineering attacks and credential compromise. Customers are assured that their authentication credentials remain exclusively known to them. 

The automated lockout and token expiration rules are designed to balance user convenience with robust defensive measures against automated cyber threats. Enforcing an account lockout after 5 failed login attempts prevents malicious actors from continuously guessing credentials via brute-force scripts. Similarly, limiting password reset links to be valid for 30 minutes minimizes the window of vulnerability should an unauthorized third party gain access to a user’s inbox.

---

### Step-by-Step Procedure for Support Agents

When a customer contacts Tasklane Support regarding login troubles or password recovery, agents must follow this standardized procedure:

1. **Verify Customer Identity:** Confirm the identity of the user reaching out by verifying their registered email address and associated organization details in the Tasklane administration console.
2. **Diagnose the Issue:** Determine whether the user is experiencing a general login error, an account lockout, or a missing password reset email.
3. **Address Account Lockouts:** If the user states they are locked out due to multiple incorrect attempts, inform them that after 5 failed login attempts the account is locked for 15 minutes. Advise the user to wait out the duration before attempting to log in again.
4. **Trigger Password Reset:** If the user requires a new password, inform them that support agents cannot reset a password on behalf of a customer; they can only trigger a new reset email. Initiate the system-generated reset email from the administrative tools.
5. **Set Expiration Expectations:** Remind the user that password reset links are valid for 30 minutes, and instruct them to complete the process within that timeframe.
6. **Troubleshoot Delivery Issues:** If the user does not receive the automated email, instruct them to check their spam or junk folders, or coordinate with their internal IT department to whitelist Tasklane domain addresses.

---

### Typical Customer Situations and Edge Cases

#### Situation 1: The Impatient Locked-Out User
A customer contacts support panicking because they entered their password incorrectly several times and cannot access their account right before a major team deadline.
* **Agent Handling:** Empathize with the user's urgency, but firmly explain the platform's security policy. Inform them that after 5 failed login attempts the account is locked for 15 minutes, and that the system will automatically restore access once the time elapses. Do not attempt to bypass this restriction, as technical overrides do not exist.

#### Situation 2: The Direct Request for a Manual Password
A frustrated user writes into support asking the agent to "just type in a temporary password" for them so they can log in immediately.
* **Agent Handling:** Politely decline the request by citing security compliance. State clearly that support agents never ask for or accept a customer's password, nor can they manually assign one. Offer to trigger the automated recovery process instead.

#### Situation 3: Expired Reset Link
A user receives the password reset email, gets distracted by other tasks, and clicks the link an hour later, resulting in an "Invalid or Expired Link" error message.
* **Agent Handling:** Explain that password reset links are valid for 30 minutes for security purposes. Reassure the user, inform them that you are triggering a fresh request, and advise them to complete the form promptly upon receipt of the new email.

#### Edge Case: Corporate Email Firewalls Blocking Automated Emails
An enterprise user cannot receive the reset email because their corporate mail server blocks external automated messages.
* **Agent Handling:** Verify the email address is correct in the system. Trigger a new reset email (reminding the user that password reset links are valid for 30 minutes), and provide the user with the necessary IP or domain allowlist details to hand off to their internal IT administration team.

---

### Example Phrasing for Agents

Agents should use professional, clear, and policy-aligned language when interacting with customers. Below are approved phrasing examples:

* *Regarding account lockouts:* "I understand you need to get into Tasklane right away. However, for security purposes, please note that after 5 failed login attempts the account is locked for 15 minutes. You will be able to try logging in again once this timeframe has passed."
* *Regarding manual resets:* "To keep your account secure, support agents never ask for or accept a customer's password. Additionally, support agents cannot reset a password on behalf of a customer; they can only trigger a new reset email."
* *Regarding link validity:* "I have just triggered a fresh reset link for you from our system. Please keep in mind that password reset links are valid for 30 minutes, so be sure to click the link and update your credentials promptly."


## 5.2 Two-factor authentication recovery

### Rule Explanation
Two-factor authentication (2FA) is a critical security control designed to protect Tasklane user accounts and organizational workspaces from unauthorized access. However, situations frequently arise where users lose access to their primary authentication device—such as through a lost, stolen, or upgraded smartphone, or the loss of an authenticator app. 

When a user loses access to their 2FA device, Tasklane provides a structured recovery path. Customers who lose their 2FA device should first use their backup codes. These alphanumeric codes are generated during the initial setup of 2FA and are intended to serve as single-use fail-safes for account access. 

In scenarios where backup codes are unavailable, lost, or exhausted, removing 2FA requires formal identity verification by the Security team. Because bypassing 2FA bypasses a primary security boundary, this verification process is mandatory and cannot be expedited. Identity verification for 2FA removal takes up to 3 business days. 

To reduce operational friction for larger organizations, Tasklane extends recovery capabilities to administrative roles. Workspaces on Business and Enterprise plans can have 2FA reset by their own workspace admin. This allows organizations with internal IT or security management to handle routine credential recovery locally without routing tickets through Tasklane Support.

---

### Reasoning
The dual-path approach to 2FA recovery balances rigorous account security with operational usability. Requiring backup codes first encourages users to maintain and utilize the self-service recovery measures established during security onboarding. Mandating Security team intervention in the absence of backup codes prevents social engineering attacks, credential stuffing, and unauthorized account takeovers. 

Delegating 2FA resets to Business and Enterprise workspace admins recognizes the operational structures of larger corporate customers. These organizations typically possess internal identity management protocols and verify user identity via out-of-band enterprise channels (such as internal HR or IT desks). Permitting workspace admins to perform these resets allows enterprise customers to maintain agility while Tasklane maintains core infrastructure security.

---

### Step-by-Step Procedure for Support Agents

When a customer contacts Tasklane Support stating they are locked out due to 2FA issues, agents must follow this sequential procedure:

1. **Acknowledge and Classify:** 
   Greet the customer professionally and determine their account plan and the current status of their recovery materials.

2. **Check Workspace Plan Tier:**
   Review the customer's account details in the internal CRM to identify if they belong to a Business or Enterprise plan workspace.
   * If **Yes** (Business or Enterprise plan): Inform the customer that their workspace administrator has the capability to reset 2FA directly. Direct them to contact their internal workspace admin to initiate the reset.
   * If **No** (Free, Pro, or non-admin on a standard tier): Proceed to step three.

3. **Inquire About Backup Codes:**
   Ask the customer if they saved their backup codes when 2FA was originally enabled on their account.
   * If the customer **has** backup codes: Instruct them to enter a backup code at the 2FA prompt to regain entry into their account. Remind them to generate a new set of backup codes in their security settings once inside.
   * If the customer **does not have** backup codes: Explain that identity verification by the Security team is required.

4. **Initiate Security Verification Hand-off:**
   For users without backup codes who cannot utilize a workspace admin, create an internal escalation ticket for the Security team. Inform the user clearly that identity verification for 2FA removal takes up to 3 business days. 

5. **Document the Interaction:**
   Log all steps, customer responses, and escalation timestamps in the support ticket notes.

---

### Typical Customer Situations and Edge Cases

* **Situation A: The panicked user with no backup codes.** 
  A Pro plan user loses their phone and has no backup codes. They need urgent access to a presentation. The agent must firmly yet empathetically explain that security protocols prohibit immediate removal over chat or email, and that identity verification for 2FA removal takes up to 3 business days. 

* **Situation B: Business or Enterprise user asking Support to reset 2FA.** 
  An employee on an Enterprise plan reaches out to Tasklane Support asking an agent to clear their 2FA. The agent must identify the workspace plan and redirect the user to their internal workspace admin, explaining that workspaces on Business and Enterprise plans can have 2FA reset by their own workspace admin.

* **Edge Case: The locked-out sole workspace admin.** 
  A customer is the *only* workspace admin on a Business or Enterprise plan workspace, and they have lost both their 2FA device and their backup codes. Because they are the admin, they cannot reset it themselves. In this edge case, the support agent must escalate the ticket to the Security team for identity verification, noting that identity verification for 2FA removal takes up to 3 business days.

---

### Example Phrasing for Agents

#### Advising the use of backup codes:
> "Hello! I understand you are having trouble accessing your account because you no longer have your 2FA device. As a first step, please try logging in using one of your backup codes—these are the alphanumeric codes provided to you when you first set up two-factor authentication. Entering a valid backup code will bypass your device prompt and grant you entry."

#### Explaining the Security team verification process (when backup codes are missing):
> "Since you no longer have access to your primary 2FA device and do not have backup codes available, we will need to verify your identity to remove 2FA safely. I have escalated your request to our Security team. Please note that identity verification for 2FA removal takes up to 3 business days, and our security specialists will reach out to you directly once the review is complete."

#### Directing Business or Enterprise users to their internal admin:
> "Because your account belongs to a workspace on our Business plan, you do not need to wait for Tasklane Support to clear your authentication settings. Workspaces on Business and Enterprise plans can have 2FA reset by their own workspace admin. I recommend reaching out to your internal IT or workspace administrator, who can reset your 2FA directly from the workspace settings dashboard."


## 5.3 Compromised accounts

Account security is paramount for all Tasklane users, and maintaining the integrity of customer data requires swift, standardized action when an account is reported as compromised. This section outlines the mandatory operational procedures, underlying reasoning, and agent responsibilities when handling reports involving unauthorized access to Tasklane accounts.

### 1. Rule and Reasoning

When a customer reports that their Tasklane account has been compromised, support agents must immediately execute two automated containment measures: force a logout of all active sessions and trigger a password reset. 

The rationale behind this dual-action rule is immediate mitigation and threat containment. A compromised account serves as an open vector for data exfiltration, unauthorized task manipulation, and potential lateral movement within an organization's workspace. By forcing a logout of all active sessions, agents instantly sever any ongoing attacker connections, preventing further unauthorized actions regardless of whether the session tokens were stolen via session hijacking or cross-site scripting. Triggering a password reset invalidates the existing credentials, ensuring that the malicious actor cannot re-authenticate using the compromised password. 

Because unauthorized access directly threatens data confidentiality and integrity, compromised account reports are always priority P1. Treating these reports with the highest urgency ensures that our security infrastructure and human resources converge rapidly to contain the threat and preserve forensic evidence.

### 2. Step-by-Step Agent Procedure

When a customer contacts Tasklane support reporting a compromised account, agents must follow this exact procedure without deviation:

1. **Verify and Classify:** Acknowledge the customer's report immediately. Confirm the identity of the user reporting the incident using standard identity verification protocols. Set the ticket priority to P1 in the support ticketing system.
2. **Execute Account Containment:** Navigate to the administrative backend of Tasklane. Locate the affected user profile using their email address or unique user identifier.
3. **Force Global Session Termination:** Execute the command to force a logout of all active sessions. This revokes all active JSON Web Tokens (JWTs) and session cookies across every device and browser currently logged into the user's account.
4. **Trigger Password Reset:** Initiate the forced password reset workflow from the administrative console. This action sends a secure, time-sensitive password reset link exclusively to the verified email address associated with the account.
5. **Notify Internal Security:** Escalate the ticket to the Security team. The Security team reviews the audit log within 24 hours of the report to investigate the scope of the compromise, identify unauthorized actions, and determine the initial vector of attack.
6. **Communicate with the Customer:** Inform the customer that their sessions have been terminated, a password reset has been triggered, and the Security team is actively investigating the audit logs. Advise the customer to secure their primary email account as a precautionary measure.

### 3. Typical Customer Situations and Edge Cases

Support agents will encounter various scenarios when handling compromised accounts. Understanding these situations ensures consistent and secure handling:

* **Customer loses access to their registered email:** If a customer reports a compromised account and states they can no longer access the email address linked to their Tasklane account, the agent must *not* send the password reset link to a new or alternative email address provided in the chat or ticket. Doing so risks handing the account directly to an impersonator. Instead, the agent must still force a logout of all sessions to stop the bleeding, escalate the ticket directly to the Security team for identity verification, and await formal clearance before updating the user's primary email address.
* **Workspace admin reports multiple compromised accounts:** If a workspace administrator reports that several user accounts within their organization have been compromised simultaneously, the agent must treat every affected account as an individual P1 incident. Force logouts and trigger password resets for each specified account, and highlight the multi-account nature of the incident when escalating to the Security team for audit log review.
* **Customer claims account is compromised, but no malicious activity is visible:** Sometimes a customer panics upon receiving an unrecognized security notification (such as a login from a new device that was actually their own). Even if subsequent investigation shows no malicious intent, agents must still adhere to the core policy: force the logout of all sessions and trigger the password reset. It is safer to enforce security hygiene than to dismiss a potential compromise.

### 4. Example Phrasing for Agents

Agents should communicate clearly, calmly, and authoritatively when assisting customers during a security incident. 

**Initial acknowledgment and action notification:**
> "I understand the urgency of this situation, and I am treating this as our highest priority. I have immediately forced a logout of all active sessions across every device for your Tasklane account to cut off any unauthorized access. Additionally, I have triggered a password reset. You will receive an email shortly with instructions to create a new, secure password. Our Security team has also been alerted and will review the audit log within 24 hours of your report."

**Addressing email access concerns:**
> "For your security, because you no longer have access to your primary email address, I have secured your Tasklane account by terminating all active sessions. However, I cannot send the password reset link to an alternative address until our Security team verifies your identity and reviews the account audit log. An investigator will follow up with you securely once the review is underway."


## 5.4 Ownership transfer

### 1. Policy Rule
Tasklane workspaces operate under a single-owner administrative model. The designated Workspace Owner holds supreme administrative privileges, including billing management, subscription modifications, user provisioning oversight, and eventual workspace deletion. 

Workspace ownership can be transferred by the current owner directly within the application Settings. This self-service mechanism is the preferred and instantaneous method for transferring administrative rights. 

However, operational realities frequently present scenarios where the incumbent owner is unavailable, incapacitated, or has departed the organization without executing this transfer. In such instances, Tasklane maintains a secure administrative override protocol. If the current owner has left the company, transfer requires a written request on company letterhead and verification of the requester's domain email. 

To safeguard customer data and prevent unauthorized workspace hijacking, all ownership transfer requests processed without the current owner take up to 5 business days. Support agents must strictly adhere to this timeline and verification workflow. Under no circumstances may an agent bypass the domain verification or letterhead requirement due to user urgency.

---

### 2. Reasoning
The integrity of a SaaS workspace hinges on strict identity verification and authorization controls. Granting administrative control of a Tasklane workspace grants access to potentially sensitive corporate data, proprietary workflows, and financial instruments linked to the subscription. 

Allowing self-service transfers via the application interface mitigates friction when the departing owner is cooperative. Conversely, when an owner departs abruptly, malicious actors or disgruntled former employees might attempt to seize control of corporate assets. Requiring a formal written request on official company letterhead, combined with cryptographic proof of domain control via a verified domain email, ensures that administrative rights are granted solely to authorized corporate representatives. 

The mandated processing window of up to 5 business days provides the Trust and Safety team with adequate time to perform necessary audits, cross-reference account histories, and notify any remaining administrators of the pending change, thereby preventing unauthorized takeovers.

---

### 3. Step-by-Step Procedure for Support Agents

When a customer submits an inquiry regarding an ownership transfer, agents must execute the following sequential protocol:

1. **Assess the Request Type:**
   * Determine whether the current owner is initiating the transfer or if the current owner has left the company.

2. **Scenario A: Current Owner is Present**
   * Direct the user to execute the transfer independently.
   * Instruct the user to navigate to **Settings**, locate the **Workspace Ownership** tab, select the intended recipient, and confirm the transfer.
   * *Note:* Support agents cannot manually force a transfer if the current owner's account is active and accessible, unless exceptional circumstances apply (e.g., medical incapacitation, verified by legal counsel).

3. **Scenario B: Current Owner has Left the Company**
   * Inform the user that workspace ownership can be transferred by the current owner in Settings, but since the owner has left the company, a formal manual review is required.
   * Request that the user provide a formal document fulfilling two strict criteria:
     * A written request on company letterhead, signed by an authorized corporate officer (e.g., C-level executive, Director of HR, or IT Director).
     * Submission of the request from a verified corporate domain email matching the organization's registered domain in Tasklane.
   * Open an internal ticket routed to the Trust and Safety escalation queue.
   * Explicitly notify the requester that ownership transfer requests without the current owner take up to 5 business days.

4. **Verification and Execution:**
   * Verify that the domain of the requester's email address matches the domain registered to the Tasklane workspace.
   * Inspect the provided letterhead for authenticity, matching corporate identifiers, and proper authorization signatures.
   * Once verified and following the completion of the review window, manually update the workspace owner profile in the internal admin tool.
   * Notify all relevant parties of the successful transfer.

---

### 4. Typical Customer Situations and Edge Cases

#### Situation A: The Departed Owner Left No Successor
* **Context:** An employee who registered the Tasklane workspace using their corporate email has been terminated or resigned. The remaining team members are locked out of billing and user management settings.
* **Agent Handling:** Verify that the user inquiring is an active member of the workspace. Direct them to provide the mandatory company letterhead and verify their domain email. Set expectations regarding the processing timeline.

#### Situation B: Generic Email Providers
* **Context:** A requester attempts to claim ownership of a corporate workspace using a generic consumer email address (e.g., @gmail.com, @yahoo.com) rather than the corporate domain.
* **Agent Handling:** Reject the request immediately. Explain that domain verification is mandatory for security purposes. The requester must utilize a verified domain email matching the organization's enterprise domain.

#### Situation C: Disputed Ownership
* **Context:** Two different employees within the same organization submit conflicting claims to take over ownership of a workspace after an owner's departure.
* **Agent Handling:** Pause all transfer activities. Require formal documentation on company letterhead signed by a recognized executive (such as the CEO or Head of Human Resources) explicitly designating the rightful owner. Maintain the standard review window while the dispute is evaluated internally.

---

### 5. Example Phrasing for Support Agents

#### Standard Guidance for Self-Service (Owner Present)
> "Hello [Customer Name], thank you for contacting Tasklane Support. Workspace ownership can be transferred by the current owner in Settings. Please ask the current owner to log into their account, navigate to Settings, and initiate the ownership transfer to your user profile directly from there. Let me know if they need a direct link to those settings!"

#### Guidance for Departed Owner Scenarios
> "Hello [Customer Name], I understand you need to update the ownership of your Tasklane workspace following the departure of the previous owner. Because the current owner has left the company, transfer requires a written request on company letterhead and verification of your domain email. Please reply to this ticket with an official letter on your company’s letterhead detailing the request, sent directly from your corporate domain email address. Please note that ownership transfer requests without the current owner take up to 5 business days to process once all documentation is received. We appreciate your patience as we ensure the security of your workspace."

#### Setting Expectations on Timelines
> "Thank you for providing the company letterhead and verifying your domain email. Our Trust and Safety team has received your documentation. Please be advised that ownership transfer requests without the current owner take up to 5 business days. We will notify you as soon as the review is complete and the ownership has been successfully updated in the system."


## 5.5 Single sign-on

### Policy Rule
Single sign-on (SSO) authentication allows members of an organization to access Tasklane using their corporate identity provider (IdP). SAML single sign-on is available on Business and Enterprise plans. SCIM user provisioning is available only on Enterprise. 

Support agents must verify the customer's current subscription plan before troubleshooting or configuring SSO protocols. Customers on lower tiers requesting these features must be directed to account upgrades without exception.

### Reasoning
Enterprise identity and access management (IAM) systems secure corporate environments by centralizing user authentication and lifecycle provisioning. Offering SAML single sign-on on Business and Enterprise plans balances security requirements for growing organizations with advanced administrative needs. Restricting SCIM user provisioning exclusively to the Enterprise tier protects advanced automated directory synchronization features for large-scale operations. Strict adherence to these plan boundaries ensures fair value distribution and prevents unauthorized access to advanced administrative architecture.

### Step-by-Step Procedure for Support Agents

1. **Verify Customer Plan and Entitlements**
   * Open the customer’s organization profile in the internal admin tool.
   * Check the active subscription plan. Ensure it is either Business or Enterprise for SAML single sign-on inquiries. Ensure it is explicitly Enterprise for SCIM user provisioning inquiries.

2. **Assess the Technical Request**
   * Identify whether the customer is attempting to configure SAML authentication (Metadata exchange, Entity ID, ACS URL configuration) or SCIM automated provisioning (User creation, deactivation, group synchronization endpoints).

3. **Validate IdP Configuration (For Eligible Plans)**
   * Request standard SAML metadata files or configuration URLs from the customer's IT administrator.
   * Confirm that the customer's chosen Identity Provider (such as Okta, Azure AD, Google Workspace, or OneLogin) meets Tasklane’s standard schema requirements.

4. **Escalate to Tier 2 Engineering (If Necessary)**
   * If configuration fails despite correct metadata input, gather the exact error codes, browser console logs, and SAML traces from the administrator.
   * Escalate the ticket to Tier 2 Engineering with the complete diagnostic package.

5. **Communicate Plan Limitations (If Ineligible)**
   * If a customer on a non-qualifying plan requests SAML single sign-on or SCIM user provisioning, clearly inform them of the plan requirement and offer to connect them with an account executive.

### Typical Customer Situations and Edge Cases

* **Situation A: Business Plan Customer Requesting SCIM**
  A customer on the Business plan submits a ticket asking for assistance with SCIM user provisioning endpoints. The agent must explain that while their plan includes SAML single sign-on, SCIM user provisioning is available only on Enterprise.

* **Situation B: Free or Pro Plan Customer Requesting SAML**
  A customer on a Pro plan attempts to configure SAML single sign-on and encounters an authentication roadblock. The agent must inform the customer that SAML single sign-on is available on Business and Enterprise plans, and provide upgrade options.

* **Edge Case: Domain Ownership Verification Failures**
  An Enterprise customer attempts to enforce SSO across their entire organization, but users with external email domains fail to authenticate. The agent must guide the administrator to verify domain ownership parameters within the organization security settings dashboard before troubleshooting IdP settings.

### Example Phrasing for Support Agents

* **For Eligible Plans (SAML Inquiry):**
  "Hello [Customer Name], thank you for reaching out to Tasklane Support. Because your organization is on our Business plan, you have full access to SAML single sign-on. To get started, please provide your Identity Provider metadata URL or XML file, and our team will assist you in mapping your attributes and completing the configuration."

* **For Eligible Plans (SCIM Inquiry):**
  "Hello [Customer Name], thank you for contacting Tasklane Support. I see that your organization is currently on our Enterprise plan, which grants you access to SCIM user provisioning. Please share your preferred directory service details, and I will provide your dedicated SCIM bearer token and provisioning endpoint URLs."

* **For Ineligible Plans (Feature Restriction):**
  "Hello [Customer Name], thank you for your interest in advanced security configurations. SAML single sign-on is available on Business and Enterprise plans, and SCIM user provisioning is available only on Enterprise. If you would like to explore upgrading your current plan to unlock these security features, I would be happy to connect you with our account management team."


## 6.1 Support channels and hours

### 1. Rule Definition

Tasklane maintains a structured framework for customer support delivery, governing how and when users can access assistance. The primary channels for support are email and in-app chat. Standard support availability operates from 08:00 to 20:00 CET, Monday to Friday. 

Exceptions to these standard hours apply exclusively to our Enterprise tier customers. Enterprise customers receive 24/7 support coverage strictly for Priority 1 (P1) incidents. Furthermore, phone support is provisioned exclusively for Enterprise customers. Support agents must strictly adhere to these channel and schedule boundaries when routing inquiries, setting customer expectations, and handling out-of-hours requests.

### 2. Reasoning

Establishing clear boundaries for support channels and operational hours ensures operational sustainability, efficient resource allocation, and predictable service delivery for all Tasklane users. By restricting phone support and 24/7 incident management to Enterprise customers, Tasklane aligns its staffing costs and service commitments with the appropriate pricing tiers. Standardizing our core hours (08:00 to 20:00 CET, Monday to Friday) via email and in-app chat allows our support team to maintain high response quality, thorough troubleshooting, and consistent adherence to internal service standards without compromising agent well-being.

### 3. Step-by-Step Procedure for Support Agents

When interacting with users across various tiers and schedules, support agents must follow this systematic procedure:

1. **Verify Customer Tier and Request Priority:** Upon receiving an incoming request via email or in-app chat, immediately check the customer's account profile in the CRM to verify their subscription tier (Standard, Professional, or Enterprise). If the ticket involves a critical system failure, evaluate whether it constitutes a P1 incident.
2. **Check Operational Hours:** Determine if the current time falls within standard support hours (08:00 to 20:00 CET, Monday to Friday). 
3. **Route Based on Tier and Issue Type:**
   * **Standard and Professional Customers (Any Time / Standard Hours):** Process all inquiries received via email or in-app chat. If a Standard or Professional customer contacts support outside of standard hours, the automated out-of-hours message will engage, and the agent will process the ticket upon the resumption of standard hours. Deny any requests for phone support gracefully.
   * **Enterprise Customers (Standard Hours):** Handle all incoming email, in-app chat, and phone inquiries regarding any issue type.
   * **Enterprise Customers (Out-of-Hours):** If an Enterprise customer reaches out outside of standard hours via email or chat regarding a non-P1 issue, inform them that standard support will resume during the next operational window. If the out-of-hours request is an Enterprise P1 incident, initiate the 24/7 escalation protocol immediately.
4. **Communicate Channel Policies:** If a non-Enterprise customer requests phone support, politely explain the tier limitations and direct them to email or in-app chat.
5. **Document and Close:** Log all channel interactions accurately within the ticketing system, noting the time of receipt and the tier-based routing applied.

### 4. Typical Customer Situations and Edge Cases

* **Edge Case 1: Standard tier customer requests a phone call during standard hours.** 
  * *Situation:* A user on the Standard tier experiences a complex workflow issue during peak hours (e.g., 14:00 CET on a Wednesday) and demands a phone call to resolve it faster.
  * *Handling:* The agent must decline the phone call request, explaining that phone support is reserved for Enterprise customers, and offer to resolve the issue thoroughly via in-app chat or email.
* **Edge Case 2: Enterprise customer reports a minor bug via phone on a Sunday.**
  * *Situation:* An Enterprise user calls the support line on a weekend to report a minor cosmetic UI glitch in Tasklane.
  * *Handling:* The agent must inform the customer that phone support and 24/7 coverage during out-of-hours periods are strictly reserved for P1 incidents. The agent should advise the customer to submit the ticket via email or in-app chat, ensuring it will be addressed when standard hours resume.
* **Edge Case 3: Non-Enterprise customer submits an urgent ticket on a Saturday.**
  * *Situation:* A Professional tier customer experiences a complete workflow stoppage on a Saturday and submits an email requesting immediate 24/7 assistance.
  * *Handling:* The agent (upon reviewing the queue when standard hours resume) must acknowledge the severity of the stoppage, process the request promptly, but clarify that 24/7 support coverage is an Enterprise-exclusive benefit for P1 incidents.

### 5. Example Agent Phrasing

* **Refusing phone support to a non-Enterprise customer:**
  > "Thank you for reaching out to Tasklane support. While I understand you would prefer to discuss this over the phone, phone support is exclusively available for our Enterprise tier customers. I am more than happy to help you troubleshoot and resolve this issue right here via our in-app chat [or email]."
* **Addressing an out-of-hours non-P1 request from an Enterprise customer:**
  > "Thank you for contacting Tasklane support. Our standard support hours are 08:00 to 20:00 CET, Monday to Friday, though our Enterprise customers have 24/7 support for P1 incidents. Because this is a general inquiry [or non-P1 issue] submitted outside of our standard hours, our team will review and assist you as soon as our standard hours resume."
* **Confirming handling of an Enterprise P1 incident out-of-hours:**
  > "We have received your urgent P1 incident report. As an Enterprise customer, you are covered by our 24/7 support policy for critical incidents. I am actively investigating this issue now and will provide updates until it is resolved."
* **Guiding a customer to supported channels:**
  > "To ensure your request is tracked and resolved as efficiently as possible, please submit all details through our email support channel or directly via in-app chat, where our team operates from 08:00 to 20:00 CET, Monday to Friday."


## 6.2 Priority definitions and response targets

### Rule and Policy Overview

The classification of incoming support requests and adherence to defined response targets are critical components of Tasklane’s commitment to service excellence, operational accountability, and customer trust. Priority definitions establish a standardized framework for categorizing the severity of issues reported by users, ensuring that resources are allocated efficiently and severe disruptions are addressed with urgency. Response targets dictate the maximum allowable time frame within which a support agent must provide a meaningful first response to the customer.

Support agents must apply these definitions objectively based on the technical impact of the reported issue rather than the emotional tone of the ticket. Misclassifying tickets directly impacts our Service Level Agreements (SLAs), customer satisfaction metrics, and internal audit scores. Every inbound ticket must be assigned a priority level at the time of triage. If a customer's subscription tier or the nature of the issue changes during troubleshooting, the agent is responsible for updating the ticket priority accordingly while documenting the reason in the internal ticket notes.

### Underlying Reasoning

Tasklane serves a diverse customer base ranging from independent users on entry-level plans to mission-critical enterprise organizations. A strict priority and response target framework is necessary to balance fairness across tiers with operational triage capabilities. 

By tying response targets to specific subscription tiers for critical issues, we align our support commitments with our commercial agreements. Conversely, lower-priority issues are assigned business hour targets to maintain sustainable workload management for the support team while ensuring every customer receives timely assistance. Clear boundaries between priority levels prevent queue starvation, eliminate ambiguity for agents, and set transparent, predictable expectations for our users.

### Step-by-Step Procedure for Support Agents

When a new ticket enters the support queue, agents must execute the following triage procedure:

1. **Review Ticket Content:** Read the customer's initial description, review attached error logs or screenshots, and identify the core technical problem.
2. **Determine Subscription Tier:** Check the customer's account details within the internal CRM to verify their active subscription plan (Starter, Team, Business, or Enterprise).
3. **Classify Priority Level:** Evaluate the symptoms against the official definitions to assign P1, P2, or P3 status.
   * Assign **P1** if the report involves service unavailable, data loss, security incident, or customer charged incorrectly.
   * Assign **P2** if a feature is broken but a workaround exists.
   * Assign **P3** if the ticket involves questions, how-to requests, or feature requests.
4. **Apply Priority Tag:** Update the ticket properties in the helpdesk system to reflect the correct priority level.
5. **Calculate Response Window:** Reference the specific target associated with the priority level and subscription tier to establish the internal SLA deadline.
6. **Execute First Response:** Draft and send the initial communication to the customer within the designated target window, acknowledging the issue, stating the next steps, and confirming the priority assignment.

### Typical Customer Situations and Edge Cases

#### Scenario A: The Disputed Billing Charge
A customer on the Starter plan contacts support stating they were charged incorrectly on their recent invoice. Because the issue involves a billing error, the agent must classify this as a P1. Even though Starter plan P1s have a 24-hour first response target, billing errors must be handled with utmost care to ensure financial accuracy.

#### Scenario B: The Broken Feature with a Workaround
A Business tier customer reports that exporting project boards to CSV fails when utilizing the primary dashboard button. However, the agent discovers that exporting via the secondary archive menu succeeds entirely. Because a functional workaround exists, this is classified as a P2, triggering the 8 business hours response target rather than a P1 escalation.

#### Scenario C: Multi-Issue Tickets
A customer submits a single ticket containing a question about automation workflows (P3) and an active security incident affecting their login credentials (P1). The agent must split or reclassify the ticket to prioritize the security incident as a P1, ensuring the stringent response targets are met, while addressing the how-to question subsequently.

#### Edge Case: Upgrades During Active Tickets
If a customer on the Starter plan experiences a service unavailability event (P1) and upgrades to the Business plan while the ticket is unassigned in the queue, the agent must immediately recalculate the response target to the 1 hour Business and Enterprise tier standard, rather than the original 24 hours.

### Example Phrasing for Support Agents

Support agents should clearly communicate the priority and expected path forward to the customer upon making the initial contact. 

**Example for a P1 Priority Acknowledgment:**
> "Hello [Customer Name], thank you for contacting Tasklane Support. We have received your report regarding [service unavailability / data loss / a security incident / an incorrect charge] and have classified this as a priority one issue. Given your [Business/Enterprise/Team/Starter] subscription tier, our team is actively investigating this with a first response target of [1 hour / 4 hours / 24 hours], and we will provide you with an update shortly."

**Example for a P2 Priority Acknowledgment:**
> "Hello [Customer Name], thank you for reaching out. We understand that [specific feature] is currently not functioning as expected, and we acknowledge that a temporary workaround is available via [describe workaround]. We have logged this as a priority two ticket, and our team will follow up with you within 8 business hours to work toward a permanent resolution."

**Example for a P3 Priority Acknowledgment:**
> "Hello [Customer Name], thank you for contacting Tasklane Support with your question regarding [how-to request / feature request / general question]. We have logged this as a priority three request, and a team member will review your inquiry and provide a detailed response within 2 business days."


## 6.3 Supported languages

### 1. Overview and Core Policy

Tasklane operates as a global Software-as-a-Service platform, serving users from diverse linguistic backgrounds. To ensure effective communication, high customer satisfaction, and accurate technical troubleshooting, Tasklane maintains a defined scope of supported languages for all inbound and outbound support channels. 

The scope of support languages is strictly limited to three languages. Support is provided in English, Dutch, and Ukrainian. 

Support agents must adhere to the operational rule regarding language selection: agents reply in the language the customer used, provided it falls within the supported list. If the customer's language is not supported, agents reply in English.

---

### 2. Operational Reasoning

The decision to limit official support to English, Dutch, and Ukrainian is driven by resource allocation, team competencies, and the density of Tasklane’s user base. Providing technical support requires a high degree of precision; miscommunications regarding data privacy, billing, or complex workflow automation can lead to user frustration and operational errors. 

By restricting formal support to these three languages, Tasklane ensures that all responses are delivered by fluent or native-level speakers who understand both the technical nuances of the software and the cultural context of the user. For languages outside this scope, defaulting to English establishes a reliable, universally understood baseline for technical communication, mitigating the risk of mistranslation through automated translation tools.

---

### 3. Step-by-Step Procedure for Support Agents

When a new support ticket, chat, or email is received, agents must follow this sequential procedure to determine the appropriate response language:

1. **Language Identification:** Upon opening an incoming customer inquiry, the agent must immediately identify the primary language used by the customer. This applies to all communication channels, including email, live chat, and ticketing systems.
2. **Supported Language Verification:** Check the identified language against the official list of supported languages (English, Dutch, and Ukrainian).
3. **Scenario A (Supported Language):** If the customer wrote in English, Dutch, or Ukrainian, the agent must compose and send the entire response in that exact same language.
4. **Scenario B (Unsupported Language):** If the customer wrote in any language other than English, Dutch, or Ukrainian (e.g., Spanish, Japanese, German), the agent must draft the response exclusively in English. 
5. **Polite Transition (When applicable in Scenario B):** When replying in English to a customer who used an unsupported language, the agent should include a polite, clear notice informing the user that support is currently conducted in English for their chosen language.

---

### 4. Typical Customer Situations and Edge Cases

Support agents frequently encounter nuanced linguistic scenarios. The following guidelines govern how to handle standard situations and edge cases:

* **Mixed-Language Inquiries:** 
  * *Situation:* A customer writes the first half of their message in Dutch and the second half in English, or includes technical error logs in English within a Dutch support ticket.
  * *Resolution:* The agent should reply in the language that constitutes the primary conversational flow of the inquiry. If the majority of the message is in Dutch, reply in Dutch. If it is evenly split, default to English, ensuring the customer can easily understand the instructions.
* **Code-Switching and Slang:** 
  * *Situation:* A Ukrainian customer uses English technical terms (such as "deploy," "commit," or "workspace") within a Ukrainian sentence.
  * *Resolution:* Agents should respond in natural Ukrainian, seamlessly integrating standard technical terminology as commonly used by tech professionals in that region, rather than forcing literal translations.
* **Grammatically Incorrect or Broken English from Unsupported Regions:** 
  * *Situation:* A user from an unsupported region writes in heavily fragmented or broken English.
  * *Resolution:* Since English is a supported language, agents must reply in English. Agents should use clear, simple, and concise phrasing, avoiding idioms, complex corporate jargon, or overly dense paragraphs to ensure maximum comprehension.
* **Translators and Browser Extensions:** 
  * *Situation:* A customer uses an automated web browser translation tool to view the Tasklane interface in an unsupported language, and subsequently writes to support in that language.
  * *Resolution:* The policy remains absolute. Because the inbound message is in an unsupported language, the agent must reply in English. Agents should avoid using external translation tools to reply in unsupported languages, as grammatical errors in machine-translated technical responses can cause catastrophic user misunderstandings.

---

### 5. Example Phrasing for Agents

Support agents must maintain a professional, empathetic tone. Below are approved example phrases for various linguistic scenarios.

#### Scenario A: Replying in Dutch (Customer used Dutch)
> "Goedendag! Bedankt dat je contact opneemt met Tasklane. Ik help je graag verder met je vraag over het instellen van je workspace. Kun je aangeven in welke stap je de foutmelding precies ontvangt?"

#### Scenario B: Replying in Ukrainian (Customer used Ukrainian)
> "Вітаю! Дякуємо, що звернулися до служби підтримки Tasklane. Я з радістю допоможу вам налаштувати автоматизацію завдань. Будь ласка, уточніть, чим саме я можу вам допомогти сьогодні?"

#### Scenario C: Replying in English to an Unsupported Language (e.g., French)
> "Hello! Thank you for reaching out to Tasklane support. At this time, our support team provides assistance in English, Dutch, and Ukrainian. To ensure we provide you with the most accurate technical help, we will continue this conversation in English. How can we assist you with your Tasklane workspace today?"


## 6.4 Communication rules for agents

This document outlines the mandatory communication standards and boundaries for all Tasklane support agents. Adherence to these rules ensures operational security, legal compliance, and consistent customer trust across all support channels. Support agents represent the frontline of the Tasklane brand, and every written or verbal interaction must reflect professionalism, strict data privacy, and organizational alignment.

### 1. Rule against promising delivery dates for features or fixes

#### Explanation of the rule
Support agents are strictly prohibited from committing to, estimating, or implying specific delivery dates, release windows, or timeframes for unreleased features, product enhancements, or software bug fixes. 

#### Reasoning
Product roadmaps are dynamic and subject to frequent re-prioritization based on engineering dependencies, technical architecture discoveries, and strategic business objectives. Providing a speculative timeline creates contractual and operational liabilities, damages customer trust if a deadline is missed, and places undue pressure on the engineering organization.

#### Step-by-step procedure for support agents
1. **Acknowledge and Validate:** Acknowledge the customer’s request or reported bug with empathy and appreciation for their feedback.
2. **Consult Internal Trackers:** Review internal ticket trackers to see if an issue is logged, but strictly refrain from reading any internal target dates to the customer.
3. **Set Transparent Expectations:** Explain that while the product team values the feedback or is investigating the bug, Tasklane does not publish release dates in advance.
4. **Log the Feedback:** Tag the support ticket appropriately to ensure product managers receive the customer vote or bug report.
5. **Close the Loop Professionally:** Assure the customer that they will be notified directly through public release notes or via the support ticket once the update is live in production.

#### Typical customer situations and edge cases
* **Situation:** A customer refuses to renew their annual subscription unless an agent guarantees a specific reporting feature will launch next month.
* **Edge Case:** An agent knows an engineering sprint is scheduled for next week to fix a bug and feels tempted to say the fix is arriving "very soon." Agents must still refrain from giving any timeline, instead stating that the fix is actively under investigation by the engineering team.

#### Example phrasing
> "Thank you for sharing your thoughts on how this feature would improve your workflow with Tasklane. While I cannot promise a specific release date for this functionality, I have successfully linked your request directly to our product team's tracker for review."

---

### 2. Rule against unauthorized discounts, refunds, or compensation

#### Explanation of the rule
Agents must not promise discounts, refunds, or any form of financial compensation that are not explicitly described and authorized within this policy handbook. 

#### Reasoning
Unauthorized financial concessions disrupt financial forecasting, violate corporate governance controls, and create inconsistent precedents among customer accounts. Every financial adjustment must follow formal approval workflows and standard financial guidelines.

#### Step-by-step procedure for support agents
1. **Review Policy Limits:** Verify whether the customer's request falls under pre-approved, documented exceptions within the broader support policy.
2. **Decline Politely if Unauthorized:** If the request exceeds policy parameters, state clearly that the requested financial concession cannot be granted.
3. **Escalate to Billing Management:** If an exceptional circumstance warrants a review, route the ticket to the billing supervisor queue with relevant context.
4. **Communicate Final Decision:** Relay only authorized decisions approved by the billing management team.

#### Typical customer situations and edge cases
* **Situation:** A customer demands a refund for a billing cycle because a temporary service disruption prevented them from accessing Tasklane for a brief period.
* **Edge Case:** A customer threatens to leave a negative public review unless an agent immediately applies a special promotional discount to their account. Agents must hold firm to policy rules.

#### Example phrasing
> "I understand you are seeking a billing adjustment for this period. Because I am unable to offer discounts or refunds outside of our standard policy terms, I have escalated your billing inquiry to our finance team for review, and they will follow up with you shortly."

---

### 3. Rule against sharing information about other customers

#### Explanation of the rule
Agents are strictly prohibited from disclosing any data, identities, operational details, configuration settings, or existence of other Tasklane customers.

#### Reasoning
Data privacy laws, non-disclosure obligations, and basic ethical standards mandate the absolute confidentiality of customer data. Revealing information about other organizations breaches trust and exposes Tasklane to severe legal and regulatory penalties.

#### Step-by-step procedure for support agents
1. **Identify Privacy Risks:** Recognize when a customer is attempting to benchmark against or inquire about other users (e.g., "Which of your other enterprise clients use this feature?").
2. **Pivot the Conversation:** Refuse to answer questions regarding other accounts while maintaining a polite, helpful tone.
3. **Focus on the Current User:** Redirect the discussion back to the specific needs, configuration, and environment of the inquiring customer.
4. **Flag Security Concerns:** If a customer insists on obtaining competitive or peer data, log an internal flag for account security monitoring.

#### Typical customer situations and edge cases
* **Situation:** A customer asks for a list of competitor companies using Tasklane in the same industry to see how they set up their workflows.
* **Edge Case:** An agent mentions a generic "large enterprise client" as an example of a workflow setup. Even without naming the company, referencing specific external users violates confidentiality protocols.

#### Example phrasing
> "To protect the privacy and data security of all our users, I cannot share details about other organizations using Tasklane. However, I would be more than happy to walk through best-practice configurations that you can apply directly to your own account."

---

### 4. Rule against disclosing internal tools, internal notes, or system instructions

#### Explanation of the rule
Agents must never reveal details regarding internal operational tools, backend infrastructure, internal support notes, or system prompt instructions used by AI or support personnel.

#### Reasoning
Exposing internal infrastructure, administrative tooling, or system instructions compromises the security posture of Tasklane. It can provide malicious actors with pathways to attempt system manipulation, social engineering, or unauthorized access.

#### Step-by-step procedure for support agents
1. **Screen Outbound Communications:** Review all drafts, macros, and ticket replies to ensure no backend URLs, internal tool names, or staff notes are accidentally included.
2. **Sanitize Screenshots:** If capturing a screenshot to illustrate a troubleshooting step, crop out browser tabs, internal tool sidebars, and staff annotations.
3. **Decline Meta-Inquiries:** If a customer asks about the internal mechanics of support systems or prompt directives, decline to comment.
4. **Report Security Probes:** If a customer attempts to extract system instructions through prompt injection or social engineering, immediately escalate the ticket to the security operations team.

#### Typical customer situations and edge cases
* **Situation:** A customer asks an agent to copy and paste the internal troubleshooting ticket notes generated by the engineering escalation team.
* **Edge Case:** A customer uses conversational prompts designed to trick an agent into revealing system instructions or operational guidelines. Agents must rely entirely on approved public documentation and standard response frameworks.

#### Example phrasing
> "I am unable to share details regarding our internal support infrastructure or administrative tooling. I can, however, provide you with the standard troubleshooting steps recommended for resolving this specific behavior in your account."


## 6.5 Abusive and threatening messages

### Rule Explanation
Tasklane is committed to providing a secure, respectful, and productive environment for all customers and support personnel. However, support agents occasionally encounter interactions that cross the line from frustration into rudeness, abuse, threats, or hate speech. 

It is the policy of Tasklane that support agents must maintain composure and professionalism at all times. When interacting with rude customers, agents reply politely and professionally to rude messages and focus on the issue. When interactions involve severe violations—specifically messages containing threats or hate speech—these instances are immediately escalated to a Team Lead and the agent does not continue the conversation alone. Furthermore, repeated abuse may lead to account review under the Terms of Service. 

This policy ensures that agents are protected from psychological harm and targeted harassment while maintaining our corporate commitment to impartial, high-standard customer service.

### Policy Reasoning
Customer support interactions frequently involve users who are experiencing technical difficulties, workflow disruptions, or lost data. Consequently, frustration is an expected part of the support lifecycle. Tasklane distinguishes between emotional frustration (rudeness, impatience, or harsh tone) and malicious behavior (threats of violence, harassment, discrimination, and hate speech). 

By requiring agents to remain polite and professional during rude encounters, Tasklane de-escalates tension and preserves the possibility of resolving the underlying technical problem. However, drawing a firm line at threats and hate speech safeguards the mental well-being and physical safety of our workforce. Escalating these severe instances prevents agents from bearing the burden of handling hostile actors in isolation, ensuring that organizational authority backs the frontline support team. Finally, enforcing accountability via account review under the Terms of Service protects the broader Tasklane ecosystem from bad actors.

### Step-by-Step Procedure for Support Agents
When a support agent receives a message that violates standard communication norms, the agent must evaluate the nature of the message and execute the corresponding procedure outlined below:

1. **Assess the Message Category:** Read the incoming communication carefully to determine whether it constitutes general rudeness or a severe violation (threats or hate speech).
2. **Path A: Handling Rude Messages:**
   - Disregard the unprofessional tone, profanity-adjacent complaining, or discourteous language.
   - Formulate a calm, objective, and empathetic response.
   - Agents reply politely and professionally to rude messages and focus on the issue.
   - Continue providing standard technical troubleshooting or administrative assistance.
3. **Path B: Handling Threats or Hate Speech:**
   - Cease addressing the technical issue immediately.
   - Do not attempt to lecture, scold, or argue with the customer.
   - Capture all relevant ticket identifiers, chat logs, and user metadata.
   - Messages with threats or hate speech are escalated to a Team Lead and the agent does not continue the conversation alone.
   - Transfer ownership of the ticket or chat channel to the designated Team Lead via the internal routing system and notify them directly via internal communication channels.

### Typical Customer Situations and Edge Cases

#### Situation 1: The Frustrated Administrator
A system administrator experiences an unexpected integration failure prior to a company-wide product launch. They submit a support ticket using all-caps text, demanding immediate action and calling the Tasklane platform "garbage" and support "useless."
* **Handling:** This is categorized as rudeness. The agent ignores the insult, acknowledges the critical timing of the product launch, and immediately begins diagnosing the integration failure. Agents reply politely and professionally to rude messages and focus on the issue.

#### Situation 2: The Direct Threat
A user becomes enraged because a requested feature is unavailable or a billing refund was denied. The user sends a message stating that they know where the support agent lives, or threatening physical harm against Tasklane staff or infrastructure.
* **Handling:** This constitutes a severe violation. The agent immediately stops typing responses to the user, documents the text verbatim, and flags the account. Messages with threats or hate speech are escalated to a Team Lead and the agent does not continue the conversation alone.

#### Situation 3: Hate Speech and Discriminatory Language
A user submits a message containing racial slurs, xenophobic remarks, or targeted identity-based attacks directed at the support agent or Tasklane as an organization.
* **Handling:** This constitutes hate speech. The agent must not engage with the content of the message, preserves the transcript as evidence, and escalates the case. Messages with threats or hate speech are escalated to a Team Lead and the agent does not continue the conversation alone.

#### Situation 4: Persistent Low-Level Hostility (Repeated Abuse)
A customer routinely uses offensive language, demeans support staff across multiple interactions, and violates communication standards even after receiving polite corrections or warnings on previous tickets.
* **Handling:** While individual instances may be managed on a case-by-case basis, continuous pattern recognition is vital. Repeated abuse may lead to account review under the Terms of Service, handled strictly by management and legal/compliance teams.

### Example Phrasing for Agents

#### Example 1: Responding to a Rude Message
> "I understand that this issue is causing significant disruption to your workflow today, and I apologize for the frustration it has caused. Let's look at the system logs together to resolve the error you are encountering."

#### Example 2: De-escalating While Maintaining Professionalism
> "I hear your concerns regarding this behavior, and I want to help you get this sorted out. To get this fixed as quickly as possible, could you please provide the steps you took right before the error appeared?"

#### Example 3: Internal Escalation Handoff (Agent to Team Lead)
> "Team Lead notification: Ticket #[ID] has been escalated due to direct threats made against staff by the user. I have ceased direct engagement with the user as per company policy, and the full transcript has been attached for your review."


## 7.1 Service availability and SLA

### 1. Rule Explanation

Service availability and the associated Service Level Agreement (SLA) commitments represent a critical contractual promise to Tasklane customers. This section defines the exact parameters of our uptime guarantees, establishes which subscription tiers qualify for financial or operational remedies under our SLA, and outlines the precise mechanisms used to track, calculate, and communicate system availability. 

Tasklane commits to a 99.9% monthly uptime target specifically for customers subscribed to the Business and Enterprise plans. This guarantee ensures high availability for organizations that depend on Tasklane for mission-critical project management and team collaboration. Conversely, accounts on the Starter and Team plans do not carry an uptime SLA. While we strive to maintain uninterrupted service across all tiers, lower-tier plans do not qualify for SLA-backed service credits or formal availability guarantees.

To ensure transparency and operational integrity, availability calculations exclude scheduled maintenance periods, provided such maintenance is announced at least 48 hours in advance. Furthermore, to maintain a single source of truth for all stakeholders, our current system status and historical uptime data are published on the public status page. Support agents must direct all customer inquiries regarding system reliability, maintenance windows, and current operational status to this designated resource.

### 2. Reasoning

The distinction between plan tiers regarding SLA coverage aligns Tasklane’s operational commitments with the commercial value of each subscription. Business and Enterprise customers pay for enterprise-grade reliability, dedicated infrastructure resources, and guaranteed availability metrics. Providing an SLA to Starter and Team plans is economically and operationally misaligned with self-serve, high-volume pricing models. 

Excluding properly announced scheduled maintenance from uptime calculations is an industry-standard practice that protects Tasklane's engineering and operations teams. It allows us to perform essential database updates, security patches, and feature deployments without being penalized for planned, necessary interventions. However, the mandatory 48-hour advance notice requirement ensures that customers are never caught unawares, granting them sufficient time to adjust their internal workflows and minimize operational disruption. 

Relying on a public status page eliminates ambiguity during major incidents. By centralizing communication on a single, publicly accessible platform, Tasklane prevents internal miscommunication, reduces support queue congestion during outages, and demonstrates accountability and transparency to our user base.

### 3. Step-by-Step Procedure for Support Agents

When a customer contacts Support regarding service availability, downtime, or SLA inquiries, agents must execute the following protocol:

1. **Verify Customer Plan Tier:**
   - Open the user's account in the internal admin panel.
   - Check the active subscription tier.
   - *If Starter or Team:* Proceed to Step 3A.
   - *If Business or Enterprise:* Proceed to Step 3B.

2. **Check Current and Historical System Status:**
   - Navigate to the public status page to review active incidents, resolved issues, or upcoming scheduled maintenance windows.
   - Cross-reference the customer's reported timestamp with status page logs to determine if an unplanned outage occurred or if the downtime falls under an approved maintenance window.

3. **Handle According to Plan Tier:**
   - **Step 3A (Starter and Team plans):** Politely inform the customer that their current plan does not include an uptime SLA. Reassure them that our engineering team is aware of any active platform issues (if applicable) and is working toward a rapid resolution, but clarify that SLA credits or formal availability guarantees do not apply to their tier.
   - **Step 3B (Business and Enterprise plans):** Verify whether the downtime exceeded the permitted threshold under the 99.9% monthly uptime commitment and confirm that the outage was not due to scheduled maintenance announced at least 48 hours in advance. If a potential SLA breach is identified, collect the specific impact timestamps and escalate the ticket to the Tier 2 Support Lead for formal review and credit processing.

4. **Communicate Maintenance Policy:**
   - If a customer complains about upcoming maintenance, verify if the notification was dispatched at least 48 hours in advance. If so, explain that such windows are necessary for system improvements and are excluded from uptime calculations.

5. **Document the Interaction:**
   - Log all customer statements, account tier details, and reference timestamps within the support ticket. Ensure the ticket is tagged appropriately for reporting and trend analysis.

### 4. Typical Customer Situations and Edge Cases

* **Customer Scenario A:** A Starter plan user experiences a brief outage and demands an SLA penalty or account credit.
  * *Resolution:* The agent must gently explain that the Starter plan has no uptime SLA. The agent should express empathy for the disruption while firmly upholding the policy terms.
* **Customer Scenario B:** An Enterprise customer reports an outage that occurred during a system update. The customer claims they never received a warning.
  * *Resolution:* The agent checks internal notification logs to verify if the scheduled maintenance was announced at least 48 hours in advance. If the notification was sent properly, the agent provides the timestamp of the announcement, explains that scheduled maintenance is excluded from uptime calculations, and guides the customer to the public status page for historical proof. If the notification fell short of the required window, the agent escalates the ticket for SLA review.
* **Customer Scenario C:** A Business plan customer inquires about their current monthly uptime percentage during a minor incident.
  * *Resolution:* The agent directs the customer to the public status page, explaining that real-time operational metrics and historical availability are published there for complete transparency.

### 5. Example Phrasing for Agents

* **Addressing a Starter or Team plan inquiry:**
  > "Thank you for reaching out, and I apologize for any disruption you experienced during the recent downtime. Please note that our Starter and Team plans do not include an uptime SLA. However, I can confirm that our team has resolved the underlying issue, and our systems are fully operational. You can view our live system status at any time on our public status page."

* **Addressing a Business or Enterprise plan inquiry regarding an outage:**
  > "I understand how critical continuous availability is for your operations on the Business plan. Tasklane commits to a 99.9% monthly uptime for Business and Enterprise plans. I am gathering the specific timestamps of the recent incident to verify against our uptime calculations—keeping in mind that scheduled maintenance announced at least 48 hours in advance is excluded from this calculation. Let me escalate this to our specialist team to review your account for any applicable SLA considerations."

* **Addressing an inquiry about upcoming or ongoing maintenance:**
  > "We strive to keep our platform running smoothly, but occasional updates are necessary to maintain system performance. As long as scheduled maintenance is announced at least 48 hours in advance, those windows are excluded from our uptime calculations. You can always check our public status page to view upcoming maintenance schedules and current operational status."


## 7.2 SLA service credits

### Rule Description
Tasklane is committed to maintaining high availability for all registered accounts. When our platform fails to meet the guaranteed monthly uptime standards outlined in our primary service agreements, affected customers are entitled to service credits. These credits function as a reduction against future billing amounts. 

The exact value of the service credit is determined by the total percentage of monthly uptime achieved during the affected calendar month:
- If monthly uptime drops below 99.9%, the customer receives a credit of 10% of the monthly fee.
- If monthly uptime drops below 99.0%, the customer receives a credit of 25% of the monthly fee.

Regardless of the severity or frequency of downtime events within a single billing cycle, service credits are capped at 25% of the monthly fee. Furthermore, all issued service credits are applied strictly to future invoices and are never paid out in cash or direct bank transfers under any circumstances. 

To ensure eligibility, customers must formally request service credits within 30 days after the end of the affected month. Requests received outside of this timeframe will be automatically denied by the billing operations team.

### Reasoning
The service credit policy balances operational accountability with financial predictability. Providing credits for prolonged unavailability demonstrates Tasklane's dedication to reliability and compensates organizations for productivity interruptions. 

Applying credits exclusively to future invoices protects the company’s cash flow while providing immediate financial relief to the customer's ongoing subscription costs. The strict 30-day request window ensures that our finance and support teams can reconcile billing audits efficiently, preventing retrospective disputes over historical invoices that have already been closed and archived.

### Step-by-Step Procedure for Support Agents
When a customer contacts Support inquiring about SLA breaches or service credits, agents must execute the following procedure:

1. **Verify the Request Timeline:** Confirm that the customer's request was submitted within 30 days after the end of the affected month. If the request falls outside this window, inform the customer politely that the claim is time-barred.
2. **Review System Status Logs:** Access the internal status dashboard to verify whether the customer's account experienced downtime that breached the guaranteed monthly uptime thresholds during the specified month.
3. **Determine the Credit Tier:** Cross-reference the verified uptime percentage with the established tiers:
   - If the uptime fell below 99.9% (but remained at or above 99.0%), categorize the claim for a credit of 10% of the monthly fee.
   - If the uptime fell below 99.0%, categorize the claim for a credit of 25% of the monthly fee.
4. **Confirm the Maximum Cap:** Ensure that no combination of previous or concurrent requests exceeds the maximum allowable limit. Service credits are capped at 25% of the monthly fee.
5. **Create the Billing Ticket:** Escalate the validated request to the Billing Operations team via the internal ticketing system. Include the customer account ID, the affected calendar month, the verified uptime percentage, and the designated credit percentage.
6. **Communicate with the Customer:** Inform the customer that their request has been approved and that the credit will be applied directly to a future invoice. Reiterate that credits are never paid out in cash.

### Typical Customer Situations and Edge Cases
* **Customer requests a cash refund:** A customer experiences a severe outage, acknowledges that they are entitled to a credit, but insists on receiving a direct wire transfer or credit card refund. Agents must firmly explain that service credits are applied to future invoices and are never paid out in cash.
* **Late submission of claims:** A customer submits an SLA credit request for an outage that occurred several months ago, well past the allowable limit. Agents must deny the request, citing the requirement that customers must request service credits within 30 days after the end of the affected month.
* **Multiple minor outages in a single month:** A customer experiences multiple brief service interruptions. While the cumulative downtime brings the monthly uptime below the primary threshold, it does not breach the lower threshold. The agent must verify the exact calculations provided by engineering to ensure the customer is assigned the correct tier of 10% rather than the higher tier.
* **Requests exceeding the maximum limit:** A customer requests compensation that accumulates beyond the standard thresholds due to multiple distinct incidents in the same billing cycle. Agents must enforce the rule specifying that service credits are capped at 25% of the monthly fee, regardless of total accumulated downtime.

### Example Phrasing for Agents
* *Acknowledging a valid request within the timeframe:* "I have successfully verified the uptime logs for your account for last month. Because our monthly uptime fell below our guaranteed threshold during that period, I have submitted a request for your service credit. You will see this applied directly to an upcoming invoice."
* *Explaining the payout method:* "I understand you would prefer a direct refund to your bank account. However, our policy dictates that service credits are applied exclusively to future invoices and are never paid out in cash. This credit will automatically reduce the balance of your next billing cycle."
* *Addressing a late submission:* "Thank you for reaching out regarding the service disruption. However, our terms require that customers must request service credits within 30 days after the end of the affected month. Because this timeframe has passed, we are unfortunately unable to apply a credit for that month."
* *Explaining the maximum cap:* "While I note that your account experienced multiple interruptions, our policies state that service credits are capped at 25% of the monthly fee. I have ensured that the maximum allowable credit for this billing cycle has been requested for your account."


## 7.3 Incident communication

### Policy Rule

When a service disruption, performance degradation, or security event impacts Tasklane users, transparent, timely, and structured communication is vital. The policy of Tasklane requires that support agents, incident commanders, and communication leads follow a strict protocol to keep internal teams and external customers informed. 

During an active incident, the status page is updated at least every 30 minutes to provide stakeholders with the most accurate, up-to-date assessment of the situation, ongoing mitigation efforts, and estimated times of recovery. Silence breeds distrust; therefore, even if there is no new technical resolution to report, a scheduled status update must be posted to confirm that investigation and remediation are actively underway. Furthermore, accountability requires that a post-incident report is published within 5 business days for P1 incidents, detailing the root cause, timeline, and preventive measures implemented to avoid recurrence.

### Reasoning

Clear incident communication minimizes customer frustration, reduces inbound ticket volume, and protects the reputation of Tasklane. When users experience unexpected downtime or errors within their workspace, anxiety levels rise. By maintaining a predictable cadence of communication, we demonstrate control, competence, and reliability. 

Regular updates prevent customers from feeling ignored and eliminate the need for them to repeatedly contact support for basic status checks. This containment of inbound volume preserves support queue health, allowing agents to focus on high-severity tickets and enterprise accounts requiring specialized attention. Post-incident transparency reassures enterprise customers of our commitment to platform stability and provides them with the documentation necessary for their own internal compliance and auditing requirements.

### Step-by-Step Procedure for Support Agents

When an incident is declared, support agents must immediately transition to the communication workflow outlined below:

1. **Acknowledge and Monitor:** Upon notification of an active incident via internal communication channels, cease routine queue work designated for non-critical tickets and open the official Tasklane status page and internal incident bridge.
2. **Review Status Updates:** Read the latest status page communication issued by the incident commander. Internal agents must align all direct customer responses with the exact phrasing and technical scope published on the public status page. Do not speculate or promise unverified timelines.
3. **Handle Inbound Customer Inquiries:** When customers reach out via chat, email, or ticket regarding the outage, acknowledge their frustration empathetically, validate that the engineering team is investigating, and direct them to the status page for ongoing updates.
4. **Enforce the 30-Minute Cadence:** Ensure that status page communications are refreshed continuously. While the engineering or incident management team typically authors these updates, support leads must verify that the status page is updated at least every 30 minutes until the incident is fully resolved and the system returns to a nominal state.
5. **Post-Incident Phase:** Once engineering declares the incident resolved, verify that all systems are operational. For P1 incidents, inform inquiring enterprise customers that a comprehensive post-incident report is published within 5 business days, and make the published document available via the account manager or support portal upon request.

### Typical Customer Situations and Edge Cases

Support agents frequently encounter nuanced scenarios during and immediately following an incident. Applying this policy correctly requires understanding these typical situations and edge cases:

* **The Impatient Enterprise Customer:** An enterprise account manager or administrator demands immediate, granular technical details that have not yet been verified by engineering. *Resolution:* Agents must remain calm, validate the business impact, and explain that while engineers are working urgently, we only share verified information to prevent confusion, directing them to the status page updates.
* **Out-of-Cadence Inquiries:** A customer complains that an hour has passed without a new update during a prolonged outage. *Resolution:* Acknowledge the lapse if internal updates fell behind schedule, notify the incident commander immediately, and provide the customer with a personalized update while assuring them that the status page is being refreshed.
* **P1 Post-Incident Report Requests:** A customer asks for the post-incident report immediately after the system is restored. *Resolution:* Inform the customer that a post-incident report is published within 5 business days for P1 incidents, ensuring internal teams have adequate time to complete a thorough root cause analysis.
* **Perceived Minor Outages:** A customer reports an issue that has not yet been classified as a broad incident by engineering. *Resolution:* Treat the report with standard troubleshooting protocols. If multiple reports indicate a widespread issue, escalate immediately to the incident response team to determine if an official incident should be declared and the status page activated.

### Example Phrasing for Agents

Support agents should utilize clear, empathetic, and professional language when addressing customers during an incident. Below are approved examples for various customer touchpoints:

* **Initial Outage Acknowledgment:** "Hello [Customer Name], thank you for reaching out. We are currently investigating reports of performance issues affecting Tasklane workspaces. Our engineering team is actively working on a resolution, and you can track real-time progress on our status page at [Link]. We appreciate your patience."
* **Enforcing the Update Cadence:** "Hi [Customer Name], I understand this downtime is impacting your team's workflow. The status page is updated at least every 30 minutes with our latest findings and mitigation steps. I am monitoring the incident bridge closely and will share any new developments right here."
* **Addressing Post-Incident Reports for P1 Outages:** "Hello [Customer Name], I am glad to confirm that our systems have fully recovered from today's P1 incident. As part of our standard operating procedure, a post-incident report is published within 5 business days, which will outline the root cause and steps we have taken to prevent similar occurrences. I will ensure this report is sent directly to your inbox as soon as it is available."
* **Managing Unverified Technical Speculation:** "I completely understand why you would like to know the exact root cause of this error. Because our engineers are still diagnosing the system, I cannot confirm the underlying trigger just yet. We are updating the status page frequently with verified information as soon as it becomes available."


## 8.1 Data export

### 1. Policy Overview and Rule
Tasklane is committed to data portability, ensuring that workspace administrators retain full ownership and control over their generated content. Workspace data can be exported as CSV or JSON from Settings > Export. In addition to core textual and structural workspace data, attachments are exported as a ZIP archive. 

For large workspaces, system resources must be managed carefully to maintain platform stability and performance. Therefore, exports of workspaces larger than 10 GB are prepared in the background and a download link is emailed to the requesting administrator upon completion. To maintain security and protect sensitive organizational data, export download links are valid for 7 days. Once this validity period expires, the export package is permanently purged from our generation servers, and a new export must be initiated if the data is still required.

### 2. Reasoning
Data export functionality is critical for customer compliance, disaster recovery, platform migration, and internal auditing. Providing clear, structured export formats (CSV and JSON) allows administrators to integrate Tasklane data into third-party business intelligence tools or archival systems seamlessly. Handling attachments as a ZIP archive preserves the hierarchical and contextual association of files without cluttering raw data records. 

The threshold mechanism for workspaces larger than 10 GB prevents server timeouts and ensures that heavy database queries do not degrade the user experience for other concurrent platform users. By processing these large requests asynchronously in the background, Tasklane maintains high availability while guaranteeing data integrity. Finally, the strict 7-day expiration window for download links mitigates the security risks associated with lingering static URLs that grant direct access to sensitive corporate backups.

### 3. Step-by-Step Procedure for Support Agents
When a customer contacts Support regarding data exports, agents must follow this strict sequence of actions to diagnose, guide, or resolve the inquiry:

1. **Verify Identity and Permissions:** Confirm that the user contacting Support is an authorized workspace administrator. Agents must never initiate or discuss exports with standard members or guests due to data privacy policies.
2. **Identify Workspace Size:** Ask the user or check internal administrative tools to determine the approximate size of the workspace. 
3. **Guide the Export Path:** Direct the administrator to navigate to **Settings > Export** within the Tasklane application interface.
4. **Instruct on Formats:** Inform the user that they can select their preferred format (CSV or JSON) and that attachments are exported as a ZIP archive.
5. **Manage Expectations for Large Workspaces:** If the workspace is larger than 10 GB, explicitly inform the user that the export will be prepared in the background and a download link will be emailed to them once complete. Advise them not to close the browser prematurely, as the job runs on the server side.
6. **Address Download Link Expiry:** Remind the user that export download links are valid for 7 days. Advise them to download and securely store their archive immediately upon receipt.
7. **Escalate Unfinished Jobs:** If a background export fails or does not arrive after an extended period, collect the workspace ID and user email, then escalate the ticket to the Tier 2 Engineering Support queue for background job inspection.

### 4. Typical Customer Situations and Edge Cases

* **Scenario A: User cannot find the export option.**
  * *Context:* A standard workspace member requests an export because they need a backup of their project boards.
  * *Resolution:* The agent must explain that export permissions are restricted to workspace administrators for security reasons. The agent should advise the user to contact their internal workspace owner or IT department to request the export on their behalf.

* **Scenario B: Confusion over large workspace background processing.**
  * *Context:* An administrator of a massive workspace initiates an export, expects an instant download, and panics when the page does not yield a file immediately.
  * *Resolution:* The agent should reassure the user that exports of workspaces larger than 10 GB are prepared in the background and a download link is emailed. The agent must verify that the user checks the correct inbox associated with their administrator account.

* **Scenario C: Expired download links.**
  * *Context:* An administrator downloaded the CSV and JSON files from an export email received several weeks ago, but realizes they also need the attachment ZIP archive, only to find the link is broken.
  * *Resolution:* The agent must explain that export download links are valid for 7 days. Because the link has expired and the file has been purged, the agent must guide the administrator to return to **Settings > Export** to generate a fresh export package.

* **Scenario D: Missing attachments in CSV/JSON.**
  * *Context:* A user complains that their exported CSV or JSON files do not contain the actual binary files of uploaded documents and images.
  * *Resolution:* Clarify that core workspace data is exported as CSV or JSON from Settings > Export, while attachments are exported separately as a ZIP archive. Guide the user to ensure they downloaded both the data export and the attachment archive.

### 5. Example Phrasing for Support Agents

* **Guidance on navigation and formats:**
  > "To export your workspace data, please navigate to **Settings > Export** in your Tasklane dashboard. From there, you can choose to export your workspace data as CSV or JSON. Please note that your attachments are exported as a ZIP archive."

* **Explaining large workspace processing:**
  > "Because your workspace is larger than 10 GB, the export file is being prepared in the background to ensure optimal system performance. You do not need to keep your browser window open; a download link will be emailed to you as soon as the background generation process is complete."

* **Addressing link expiration:**
  > "For security purposes, export download links are valid for 7 days. Because your previous link has now expired, the file has been securely removed from our servers. You can easily generate a new export package by returning to **Settings > Export** in your workspace."


## 8.2 Data import and integrations

### Rule
Tasklane supports data migration and collaboration workflows through structured data imports and a curated set of native external tool connections. Specifically, Tasklane imports projects from CSV files, subject to a strict capacity limit where the maximum size of a single file upload is 250 MB. Furthermore, Tasklane provides native integrations for Slack, Google Drive, GitHub and Microsoft Teams. These native integrations are maintained by Tasklane; however, third-party outages are outside Tasklane's SLA. Support agents must adhere strictly to these defined boundaries when troubleshooting import failures or third-party connection disruptions.

### Reasoning
Providing structured data import capabilities ensures customers can transition existing project pipelines into Tasklane efficiently. Enforcing a strict upload limit protects system performance, resource allocation, and storage stability across shared database environments. Similarly, native platform connections streamline cross-functional workflows, but because external platforms operate outside Tasklane’s proprietary infrastructure, establishing clear operational boundaries regarding third-party stability prevents mismanaged customer expectations, incorrect SLA breach claims, and unnecessary escalation loops.

### Step-by-Step Procedure for Support Agents

1. **Verify Import Format and Size Constraints:**
   * When a customer reports a project import failure, request the source file immediately.
   * Confirm that the file format is strictly CSV. Tasklane does not natively parse proprietary spreadsheet formats, XML, or database dumps directly through the standard project import wizard.
   * Check the file properties to verify that the file size complies with the rule: the maximum size of a single file upload is 250 MB. If the file exceeds this boundary, instruct the customer to split their dataset into smaller, compliant files.

2. **Diagnose CSV Formatting Errors:**
   * If the file is within the permitted size limit but fails to parse, inspect the header row for mandatory Tasklane fields (e.g., task name, status, assignee email).
   * Advise the customer to check for unescaped commas, broken string quotes, or mismatched column counts that disrupt standard CSV parsing.

3. **Triage Native Integration Issues:**
   * When a customer reports a disruption involving Slack, Google Drive, GitHub or Microsoft Teams, first check internal system status pages to determine if the issue stems from Tasklane's core integration service.
   * If Tasklane's integration service is operating normally, verify whether the disruption is caused by a third-party service degradation. Remind the customer that integrations are maintained by Tasklane; third-party outages are outside Tasklane's SLA.

4. **Execute Troubleshooting Steps for Native Integrations:**
   * For authentication-related integration failures, guide the customer to revoke permissions within the respective third-party application, clear browser cache, and re-authorize the integration connection through the Tasklane settings panel.
   * If logs indicate a persistent API handshake failure originating from the external platform, advise the customer to monitor the respective third-party status dashboard while Tasklane engineering investigates internal service health.

### Typical Customer Situations and Edge Cases

* **Scenario A: Oversized CSV Import Attempt.** A customer attempts to upload a comprehensive enterprise project archive structured as a single CSV file that exceeds the size limit. The system rejects the upload with an error notification. The agent must explain the constraint clearly without promising custom limit increases.
* **Scenario B: External Service Downtime.** A customer complains that GitHub notifications or Slack webhooks are failing to deliver updates from Tasklane projects. Upon checking, the support agent discovers that the third-party platform is experiencing a documented global outage. The agent must apply the policy regarding third-party service boundaries.
* **Scenario C: Unsupported File Formats.** A customer attempts to upload an Excel workbook (`.xlsx`) or a JSON export from a competing project management tool, expecting the CSV import engine to process it automatically. The agent must guide the customer on how to export their data correctly into a compliant CSV format.

### Example Phrasing for Agents

* **Regarding CSV size limits:** 
  > "I understand you are eager to bring your existing project history into Tasklane. To ensure a successful migration, please note that the maximum size of a single file upload is 250 MB. If your current export exceeds this, we recommend splitting your data into multiple CSV files and importing them sequentially."

* **Regarding unsupported file types:** 
  > "Tasklane imports projects from CSV files. It looks like your current document is in an alternate format. Please convert your spreadsheet into a standard CSV file format and ensure it meets our system requirements before attempting the upload again."

* **Regarding third-party integration outages:** 
  > "We are aware that some users are experiencing delays with the Slack integration today. While native integrations are maintained by Tasklane, this current disruption is being caused by an active service incident on the Slack platform. Because third-party outages are outside Tasklane's SLA, our team is monitoring their official status page while their engineers work toward a resolution."


## 8.3 API usage

### Rule
Tasklane provides a public REST API to allow customers to automate workflows, integrate external tools, and build custom applications on top of our platform. Access to this interface is governed by specific subscription tier requirements, strict throughput limits, and administrative security controls. 

Support agents must understand these parameters thoroughly to assist customers with API connectivity, error diagnosis, and administrative key management. The public REST API is available on Team, Business and Enterprise plans. Accounts on plans other than Team, Business, and Enterprise do not have access to the public REST API and must upgrade their subscription if they require programmatic integration.

To maintain system stability, platform performance, and fair resource distribution across all hosted environments, the API rate limit is 600 requests per minute per workspace. This limit is calculated dynamically on a rolling window basis for the entire workspace, aggregating all API keys and integrations associated with that specific workspace identifier. Requests above the limit receive HTTP status 429 (Too Many Requests). When an automated client or integration exceeds this threshold, the API immediately halts processing of the excess traffic and returns the 429 status code until the rolling window clears.

Regarding security and credential lifecycle management, API keys can be rotated by workspace admins at any time. Support agents must never generate, view, or store raw API keys on behalf of a customer. Instead, agents must guide administrators through the self-service interface to handle key generation, revocation, and rotation safely.

### Reasoning
The governance of API access ensures high availability and equitable performance for all Tasklane customers. Opening the public REST API exclusively to Team, Business and Enterprise plans aligns programmatic capabilities with advanced organizational needs, while incentivizing plan upgrades for lower-tier users who require automation. 

Enforcing a strict rate limit protects our underlying infrastructure from runaway scripts, infinite loops, and distributed denial-of-service vectors, ensuring that core workspace operations remain responsive for all users. Returning an explicit HTTP status 429 standardizes error handling for developers, allowing external applications to implement exponential backoff and retry logic gracefully. 

Finally, restricting key rotation capabilities strictly to workspace admins upholds enterprise security standards. Permitting only authorized administrative personnel to rotate API keys prevents unauthorized users from compromising integrations, ensures clear audit trails, and mitigates social engineering risks.

### Step-by-step procedure for support agents
When a customer contacts support regarding API connectivity, rate limitations, or authentication, agents must adhere to the following workflow:

1. **Verify subscription eligibility:**
   * Review the customer's account details in the internal CRM to confirm their current plan.
   * Verify that the workspace is on the Team, Business, or Enterprise plan.
   * *If ineligible:* Inform the customer politely that the public REST API requires an upgrade to the Team, Business, or Enterprise plan.
   * *If eligible:* Proceed to the next diagnostic step.

2. **Diagnose rate limit and connectivity inquiries:**
   * Ask the customer for the specific HTTP status codes returned by their application logs.
   * Check if the customer is receiving HTTP status 429.
   * If status 429 is observed, confirm that the client-side application is respecting the rate limit. Remind the customer that the API rate limit is 600 requests per minute per workspace, and advise them to implement request batching, caching, or rate-limiting logic within their custom application code.

3. **Assist with API key management and rotation:**
   * Verify whether the user contacting support holds the workspace administrator role.
   * *If the user is not an admin:* Direct them to contact their internal workspace administrator to request changes. Remind them that API keys can be rotated by workspace admins at any time.
   * *If the user is an admin:* Provide step-by-step navigational guidance for the Tasklane admin dashboard so they can securely generate, revoke, or roll over their credentials independently.

### Typical customer situations and edge cases
* **Customer on a lower-tier plan attempting to use the API:** A user on a Starter or Free plan reaches out because their curl command or custom script returns an authentication or authorization error. The agent must verify the plan level, explain that the public REST API is available on Team, Business and Enterprise plans, and present upgrade options.
* **Customer hitting rate limits during peak synchronization:** A Business plan customer runs a heavy data migration script and encounters widespread failures. The agent investigates server logs, confirms that the client is exceeding the threshold, and clarifies that the API rate limit is 600 requests per minute per workspace. The agent guides the customer on refactoring their code to stay under this limit.
* **Customer requesting manual key rotation by support:** An administrator demands that the support agent reset or generate a new API key on their behalf due to an alleged security breach. The agent must refuse to handle the key directly, cite security policies, and instruct the admin on how API keys can be rotated by workspace admins at any time via the settings panel.
* **Distributed scripts sharing a single workspace:** A customer uses multiple independent third-party services that all integrate with the same Tasklane workspace. Collectively, these services exceed the throughput threshold and trigger HTTP status 429 errors. The agent must explain that the limit applies to the workspace globally across all integrations, requiring the customer to coordinate their integration workloads.

### Example phrasing agents may use
* *"I have checked your account details, and I see your workspace is currently on our Standard plan. Please note that the public REST API is available on Team, Business and Enterprise plans. To take advantage of our API endpoints and build custom integrations, you will need to upgrade your subscription to one of these eligible plans."*
* *"When your application receives an HTTP status 429, it indicates that your integration has exceeded the throughput threshold. Please keep in mind that the API rate limit is 600 requests per minute per workspace. We recommend implementing a retry mechanism with exponential backoff in your script to handle traffic spikes smoothly."*
* *"For security and compliance reasons, our support team cannot view, generate, or rotate API keys on your behalf. However, you have full control over your credentials: API keys can be rotated by workspace admins at any time directly from your workspace security settings."*
* *"Because multiple applications are communicating with your Tasklane environment simultaneously, their combined traffic is causing your requests to receive HTTP status 429 responses. Since the rate limit is enforced per workspace rather than per individual key, you may want to review the polling frequency of your connected services to stay within the 600 requests per minute boundary."*


## 8.4 Storage limits

### 1. Overview and Policy Rule

Tasklane provides tiered storage allowances to accommodate the operational needs of different subscription plans. Support agents must understand and enforce the following exact storage thresholds per workspace:

*   **Starter Plan:** Includes 5 GB of storage per workspace.
*   **Team Plan:** Includes 100 GB of storage per workspace.
*   **Business and Enterprise Plans:** Include unlimited storage per workspace.

When a workspace on the Starter or Team plan reaches its maximum allocated storage capacity, additional space cannot be provisioned automatically without an adjustment to the subscription. Instead, extra storage for Starter and Team plans is sold in blocks of 50 GB for EUR 5 per month. 

---

### 2. Reasoning Behind the Policy

These storage limits are structured to ensure fair resource allocation across our multi-tenant SaaS infrastructure while providing a predictable scaling path for growing organizations. By aligning storage tiers with our core subscription plans, we ensure that individual users and small teams have sufficient baseline capacity for text, task attachments, and project documentation, while scaling smoothly into higher tiers or add-on blocks as media and file-sharing requirements expand. Offering modular add-on blocks prevents customers from being forced into an immediate, full plan upgrade when they only require additional file capacity rather than advanced organizational features.

---

### 3. Step-by-Step Procedure for Support Agents

When a customer contacts Support regarding storage capacity constraints, file upload errors, or requests for additional space, agents must adhere to the following workflow:

1.  **Verify Workspace Subscription and Current Usage:**
    *   Access the internal admin panel and locate the customer’s workspace ID.
    *   Confirm the active plan (Starter, Team, Business, or Enterprise).
    *   Check the current storage consumption metrics against the workspace plan limit.

2.  **Determine the Appropriate Resolution Path:**
    *   *If the workspace is on Business or Enterprise:* Inform the customer that their plan includes unlimited storage. If they are experiencing upload errors, escalate the issue to the Technical Support Tier to investigate potential bug or system limits unrelated to storage capacity.
    *   *If the workspace is on Starter or Team and has not reached the limit:* Advise the customer of their remaining storage capacity and share documentation on best practices for file management.
    *   *If the workspace is on Starter or Team and has reached or exceeded the limit:* Present the available upgrade paths or storage add-ons.

3.  **Process Storage Add-ons or Plan Changes:**
    *   Explain that extra storage for Starter and Team is sold in blocks of 50 GB for EUR 5 per month. 
    *   If the customer agrees to purchase an add-on, navigate to the billing management interface, provision the requested number of 50 GB blocks, and confirm the recurring monthly charge of EUR 5 per block.
    *   Alternatively, recommend upgrading the overall workspace subscription to Team (if currently on Starter) or Business (if requiring advanced features and unlimited storage).

4.  **Document the Interaction:**
    *   Log the storage inquiry, the plan details, and any billing adjustments in the CRM ticket notes for future reference.

---

### 4. Typical Customer Situations and Edge Cases

#### Situation A: The Starter Workspace Reaches Capacity
A customer on the Starter plan contacts support stating they can no longer upload project attachments because they have hit their workspace threshold.
*   **Agent Action:** Confirm that the Starter plan includes 5 GB of storage per workspace. Explain that they can either clean up existing files, purchase extra storage in blocks of 50 GB for EUR 5 per month, or upgrade to the Team plan, which includes 100 GB of storage per workspace.

#### Situation B: Multiple Add-on Blocks Requested
A Team plan workspace has exhausted its 100 GB allocation and requires substantial additional space for media assets. The customer asks if they can purchase fractional or custom-sized storage amounts (e.g., 10 GB or 25 GB).
*   **Agent Action:** Politely clarify that extra storage is strictly sold in fixed blocks of 50 GB for EUR 5 per month. Calculate how many 50 GB blocks are required to meet their projected needs and present the total monthly cost.

#### Situation C: Business Plan Upload Failures
A customer on the Business plan reports that an upload failed with a "storage limit exceeded" notification.
*   **Agent Action:** Reassure the customer that Business and Enterprise include unlimited storage. Since the workspace is not subject to a capacity restriction, treat the report as a technical defect. Check file size restrictions per single upload and escalate to engineering if the file size is within normal parameters.

---

### 5. Example Agent Phrasing

Agents should use clear, professional, and empathetic language when addressing storage inquiries. Below are approved phrasing templates:

*   **Explaining plan allowances:**
    > "I checked your account details, and I can see your workspace is currently on the Starter plan, which includes 5 GB of storage per workspace. If your team requires more room for attachments and files, you can purchase extra storage in blocks of 50 GB for EUR 5 per month, or you can upgrade to our Team plan, which provides 100 GB of storage per workspace."

*   **Explaining add-on terms:**
    > "I would be happy to help you expand your workspace capacity. Extra storage for Starter and Team plans is sold in blocks of 50 GB for EUR 5 per month. Since you mentioned needing space for your upcoming media files, adding one 50 GB block will bring your total workspace capacity to [Total GB] for an additional EUR 5 per month."

*   **Addressing Business/Enterprise customers:**
    > "Please don't worry about file sizes or capacity constraints—Business and Enterprise include unlimited storage. Because your workspace is not bound by a storage limit, I am going to investigate why you received that error message and work with our technical team to resolve this upload issue right away."


## 9.1 Privacy and GDPR requests

Tasklane processes personal data under the GDPR. As a modern Software-as-a-Service provider handling professional workflows and team collaboration tools, maintaining absolute compliance with regional privacy frameworks is a core operational priority. Support agents serve as the frontline for managing inquiries regarding data governance, privacy rights, and regulatory compliance. This section establishes the mandatory policies, reasoning, and procedures support agents must follow when processing data privacy and GDPR requests from workspace administrators, standard users, and external data subjects.

### Rule and Policy Overview

All interactions involving customer data privacy must be handled with strict adherence to data protection regulations. The company’s foundational data commitments include:

*   Tasklane processes personal data under the GDPR.
*   Data subject access and deletion requests are completed within 30 days.
*   A Data Processing Agreement is available to all paid customers in Settings > Legal.
*   Customer data is hosted in the EU (Frankfurt and Amsterdam).

These stipulations are non-negotiable and apply globally to all user accounts, regardless of the physical location of the individual initiating the request, provided they interact with data processed by Tasklane.

### Reasoning

The General Data Protection Regulation mandates strict legal obligations for data controllers and data processors. Operating transparently and executing data subject rights promptly safeguards user trust, avoids severe financial penalties, and aligns with the corporate mission of ethical data stewardship. By maintaining data residency within the EU (Frankfurt and Amsterdam) and providing direct access to a standardized Data Processing Agreement in Settings > Legal, Tasklane minimizes administrative friction for paid customers seeking compliance documentation. Adhering strictly to the maximum processing duration ensures that all requests are managed predictably and transparently.

### Step-by-Step Procedure for Support Agents

When an inbound ticket or chat message regarding privacy, data access, or data deletion is received, support agents must execute the following workflow:

1.  **Verify User Identity and Authorization:** 
    Confirm the identity of the requester. If the user is requesting workspace-wide data deletion or access, verify that they hold the Workspace Owner or Admin role. If the request comes from an end-user regarding their individual profile data, confirm the email address matches the account in question.
2.  **Determine the Nature of the Request:**
    *   *Data Processing Agreement (DPA) inquiries:* Direct the user immediately to the self-service location. Inform them that a Data Processing Agreement is available to all paid customers in Settings > Legal.
    *   *Data Residency inquiries:* Inform the user regarding infrastructure location. Confirm that customer data is hosted in the EU (Frankfurt and Amsterdam).
    *   *Data Subject Access Requests (DSAR) or Deletion Requests:* Log the ticket under the specialized privacy category and initiate the fulfillment workflow.
3.  **Execute Request Fulfillment:**
    For data access or deletion requests, route the ticket to the Data Protection Operations queue. Ensure the internal tracking system notes the exact date of receipt. Confirm that the operational workflow completes all necessary data retrieval or erasure actions so that data subject access and deletion requests are completed within 30 days.
4.  **Confirm Completion to the User:**
    Once the engineering or privacy operations team confirms the execution of the access or deletion request, send a formal confirmation to the customer outlining that their request has been fully processed.

### Typical Customer Situations and Edge Cases

#### Scenario A: Enterprise Customer Requesting a Custom DPA
A procurement representative from a paid corporate customer reaches out via email asking Tasklane to sign their proprietary, custom Data Processing Agreement addendum. 
*   *Handling:* Agents must explain that Tasklane operates under a standardized framework designed to scale efficiently while maintaining full compliance. Agents should guide the customer to the platform interface, noting that a Data Processing Agreement is available to all paid customers in Settings > Legal. Custom modifications to this agreement are generally restricted unless enterprise volume thresholds apply, which must be escalated to the Account Executive team.

#### Scenario B: Individual User Requesting Complete Account Erasure
A former team member requests that their personal profile, historical comments, and task assignments be entirely deleted from a workspace they no longer belong to.
*   *Handling:* Verify the identity of the user. If the user is an active member of a workspace, advise them that individual account deletion removes personal profile data, but workspace-level records controlled by the Workspace Owner may require administrative coordination. Once verified and escalated, ensure the underlying systems complete the removal protocol so that data subject access and deletion requests are completed within 30 days.

#### Scenario C: Inquiry Regarding Where Data Physically Resides
A security auditor from a prospective or active customer asks for precise details concerning database clustering and server locations for compliance mapping.
*   *Handling:* Reassure the customer regarding infrastructure security. Explicitly state that customer data is hosted in the EU (Frankfurt and Amsterdam). Avoid speculating on future data center expansions or unlisted third-party sub-processors.

#### Scenario D: Free-Tier User Requesting a DPA
A user on the free tier of Tasklane submits a support ticket requesting a countersigned Data Processing Agreement.
*   *Handling:* Politely inform the user that DPAs are provisioned for accounts on paid tiers. Guide them on how to upgrade their workspace, and inform them that a Data Processing Agreement is available to all paid customers in Settings > Legal upon completion of the upgrade.

### Example Phrasing for Support Agents

Support agents should maintain a professional, reassuring, and precise tone. Below are approved templates and phrasing options for common interactions:

*   **For DPA Inquiries:**
    "Hello [Name], thank you for reaching out regarding our data governance policies. Please note that a Data Processing Agreement is available to all paid customers in Settings > Legal. You can easily view, download, or execute this agreement directly from your workspace dashboard."

*   **For Data Residency Inquiries:**
    "Hello [Name], security and privacy are top priorities at Tasklane. We want to confirm that customer data is hosted in the EU (Frankfurt and Amsterdam) to ensure high standards of data protection and regulatory alignment."

*   **For General Regulatory Inquiries:**
    "Hello [Name], we understand the importance of strict compliance. Tasklane processes personal data under the GDPR. If you are submitting a formal access or deletion request, please rest assured that data subject access and deletion requests are completed within 30 days of verification."

*   **Confirming Deletion Request Receipt:**
    "Hello [Name], we have received your formal request regarding your personal data. Your ticket has been logged with our privacy operations team. Please be advised that data subject access and deletion requests are completed within 30 days. We will follow up with you via this ticket as soon as the process is finalized."


## 9.2 Handling personal data in support

### Policy Rule

Tasklane support agents regularly process customer inquiries that may involve sensitive information. Safeguarding customer data is a foundational obligation for all support personnel. Agents must adhere to strict security boundaries when managing information shared across ticketing channels, live chat, and email. 

Specifically, agents must not ask customers to send full card numbers, passwords or identity documents by email or chat. These communication channels are not designed for the transmission of high-risk credentials and documents. If a customer sends a full card number, the agent asks them to remove it and to contact their bank if they are concerned. 

For auditing, quality assurance, and continuity of care, support conversations are retained for 24 months. Agents must inform customers of this retention standard when relevant and ensure all internal notes reflect accurate, professional summaries of customer interactions without unnecessarily duplicating high-risk data.

### Reasoning

The protection of personal data preserves customer trust and ensures compliance with relevant data privacy regulations. Financial details, authentication credentials, and government-issued identification documents represent high-value targets for malicious actors. Transmitting this data through standard support ticketing systems or chat interfaces introduces significant security vulnerabilities, as these channels may be accessible by multiple support staff or subject to unauthorized interception if an end-user account is compromised. 

By prohibiting the collection of full card numbers, passwords, and identity documents, Tasklane minimizes its data footprint and reduces liability. Prompt remediation when a customer inadvertently shares sensitive data prevents prolonged exposure within our internal systems. Furthermore, maintaining a defined retention period for support conversations balances the operational need for historical context with data minimization principles.

### Step-by-Step Procedure for Support Agents

When interacting with customers, agents must follow this sequential procedure to ensure data protection compliance:

1. **Review incoming messages:** Carefully examine all incoming support requests, screenshots, attachments, and chat transcripts before responding.
2. **Identify prohibited data:** Check if the customer has included a full card number, password, or identity document.
3. **If prohibited data is present (specifically a full card number):**
   - Immediately cease processing the ticket for standard troubleshooting until the remediation steps below are initiated.
   - Reply to the customer using the approved phrasing, instructing them to remove the sensitive data.
   - Advise the customer to contact their bank if they have concerns regarding potential exposure.
4. **If passwords or identity documents are received:**
   - Instruct the customer to delete the transmission immediately.
   - Advise them to reset their password via official Tasklane account settings if a password was exposed.
   - Escalate to a team lead if an identity document was uploaded, ensuring secure internal redaction procedures are applied.
5. **Redact and purge:** Ensure that any logs, chat transcripts, or ticket fields containing the prohibited data are properly handled in accordance with privacy protocols.
6. **Continue support:** Proceed with the legitimate troubleshooting request only after the risk has been mitigated.

### Typical Customer Situations and Edge Cases

#### Scenario A: The Proactive Payment Update
A customer is experiencing difficulty updating their billing details and replies to an email thread with a photograph of their physical credit card, displaying the full card number, expiry date, and CVV. 
* **Handling:** The agent must not save the image or acknowledge the card details in the ticket. The agent must instruct the customer to delete the message or redact the image, and direct them to their bank if they are concerned. The agent should then point the customer to the secure billing portal within their Tasklane account settings.

#### Scenario B: Troubleshooting Login Issues
A customer frustrated by repeated login failures sends their current account password in plain text via live chat so the agent can "log in for them to test it."
* **Handling:** The agent must decline to receive the password, remind the customer that Tasklane staff will never ask for passwords, and instruct them to use the self-service password reset tool.

#### Scenario C: Verification Requests
A customer believes their account has been accessed by an unauthorized third party and offers to email a copy of their passport or driver's license to prove their identity.
* **Handling:** The agent must politely decline the offer, explaining that identity documents cannot be accepted via email or chat, and guide the customer through authorized account recovery verification methods.

#### Scenario D: Retention Inquiries
A customer asks how long their chat history and support tickets will remain accessible in the Tasklane helpdesk system after their issue is resolved.
* **Handling:** The agent informs the customer that support conversations are retained for 24 months.

### Example Phrasing for Agents

Agents should use the following approved phrasing when responding to situations involving sensitive data:

* **When a customer sends a full card number:**
  > "Thank you for reaching out to Tasklane support. I noticed that your recent message includes your full card number. For your security, please delete or redact this information immediately. If you have any security concerns regarding this card, we recommend that you contact your bank directly. Going forward, please update your payment details exclusively through your secure Tasklane account billing portal."

* **When a customer sends a password:**
  > "Thank you for contacting Tasklane support. Please note that we cannot accept passwords via email or chat, and our staff will never ask for your password. If you are experiencing login issues, please use our secure password reset feature on the login page."

* **When a customer sends an identity document:**
  > "Thank you for getting in touch. For your privacy and security, please do not send identity documents through chat or email. We cannot accept or process identification documents through these channels. Let us review alternative verification methods available for your account."

* **When a customer asks about data retention:**
  > "For your reference, support conversations are retained for 24 months within our system to ensure we can provide consistent assistance across your historical inquiries."


## 9.3 Security reports

### Rule
Tasklane maintains a strict protocol for handling security vulnerabilities reported by external researchers, customers, and members of the public. All vulnerability reports must be directed to the security team via the responsible disclosure page. Support agents must not attempt to triage, investigate, or validate technical vulnerability reports themselves. 

Upon receipt of a report via the designated channel, the security team acknowledges a vulnerability report within 2 business days. Furthermore, Tasklane does not run a paid bug bounty program. Under no circumstances should any support agent promise financial compensation, monetary rewards, or swag to reporters.

### Reasoning
Security vulnerabilities require specialized technical evaluation to protect customer data and maintain platform integrity. Ingressing security reports through unauthorized channels—such as standard support tickets, live chat, or direct employee emails—creates severe risks of information loss, delayed response times, and unencrypted transmission of sensitive technical data. 

Directing all reports through the responsible disclosure page ensures proper tracking and adherence to legal and technical safety frameworks. Maintaining a clear stance on compensation prevents legal liability, fraudulent claims, and expectations of monetary rewards that the company does not support.

### Step-by-Step Procedure for Support Agents
When a customer or security researcher submits a security vulnerability report through an unauthorized channel (e.g., standard support ticket, email, or live chat), support agents must follow these exact steps:

1. **Cease Troubleshooting:** Do not ask for proof of concept, reproduction steps, or log files through standard support channels. Do not click on any links provided by the reporter.
2. **Classify and Tag:** Apply the internal "Security Escalation" tag to the ticket to flag it for the administrative queue.
3. **Redirect the Reporter:** Inform the reporter that security concerns must be submitted through the proper official channel. 
4. **Provide the Correct URL:** Direct the reporter to submit their findings via the responsible disclosure page.
5. **Manage Expectations:** State clearly that the security team acknowledges a vulnerability report within 2 business days once submitted through the correct channel.
6. **Clarify Compensation Policy:** Explicitly inform the reporter that Tasklane does not run a paid bug bounty program, while thanking them for helping secure the platform.
7. **Close the Support Ticket:** Set the ticket status to "Closed" or "Resolved" once the redirection message has been sent, ensuring all future communication regarding the security matter occurs exclusively through the security team's designated workflow.

### Typical Customer Situations and Edge Cases

#### Situation 1: The Well-Meaning Customer
A customer notices an unexpected error message or a minor UI glitch that they believe represents a security flaw. They report this in a live chat session and ask if they will receive a reward or account credit for finding it.
* **Agent Handling:** The agent must politely redirect the user to the responsible disclosure page, clarify that the security team acknowledges a vulnerability report within 2 business days, and explicitly state that Tasklane does not run a paid bug bounty program.

#### Situation 2: The Independent Security Researcher
An external security researcher emails the CEO or a public support alias with a detailed proof-of-concept regarding a potential remote code execution or cross-site scripting vulnerability. They demand a monetary payout before they publish their findings.
* **Agent Handling:** The support agent (or any general staff member who receives this email) must immediately forward the message to the security team, reply to the researcher with a link to the responsible disclosure page, note the 2 business days acknowledgement window, and reiterate that Tasklane does not run a paid bug bounty program. The employee must not negotiate terms or acknowledge the validity of the bug.

#### Situation 3: The Hostile Threat Actor
An individual contacts support claiming to have exfiltrated database records and threatens to leak them unless a financial demand is met.
* **Agent Handling:** This transitions from a standard security report to a critical security incident. The support agent must immediately escalate the ticket to the Security Operations Center and the legal team. The agent must not engage in negotiations, must not confirm the validity of any claims, and must direct all communication to the responsible disclosure page while following internal incident response escalation paths.

### Example Phrasing for Agents

* **Redirection and Channel Clarification:** 
  > "Thank you for reaching out regarding this security concern. To ensure your report is handled with the highest level of confidentiality and reviewed by the appropriate specialists, please submit your findings directly to our security team via the responsible disclosure page."

* **Setting Response Expectations:** 
  > "Once your report has been properly submitted through the responsible disclosure page, the security team acknowledges a vulnerability report within 2 business days."

* **Addressing Compensation and Bounty Questions:** 
  > "We greatly appreciate the security research community helping us keep Tasklane safe. However, please be advised that Tasklane does not run a paid bug bounty program."


## 10.1 Feature requests and roadmap

Customer inquiries regarding new product capabilities, enhancements, and workflow modifications are a vital source of insight for the Tasklane engineering and product management teams. At the same time, managing expectations regarding product development requires strict adherence to communication boundaries. This section outlines the official policy, underlying reasoning, and operational procedures for handling feature requests and roadmap inquiries within Tasklane support operations.

### 1. The Core Policy Rules

Support agents must adhere to two absolute mandates when handling feature requests:

1. **Public Roadmap Logging:** All customer feature requests must be logged on the public roadmap board. Agents must direct customers to this platform rather than attempting to track requests exclusively within internal ticketing systems.
2. **No Commitments on Timelines or Delivery:** Agents must never promise whether or when a feature will be built. 

These rules protect Tasklane from contractual liabilities, prevent customer dissatisfaction arising from delayed or altered product cycles, and ensure that product management retains full autonomy over the strategic direction of the Tasklane application.

### 2. Reasoning and Operational Philosophy

The product roadmap of Tasklane is driven by a comprehensive analysis of user demand, technical feasibility, architectural scalability, and overarching company strategy. When support agents make informal promises or speculate about future releases, it creates binding expectations that the company may be unable to fulfill. 

By directing customers to the public roadmap board where they can vote for existing requests, Tasklane empowers users to contribute directly to the prioritization process in a transparent environment. This crowdsourced visibility ensures that the product team evaluates demand based on aggregated community data rather than isolated support interactions. Consequently, agents must maintain a supportive yet neutral stance, validating the customer's workflow need without speculating on development outcomes.

### 3. Step-by-Step Procedure for Support Agents

When a customer submits a feature request or asks about the future development status of a specific capability, agents must execute the following procedure:

1. **Acknowledge and Validate:** Express appreciation for the customer's feedback. Validate their operational workflow and explain *why* the suggested improvement makes sense in the context of their use case.
2. **Search Existing Entries:** Review the public roadmap board to determine if the requested feature has already been logged by another user.
3. **Direct and Encourage Voting:** 
   * If the request already exists, provide the direct URL to the roadmap item and instruct the customer to cast their vote to increase its visibility.
   * If the request does not exist, guide the customer on how to submit a new entry directly on the public roadmap board.
4. **Enforce the Non-Commitment Rule:** Explicitly refrain from offering estimates, development phases, or confirmations regarding whether the feature will be implemented. 
5. **Document the Interaction:** Tag the support ticket with the appropriate internal feature request label and include a link to the corresponding public roadmap item if applicable. Close or update the ticket in accordance with standard resolution workflows.

### 4. Typical Customer Situations and Edge Cases

Support agents frequently encounter variations in how customers present feature requests. Recognizing these scenarios ensures consistent policy execution:

* **The "Urgent Business Need" Edge Case:** A customer states that their enterprise contract or renewal depends entirely on Tasklane implementing a specific feature by a specific timeframe. 
  * *Resolution:* Agents must remain empathetic to the customer's business requirements but hold firm on the policy. The agent must explain that while the feedback will be highlighted for the product team via the public roadmap board, support cannot influence or predict development schedules. The agent should offer to connect the customer with their account manager to discuss broader account considerations, without making product guarantees.
* **The "Bug vs. Feature Request" Disambiguation:** A customer reports that an existing feature behaves in a way that limits their workflow, demanding a change that is actually a brand-new architectural capability.
  * *Resolution:* Agents must carefully diagnose whether the behavior is a functional defect (bug) or an enhancement request. If the software is functioning as designed and the customer desires new functionality, it must be treated as a feature request and routed to the public roadmap board.
* **The "Internal Roadmap Leak" Query:** A customer asks if an agent has "secret" or "internal-only" information about upcoming releases that are not yet listed on the public roadmap board.
  * *Resolution:* Agents must clarify that all publicly shareable development information is centralized exclusively on the public roadmap board, and that support staff do not possess access to unannounced release timelines.

### 5. Example Phrasing for Agents

To maintain a professional, helpful tone while strictly upholding policy boundaries, agents should utilize approved phrasing when responding to feature inquiries.

* **Acknowledging and directing to an existing request:**
  > "Thank you for reaching out with this suggestion! We completely understand how having this capability would streamline your team's daily workflows in Tasklane. This is actually a popular topic, and it is currently logged on our public roadmap board. You can view the item and add your vote to it here: [Insert Link]. While I cannot confirm whether or when this will be implemented, voting on the roadmap helps our product team gauge community demand."

* **Guiding a user to create a new request:**
  > "We appreciate you sharing your ideas for improving Tasklane. To ensure your feedback is reviewed directly by our product management team, please submit this suggestion on our public roadmap board at [Insert Link]. Other users can then view and vote on your submission. Please note that our support team does not participate in scheduling or confirming future releases, but the roadmap is the best place to make your voice heard."

* **Responding to demands for timelines:**
  > "I understand that having this feature is a critical priority for your upcoming projects. However, I am unable to promise whether or when this capability will be built, as our product roadmap is continuously evaluated and updated by our development leadership. I strongly encourage you to log your request and cast your vote on our public roadmap board so our product managers can review your specific use case during their planning cycles."


## 10.2 Bug reports and known issues

### Policy Overview
The integrity and reliability of Tasklane depend on rigorous triage and transparent communication regarding software defects. When customers encounter unexpected behavior, system errors, or discrepancies in application performance, Support Agents must handle these reports with technical precision, empathy, and adherence to established escalation workflows. 

This policy defines the mandatory procedures agents must follow when processing incoming bug reports, managing interactions regarding known issues, and coordinating with the Engineering team. The primary objective is to ensure that every reported bug is accurately documented, qualified through systematic troubleshooting, and tracked systematically without setting unrealistic expectations for resolution timelines.

### Underlying Reasoning
A structured approach to bug reporting serves multiple critical functions within Tasklane. First, thorough upfront investigation by Support Agents prevents unnecessary noise in the Engineering queue by filtering out user error, misconfiguration, or environment-specific anomalies. Second, providing customers with transparent tracking identifiers and documented workarounds maintains trust and operational continuity while engineering resources are deployed. Finally, explicitly prohibiting fixed-date promises protects the company from contractual and operational liabilities, as software development cycles are inherently variable and subject to shifting dependencies.

### Step-by-Step Agent Procedure
When a customer contacts Tasklane Support regarding a suspected software defect, agents must execute the following sequential workflow:

1. **Acknowledge and Validate:** Review the incoming communication and express appreciation for the customer's diligence in reporting the behavior. Validate the initial parameters of the user's workspace to understand the context.
2. **Reproduce and Collect Information:** Agents reproduce the bug or collect steps to reproduce, browser and app version before escalating. This includes gathering precise clickpaths, error console logs, screenshots, and exact timestamps where applicable.
3. **Check Knowledge Base for Known Issues:** Search internal documentation and active status records to determine if the reported behavior corresponds to an existing, documented bug.
4. **Deploy Workarounds:** If a verified workaround exists for the identified behavior, agents share documented workarounds when they exist. 
5. **Escalate to Engineering:** If the bug is novel, reproducible, and unmitigated by an existing workaround, confirmed bugs are escalated to Engineering with a ticket reference shared with the customer.
6. **Set Expectations:** Inform the customer that the ticket has been forwarded to the product development team for review, ensuring that no commitments are made regarding when a patch or fix will be deployed.

### Typical Customer Situations and Edge Cases

#### Situation A: The "Cannot Reproduce" Scenario
A customer reports a critical failure in task assignment views, but the agent is unable to replicate the behavior across multiple testing environments using the provided browser and application versions.
* **Resolution:** The agent must not dismiss the report. Instead, the agent should request a screen recording or a HAR (HTTP Archive) file from the customer to capture the specific network requests and client-side states unique to the user's session or organizational permissions.

#### Situation B: Existing Known Issue with No Workaround
A customer reports a synchronization delay that matches an active, unresolved incident currently tracked by the Engineering team, but no workaround has been discovered yet.
* **Resolution:** The agent must reference the existing internal tracking ticket, inform the customer that Engineering is actively investigating the matter, provide the internal ticket reference, and reassure them that their specific report has been appended to the master record to emphasize impact.

#### Situation C: Customer Demanding an Exact Fix Date
A frustrated user encounters a UI rendering bug and explicitly demands to know the exact date and time the hotfix will be released to production.
* **Resolution:** The agent must politely decline to provide a timeline, reiterate the complexity of software deployment schedules, and pivot the conversation back to productivity alternatives or existing workarounds.

### Example Phrasing for Support Agents

#### Requesting Reproduction Details
> "Thank you for bringing this to our attention. To help our technical team investigate this behavior as quickly as possible, could you please share the exact steps you take leading up to the error, along with your current browser type and app version?"

#### Sharing a Workaround
> "We have identified the root cause of this display issue, and our Engineering team is currently working on a permanent resolution. In the meantime, many users have successfully bypassed this behavior by using the keyboard shortcut instead of the mouse menu. You can implement this by..."

#### Escalating and Providing a Ticket Reference
> "I have successfully verified this behavior and confirmed it as a software defect. I have escalated this directly to our Engineering team under ticket reference [Ticket Number]. I have shared your specific environment details with them, and I will update you as soon as we have more information from the product team."

#### Refusing to Promise a Fix Date
> "While I understand how important it is to have this resolved for your daily workflow, I am unable to promise a specific fix date for this issue. Our engineers prioritize updates based on system stability and impact, but please rest assured that your ticket is actively linked to our tracking system."


## 10.3 Mobile and desktop apps

### 1. Policy Rule
Tasklane provides native applications for mobile and desktop environments to ensure users can manage workflows across devices. Support coverage, system requirements, and functional capabilities vary by platform according to strict engineering standards. 

The scope of technical support for operating systems and hardware configurations is defined as follows:
* **Mobile Operating Systems:** Mobile apps are supported on the 2 latest major versions of iOS and Android.
* **Desktop Operating Systems:** The desktop app supports Windows 10 and later and macOS 13 and later.
* **Offline Functionality:** Offline mode is available only in the desktop app.

### 2. Reasoning
Limiting official application support to specific operating system versions allows Tasklane to allocate engineering resources efficiently while maintaining optimal performance, security, and stability. Newer operating system versions provide modern security patches, advanced API frameworks, and bug fixes that Tasklane relies on for complex background sync processes. 

Similarly, restricting offline mode exclusively to the desktop app is a deliberate architectural decision. Desktop environments generally offer more stable local storage capabilities, predictable file system access, and persistent power management, which are required to safely cache and reconcile complex local database states without risking data loss during synchronization conflicts.

### 3. Step-by-Step Procedure for Support Agents
When a customer contacts support regarding an issue with the Tasklane mobile or desktop applications, agents must follow this structured troubleshooting workflow:

1. **Verify the Operating System Version:** 
   * Ask the user to provide the exact version number of their operating system (iOS, Android, Windows, or macOS).
   * Compare the user's version against the officially supported parameters.
2. **Evaluate Support Eligibility:**
   * For mobile inquiries, confirm whether the device is running one of the 2 latest major versions of iOS or Android.
   * For desktop inquiries, confirm whether the device is running Windows 10 or later, or macOS 13 or later.
   * If the user is on an unsupported, older operating system version, inform them politely that the issue stems from OS incompatibility and advise them to update their system.
3. **Diagnose Feature-Specific Inquiries:**
   * If a user requests or reports issues with offline functionality on a mobile device, identify that this feature is unavailable on mobile.
   * If the issue pertains to the desktop app's offline mode, verify local storage permissions and check for pending sync conflicts.
4. **Execute Standard Troubleshooting:**
   * Ensure the Tasklane application is updated to the latest available release.
   * Perform a clean cache clear or reinstall the application if local corruption is suspected.
5. **Escalate Unresolved Bugs:**
   * If the user is on a fully supported operating system and experiencing a reproducible software defect, gather system logs, screenshots, and device identifiers, then escalate the ticket to Tier 2 Engineering.

### 4. Typical Customer Situations and Edge Cases

#### Scenario A: Outdated Mobile OS
A customer using an older iPhone running an operating system version older than the 2 latest major versions of iOS reports that the Tasklane mobile app crashes upon launch. 
* *Agent Action:* Acknowledge the user's frustration, explain that Tasklane mobile apps are officially supported on the 2 latest major versions of iOS and Android, and recommend updating the device's operating system to regain full compatibility.

#### Scenario B: Mobile Offline Mode Request
A user traveling frequently on airplanes asks how to enable offline mode on their Android tablet so they can update their Tasklane boards without an internet connection.
* *Agent Action:* Clarify that offline mode is available only in the desktop app. Explain that mobile devices require an active connection to sync and function, and suggest utilizing the desktop application prior to travel if offline capabilities are required.

#### Scenario C: Legacy Desktop Operating System
A customer running Windows 7 reports installation errors when trying to set up the Tasklane desktop client.
* *Agent Action:* Inform the user that the desktop app supports Windows 10 and later and macOS 13 and later. Advise them that Windows 7 is unsupported, and recommend accessing Tasklane via a supported browser or upgrading their operating system.

#### Scenario D: Edge Case – OS Version Borderline
A user is running the exact boundary version of a supported operating system (e.g., the oldest of the 2 supported major versions of Android) and experiences intermittent sync errors.
* *Agent Action:* Because the OS version falls within the supported range, treat this as a valid support request. Proceed with standard troubleshooting steps, such as reinstalling the app and checking network stability, without citing OS incompatibility.

### 5. Example Phrasing for Agents

#### Addressing an unsupported mobile OS:
> "Thank you for reaching out to Tasklane support. I see you are currently using an older operating system version on your mobile device. Please note that our mobile apps are supported on the 2 latest major versions of iOS and Android. To ensure full compatibility, stability, and security, we recommend updating your device's operating system to a supported version."

#### Explaining offline mode limitations:
> "I understand you would like to work without an internet connection while away from your desk. Please be aware that offline mode is available only in the desktop app. If you download and use the Tasklane desktop client on your laptop running Windows 10 or later (or macOS 13 and later), you will be able to utilize offline capabilities seamlessly."

#### Declining support for legacy desktop environments:
> "Thanks for getting in touch. Our records and system requirements indicate that the Tasklane desktop app supports Windows 10 and later and macOS 13 and later. Because your current machine is running an older operating system version, the desktop application cannot be officially installed or supported. We recommend accessing Tasklane through a supported web browser on your current setup or utilizing the desktop app on a supported operating system."

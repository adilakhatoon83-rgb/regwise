from datetime import datetime

SAMPLE_REGULATIONS = [
    {
        "title": "RBI Circular on Cybersecurity Framework for Banks",
        "source": "RBI",
        "circular_number": "RBI/2024-25/86 DIT.SEC.OC.No.S33/31.01.015/2024-25",
        "date_issued": datetime(2024, 11, 15),
        "status": "pending",
        "content": """
Reserve Bank of India
Circular on Cybersecurity Framework

To: All Scheduled Commercial Banks (Excluding RRBs), Small Finance Banks, Payments Banks

In recent times, banks have been experiencing significant increase in cyber-attacks and related frauds.
It has been observed that many banks lack adequate cybersecurity controls, which may pose systemic risks.

Accordingly, banks are required to implement the following:

1. INFORMATION SECURITY GOVERNANCE: Banks shall constitute an Information Security Committee (ISC) at the Board level.
The Chief Information Security Officer (CISO) must report directly to the Board. A comprehensive Information Security Policy
must be reviewed and approved annually by the Board.

2. CYBER RESILIENCE: Banks shall put in place a Cyber Crisis Management Plan (CCMP). This shall include procedures for
cyber-attack response, containment, recovery, and communication. The CCMP shall be tested at least annually through tabletop
exercises and/or simulation exercises.

3. NETWORK SECURITY AND MONITORING: Banks shall establish a Security Operations Centre (SOC) for 24x7 monitoring of
all critical IT infrastructure. Intrusion Detection Systems (IDS) and Intrusion Prevention Systems (IPS) must be deployed
across all critical network segments. All network devices must be updated with the latest security patches within 30 days of
release.

4. APPLICATION SECURITY: All internet-facing applications must undergo mandatory Vulnerability Assessment and Penetration
Testing (VAPT) by CERT-In empanelled agencies at least once in six months. Critical vulnerabilities identified must be
remediated within 30 days.

5. DATA PROTECTION: Banks shall identify and classify all customer data. End-to-end encryption must be implemented for
all customer data in transit and at rest. Data Loss Prevention (DLP) tools must be deployed.

6. THIRD-PARTY RISK: Banks shall conduct due diligence on all third-party technology service providers. Critical
third-party vendors must undergo annual security audits.

7. REGULATORY REPORTING: Banks shall report all cyber security incidents to RBI within 6 hours of detection.
A quarterly cybersecurity report must be submitted to RBI by the 15th of the month following each quarter.

Compliance to be achieved within 90 days from the date of this circular.
        """,
    },
    {
        "title": "RBI Master Direction on KYC - Amendment to CKYC Registry Integration",
        "source": "RBI",
        "circular_number": "RBI/2024-25/102 DBR.AML.BC.No.47/14.01.001/2024-25",
        "date_issued": datetime(2024, 12, 1),
        "status": "pending",
        "content": """
Reserve Bank of India
Master Direction - Know Your Customer (KYC) - Amendment

To: All Commercial Banks, Co-operative Banks, Payment System Providers

In exercise of the powers conferred by the Prevention of Money-Laundering Act, 2002, the Reserve Bank of India
directs all Regulated Entities (REs) to implement the following amendments to the KYC framework:

1. CENTRAL KYC REGISTRY (CKYC) MANDATORY INTEGRATION: All REs shall mandatorily upload customer KYC data to
the Central KYC Registry (CKYC) within 3 working days of account opening. Existing accounts with valid KYC must
be migrated to CKYC within 6 months. APIs for real-time CKYC verification must be integrated into account opening
workflows.

2. VIDEO-BASED CUSTOMER IDENTIFICATION PROCESS (V-CIP): Banks may undertake V-CIP for customer onboarding.
Banks implementing V-CIP must ensure face-matching with Aadhaar/PAN data, geo-tagging of the V-CIP session,
and maintenance of video recordings for 2 years.

3. RISK-BASED KYC: Banks shall implement a risk-based approach to KYC. High-risk customers (PEPs, foreign
nationals, large cash transaction customers) require enhanced due diligence every 2 years. Low-risk customers
require periodic KYC update every 10 years.

4. AML TRANSACTION MONITORING: Banks shall implement robust transaction monitoring systems capable of detecting
suspicious transactions in real-time. Suspicious Transaction Reports (STRs) must be filed with FIU-IND within
7 working days of suspicion arising.

5. BENEFICIAL OWNERSHIP: For legal entity customers, banks must identify and verify all beneficial owners
with 25% or more ownership stake. Ultimate Beneficial Owner (UBO) information must be captured and updated annually.

6. CUSTOMER DUE DILIGENCE FOR DIGITAL CHANNELS: Banks offering digital/mobile banking must implement strong
two-factor authentication. Biometric authentication must be enabled for transactions above Rs. 50,000.

Compliance deadline: 60 days from issuance.
        """,
    },
    {
        "title": "RBI Circular on Climate Risk and Sustainable Finance Framework",
        "source": "RBI",
        "circular_number": "RBI/2024-25/115 DOR.STR.REC.No.61/21.04.177/2024-25",
        "date_issued": datetime(2024, 12, 10),
        "status": "pending",
        "content": """
Reserve Bank of India
Circular on Climate Risk and Sustainable Finance

To: All Scheduled Commercial Banks (excluding RRBs)

The Reserve Bank of India has been working on embedding climate risk into the regulatory and supervisory framework
for the banking sector. In line with international best practices and India's commitments under the Paris Agreement,
the following guidelines are issued:

1. CLIMATE RISK GOVERNANCE: Banks shall integrate climate risk into their overall risk management framework.
A Board-level policy on Climate Risk Management shall be formulated within 3 months. Banks shall designate a
senior executive as Chief Sustainability Officer (CSO).

2. CLIMATE RISK ASSESSMENT: Banks shall conduct a comprehensive assessment of their exposure to climate-related
physical risks (floods, droughts, extreme weather) and transition risks (policy changes, technology shifts).
A Climate Risk Assessment Report must be submitted to RBI within 6 months.

3. CLIMATE STRESS TESTING: Banks shall incorporate climate risk scenarios into their stress testing framework.
At least two climate scenarios (one orderly transition, one disorderly transition) must be tested annually.

4. GREEN FINANCE DISCLOSURE: Banks shall disclose their green finance portfolio (loans for renewable energy,
green infrastructure, EV financing, sustainable agriculture) in their annual reports. A target of 10% of total
advances towards green finance must be achieved by 2027.

5. CARBON FOOTPRINT MEASUREMENT: Banks shall measure and disclose their direct operational carbon footprint
(Scope 1 and Scope 2 emissions) and their financed emissions (Scope 3). A roadmap to Net Zero must be developed.

6. EMPLOYEE TRAINING: All credit officers and risk managers must undergo mandatory climate risk training
within 6 months of this circular.

7. REGULATORY REPORTING: Banks shall submit quarterly reports on climate-related financial risks to RBI
from Q1 FY2025-26 onwards.

Compliance deadline: As specified for each requirement above.
        """,
    },
    {
        "title": "SEBI Circular on Enhanced Insider Trading Compliance for Banking Stocks",
        "source": "SEBI",
        "circular_number": "SEBI/HO/LEG/LECS/P/CIR/2024/201",
        "date_issued": datetime(2024, 12, 5),
        "status": "pending",
        "content": """
Securities and Exchange Board of India
Circular on Prohibition of Insider Trading (Amendment)

To: All Listed Companies, Stock Exchanges, Depositories

In order to strengthen the regulatory framework for prevention of insider trading and to align with global
best practices, SEBI hereby issues the following guidelines for banks and financial institutions:

1. STRUCTURED DIGITAL DATABASE (SDD): All listed entities must maintain a Structured Digital Database (SDD)
of persons who have access to Unpublished Price Sensitive Information (UPSI). The SDD must be maintained on
an internal secure server. The database must be updated within 2 hours of any change.

2. TRADING WINDOW POLICY: Banks must implement an automated trading window management system. Trading window
must close 48 hours before declaration of financial results. The system must automatically notify all designated
persons about window open/close via email and SMS.

3. PRE-CLEARANCE SYSTEM: An automated pre-clearance system for trades by designated persons must be implemented.
The system must check for open trading window, absence of UPSI, and generate compliance certificates.
All pre-clearance requests must be responded to within 2 working hours.

4. COMPLIANCE OFFICER ROLE: The Compliance Officer must be a senior executive (minimum VP level) with
direct reporting to the Board. The Compliance Officer must conduct quarterly training sessions on insider
trading regulations.

5. WHISTLE-BLOWER MECHANISM: An anonymous digital whistle-blower platform must be implemented for reporting
suspected insider trading. Reports must be investigated within 30 days and reported to SEBI if substantiated.

6. ARTIFICIAL INTELLIGENCE MONITORING: Banks shall implement AI-based surveillance systems to monitor
trading patterns of designated persons and their relatives. The system shall flag suspicious patterns for
review by the Compliance Officer.

Compliance deadline: 45 days from issuance.
        """,
    },
    {
        "title": "RBI Notification on MSME Lending and Priority Sector Revised Guidelines",
        "source": "RBI",
        "circular_number": "RBI/2024-25/098 FIDD.CO.Plan.BC.No.6/04.09.01/2024-25",
        "date_issued": datetime(2024, 11, 28),
        "status": "pending",
        "content": """
Reserve Bank of India
Revised Guidelines on Priority Sector Lending - MSME

To: All Scheduled Commercial Banks

In order to further facilitate credit flow to Micro, Small and Medium Enterprises (MSMEs) and align with
the Government's vision of Aatmanirbhar Bharat, RBI issues the following revised guidelines:

1. ENHANCED MSME CREDIT TARGETS: Banks shall achieve MSME lending targets as follows:
   - Micro enterprises: Minimum 7.5% of Adjusted Net Bank Credit (ANBC)
   - Small enterprises: Minimum 5% of ANBC
   - Medium enterprises: Minimum 2.5% of ANBC
   Banks must submit monthly reports on MSME credit deployment by the 7th of each month.

2. DIGITAL MSME LENDING PLATFORM: Banks shall develop or integrate with a digital platform for MSME loan
processing. Loan decisions for amounts up to Rs. 25 lakh must be automated using AI/ML models with
a turnaround time of 24 hours. The platform must integrate with GST Network, Account Aggregator Framework,
and TReDS for automated financial data fetching.

3. MSME CREDIT GUARANTEE SCHEME: Banks shall mandatorily participate in CGTMSE (Credit Guarantee Fund
Trust for Micro and Small Enterprises) for all eligible MSME loans. Maximum eligible limit increased to
Rs. 5 crore per borrower.

4. RESTRUCTURING FRAMEWORK: Banks shall have a dedicated MSME restructuring framework. Stressed MSME
accounts must be identified within 30 days of early warning signals. A One-Time Settlement (OTS) scheme
must be available for MSMEs with dues up to Rs. 25 lakh.

5. FINANCIAL LITERACY: Banks shall conduct quarterly financial literacy camps for MSMEs in their service
areas. At least 2 camps per district per quarter covering GST compliance, digital payments, and credit
management must be organized.

6. GRIEVANCE REDRESSAL: A dedicated MSME grievance cell must be established at each Regional Office.
All MSME complaints must be resolved within 15 days. Quarterly reports on MSME grievances must be
submitted to RBI.

Compliance deadline: 90 days from issuance.
        """,
    },
]

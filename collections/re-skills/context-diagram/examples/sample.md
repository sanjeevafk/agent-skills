# Context Diagram Example

## Example: ChemTrack Context Diagram

```markdown
# Context Diagram: ChemTrack

**Date:** 2025-03-20
**Author:** Sarah Chen

---

## System
ChemTrack -- Chemical inventory management system for university laboratories

## External Entities

| Entity | Type | Description |
|--------|------|-------------|
| Lab Technician | User | Primary user; manages daily chemical inventory |
| Lab Director | User | Reviews reports and approves purchases |
| EHS Officer | User | Generates regulatory compliance reports |
| PubChem API | External System | Chemical database for CAS number validation |
| University SSO | External System | Active Directory authentication service |
| Label Printer | Device | Prints barcode labels for chemical containers |
| Email Server | External System | University SMTP server for alert delivery |
| EPA Reporting Portal | External System | Receives quarterly compliance submissions |

## Data Flows

| From | To | Data Flow Name | Description |
|------|-----|---------------|-------------|
| Lab Technician | ChemTrack | chemical_entry | New or updated chemical record data |
| Lab Technician | ChemTrack | search_query | Search criteria for chemical lookup |
| ChemTrack | Lab Technician | search_results | Matching chemical records |
| ChemTrack | Lab Technician | expiration_alert | Email notification of expiring chemicals |
| EHS Officer | ChemTrack | report_request | Parameters for report generation |
| ChemTrack | EHS Officer | compliance_report | Formatted regulatory report |
| Lab Director | ChemTrack | approval_decision | Approve or reject purchase requests |
| ChemTrack | Lab Director | approval_request | Chemical purchase requiring authorization |
| ChemTrack | PubChem API | CAS_lookup_request | CAS number to validate |
| PubChem API | ChemTrack | CAS_validation_result | Validation status and chemical data |
| ChemTrack | University SSO | auth_request | User credentials for authentication |
| University SSO | ChemTrack | auth_token | Authentication result and user profile |
| ChemTrack | Label Printer | label_data | Barcode and text for container labels |
| ChemTrack | Email Server | alert_email | Formatted expiration alert messages |
| ChemTrack | EPA Reporting Portal | EPA_submission | Quarterly regulatory data in EPA format |

## Diagram (Text Representation)

```
                    [University SSO]
                     ^           |
                auth_request  auth_token
                     |           v
[Lab Technician] <--search_results-- (ChemTrack) --compliance_report--> [EHS Officer]
       |                                  ^  |
  chemical_entry                          |  +--label_data--> [Label Printer]
  search_query                            |  |
  expiration_alert(out)                   |  +--alert_email--> [Email Server]
                                          |  |
                [PubChem API] <--CAS_lookup_request--+
                     |                       |
              CAS_validation_result          +--EPA_submission--> [EPA Portal]
                     |                       |
                     +-->                    |
                            [Lab Director] --approval_decision-->
                                   <--approval_request--
```

## Derived Requirements

| Data Flow | Direction | Requirements to Define |
|-----------|----------|----------------------|
| chemical_entry | Incoming | Required fields, CAS format validation, duplicate detection |
| search_query | Incoming | Supported search criteria, partial match behavior |
| search_results | Outgoing | Fields displayed, sort order, max results, response time |
| expiration_alert | Outgoing | Trigger timing (30/7/1 days), content, recipient rules |
| compliance_report | Outgoing | Report format, content, regulatory standards |
| CAS_lookup_request | Outgoing | API protocol, timeout handling, fallback if unavailable |
| auth_request | Outgoing | SSO protocol (SAML/OAuth), role mapping |
| label_data | Outgoing | Label format, barcode standard, printer protocol |
| EPA_submission | Outgoing | EPA data format, submission schedule, confirmation handling |
```

**Why this works:**
- Single system bubble (ChemTrack)
- All user classes from stakeholder analysis are represented
- All external system integrations are identified
- Every data flow has a descriptive name
- Derived requirements table turns the diagram into actionable work
- No flows between external entities

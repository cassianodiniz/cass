# Graph Report - ASVS  (2026-12-08)

## Corpus Check
- Corpus is ~30,181 words - fits in a single context window. You may not need a graph.

## Summary
- 676 nodes · 852 edges · 47 communities (34 shown, 13 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 86 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- V10 OAuth and OIDC
- V7 Session Management
- V13 Configuration
- V17 WebRTC
- V5 File Handling
- V10 OAuth and OIDC (2)
- V12 Secure Communication
- V13 Configuration (2)
- V15 Secure Coding and Architecture
- V8 Authorization
- V6 Authentication
- V6 Authentication (2)
- V1 Encoding and Sanitization
- V14 Data Protection
- V1 Encoding and Sanitization (2)
- V16 Security Logging and Error Handling
- V16 Security Logging and Error Handling (2)
- V6 Authentication (3)
- V6 Authentication (4)
- V11 Cryptography
- V16 Security Logging and Error Handling (3)
- V1 Encoding and Sanitization (3)
- V2 Validation and Business Logic
- V3 Web Frontend Security
- V3 Web Frontend Security (2)
- V6 Authentication (5)
- V9 Self-contained Tokens
- V11 Cryptography (2)
- V11 Cryptography (3)
- V14 Data Protection (2)
- V4 API and Web Service
- V6 Authentication (6)
- V11 Cryptography (4)
- V11 Cryptography (6)
- V14 Data Protection (3)
- V3 Web Frontend Security (3)
- V4 API and Web Service (2)
- V3 Web Frontend Security (4)
- V6 Authentication (7)
- V6 Authentication (8)
- V3 Web Frontend Security (5)
- V4 API and Web Service (3)
- V11 Cryptography (7)

## God Nodes (most connected - your core abstractions)
1. `V6.2 Password Security` - 18 edges
2. `V10.4 OAuth Authorization Server` - 17 edges
3. `V1.2 Injection Prevention` - 14 edges
4. `V1.3 Sanitization` - 14 edges
5. `V6.3 General Authentication Security` - 14 edges
6. `V6.5 General Multi-factor authentication requirements` - 14 edges
7. `V14.2 General Data Protection` - 13 edges
8. `V17.2 Media` - 13 edges
9. `V5.2 File Upload and Content` - 12 edges
10. `V15.3 Defensive Coding` - 12 edges

## Surprising Connections (you probably didn't know these)
- `3.2.2 Safe Text Rendering` --semantically_similar_to--> `Context-Specific Output Encoding`  [INFERRED] [semantically similar]
  V3.2.md → V1.2.md
- `Lookup Secrets` --semantically_similar_to--> `SAML Assertion Replay Protection`  [INFERRED] [semantically similar]
  V6.5.md → V6.8.md
- `4.2.1 Consistent Incoming HTTP Framing` --semantically_similar_to--> `1.5.3 Consistent Parsing and Character Encoding`  [INFERRED] [semantically similar]
  V4.2.md → V1.5.md
- `1.1.1 Canonical Decoding` --conceptually_related_to--> `2.2.1 Positive Input Validation`  [INFERRED]
  V1.1.md → V2.2.md
- `1.1.2 Final-Step Output Encoding` --conceptually_related_to--> `Context-Specific Output Encoding`  [INFERRED]
  V1.1.md → V1.2.md

## Hyperedges (group relationships)
- **Cryptographic inventory and migration readiness** — v11_1_cryptographic_inventory, v11_1_cryptographic_discovery, v11_1_cryptographic_key_lifecycle_policy, v11_1_post_quantum_cryptography_migration [EXTRACTED 1.00]
- **OAuth and OIDC token consumption boundaries** — v10_1_token_exposure_minimization, v10_3_oauth_resource_server, v10_4_oauth_authorization_server, v10_5_oidc_client [EXTRACTED 1.00]
- **Backend secret lifecycle controls** — v13_3_secrets_management_solution, v13_3_least_privilege_for_secrets, v13_3_isolated_cryptographic_operations, v13_3_secret_expiration_and_rotation [EXTRACTED 1.00]
- **Shared-resource concurrency safeguards** — v15_4_thread_safe_shared_objects, v15_4_atomic_check_and_use, v15_4_consistent_resource_owned_locking, v15_4_fair_resource_allocation [EXTRACTED 1.00]
- **Protected log pipeline** — v16_4_log_data_encoding, v16_4_log_integrity_and_access_control, v16_4_isolated_log_transport_and_analysis [EXTRACTED 1.00]
- **Untrusted upload acceptance controls** — v5_2_file_type_validation, v5_2_upload_size_limits, v5_2_archive_decompression_limits, v5_2_per_user_file_quotas, v5_2_symlink_and_image_size_controls [EXTRACTED 1.00]
- **Secure session token lifecycle** — v7_2_trusted_backend_session_verification, v7_2_dynamically_generated_session_tokens, v7_2_reference_session_tokens, v7_2_session_token_rotation_on_authentication [EXTRACTED 1.00]
- **Granular authorization checks** — v8_2_function_level_authorization, v8_2_data_specific_authorization, v8_2_field_level_authorization [EXTRACTED 1.00]

## Communities (47 total, 13 thin omitted)

### Community 0 - "V10 OAuth and OIDC"
Cohesion: 0.05
Nodes (7): V10.2 OAuth Client, ASVS 10.2.1, ASVS 10.2.2, ASVS 10.2.3, V10.6 OpenID Provider, ASVS 10.6.1, ASVS 10.6.2

### Community 1 - "V7 Session Management"
Cohesion: 0.06
Nodes (44): Federated Authentication Assurance, V7 Session Management, Concurrent Session Limit, ASVS 7.1.1, ASVS 7.1.2, ASVS 7.1.3, Federated Session Lifecycle Documentation, Session Lifetime Policy (+36 more)

### Community 2 - "V13 Configuration"
Cohesion: 0.07
Nodes (36): ASVS 12.3.1, ASVS 12.3.2, ASVS 12.3.3, ASVS 12.3.4, ASVS 12.3.5, Service-to-Service Transport Encryption, Strong Internal Service Authentication, TLS Certificate Trust (+28 more)

### Community 3 - "V17 WebRTC"
Cohesion: 0.07
Nodes (36): Connection Limits and Resource Management Policy, Backend Connection Limit Enforcement, Resource-demanding Functionality Policy, Resource-demanding Functionality Safeguards, Fair Resource Allocation, ASVS 16.5.1, ASVS 16.5.2, ASVS 16.5.3 (+28 more)

### Community 4 - "V5 File Handling"
Cohesion: 0.08
Nodes (32): V5 File Handling, ASVS 5.1.1, Download Safety Documentation, File Handling, Upload Policy Documentation, V5.1 File Handling Documentation, Archive Decompression Limits, ASVS 5.2.1 (+24 more)

### Community 5 - "V10 OAuth and OIDC (2)"
Cohesion: 0.06
Nodes (31): V10 OAuth and OIDC, V10.1 Generic OAuth and OIDC Security, ASVS 10.1.1, ASVS 10.1.2, V10.4 OAuth Authorization Server, ASVS 10.4.1, ASVS 10.4.10, ASVS 10.4.11 (+23 more)

### Community 6 - "V12 Secure Communication"
Cohesion: 0.08
Nodes (16): V10.3 OAuth Resource Server, ASVS 10.3.1, ASVS 10.3.2, ASVS 10.3.3, ASVS 10.3.4, ASVS 10.3.5, V12 Secure Communication, V12.1 General TLS Security Guidance (+8 more)

### Community 7 - "V13 Configuration (2)"
Cohesion: 0.08
Nodes (26): Service Communication Inventory, Outbound Resource Allowlisting, ASVS 13.4.1, ASVS 13.4.2, ASVS 13.4.3, ASVS 13.4.4, ASVS 13.4.5, ASVS 13.4.6 (+18 more)

### Community 8 - "V15 Secure Coding and Architecture"
Cohesion: 0.09
Nodes (26): V15 Secure Coding and Architecture, ASVS 15.1.1, ASVS 15.1.2, ASVS 15.1.3, ASVS 15.1.4, ASVS 15.1.5, Dependency Inventory and Remediation Policy, Risky Components and Dangerous Functionality (+18 more)

### Community 9 - "V8 Authorization"
Cohesion: 0.12
Nodes (26): Adaptive Authorization Policy, V8 Authorization, Authorization, ASVS 8.1.1, ASVS 8.1.2, ASVS 8.1.3, ASVS 8.1.4, Documented Function, Data and Field Permissions (+18 more)

### Community 10 - "V6 Authentication"
Cohesion: 0.14
Nodes (16): Compromise-driven Password Rotation, ASVS 6.2.1, ASVS 6.2.10, ASVS 6.2.11, ASVS 6.2.12, ASVS 6.2.2, ASVS 6.2.3, ASVS 6.2.4 (+8 more)

### Community 11 - "V6 Authentication (2)"
Cohesion: 0.16
Nodes (16): Account Enumeration Resistance, Authentication Alerting, ASVS 6.3.1, ASVS 6.3.2, ASVS 6.3.3, ASVS 6.3.4, ASVS 6.3.5, ASVS 6.3.6 (+8 more)

### Community 12 - "V1 Encoding and Sanitization"
Cohesion: 0.19
Nodes (9): ASVS 1.2.1, ASVS 1.2.10, ASVS 1.2.2, ASVS 1.2.3, ASVS 1.2.5, ASVS 1.2.6, ASVS 1.2.7, ASVS 1.2.8 (+1 more)

### Community 13 - "V14 Data Protection"
Cohesion: 0.17
Nodes (12): ASVS 14.2.1, ASVS 14.2.2, ASVS 14.2.3, ASVS 14.2.4, ASVS 14.2.5, ASVS 14.2.6, ASVS 14.2.7, ASVS 14.2.8 (+4 more)

### Community 14 - "V1 Encoding and Sanitization (2)"
Cohesion: 0.17
Nodes (8): ASVS 1.3.10, ASVS 1.3.11, ASVS 1.3.3, ASVS 1.3.4, ASVS 1.3.5, ASVS 1.3.7, ASVS 1.3.8, ASVS 1.3.9

### Community 15 - "V16 Security Logging and Error Handling"
Cohesion: 0.20
Nodes (11): Application Log Inventory, Documented Log Destinations, Authorization Decision Logging, ASVS 16.3.1, ASVS 16.3.2, ASVS 16.3.3, ASVS 16.3.4, Security Control Event Logging (+3 more)

### Community 16 - "V16 Security Logging and Error Handling (2)"
Cohesion: 0.20
Nodes (11): V16 Security Logging and Error Handling, ASVS 16.1.1, Log Access and Retention Policy, Security Logging, V16.1 Security Logging Documentation, ASVS 16.4.1, ASVS 16.4.2, ASVS 16.4.3 (+3 more)

### Community 17 - "V6 Authentication (3)"
Cohesion: 0.18
Nodes (11): Authentication Abuse Defense Documentation, Authentication Abuse Prevention, Time-based One-time Passwords (TOTP), Authentication Request Binding, ASVS 6.6.1, ASVS 6.6.2, ASVS 6.6.3, ASVS 6.6.4 (+3 more)

### Community 18 - "V6 Authentication (4)"
Cohesion: 0.25
Nodes (11): Biometrics as a Secondary Factor, ASVS 6.5.1, ASVS 6.5.2, ASVS 6.5.3, ASVS 6.5.4, ASVS 6.5.5, ASVS 6.5.6, ASVS 6.5.7 (+3 more)

### Community 19 - "V11 Cryptography"
Cohesion: 0.24
Nodes (6): V11.3 Encryption Algorithms, ASVS 11.3.1, ASVS 11.3.2, ASVS 11.3.3, ASVS 11.3.4, ASVS 11.3.5

### Community 20 - "V16 Security Logging and Error Handling (3)"
Cohesion: 0.22
Nodes (10): Trusted Client IP Metadata, ASVS 16.2.1, ASVS 16.2.2, ASVS 16.2.3, ASVS 16.2.4, ASVS 16.2.5, Correlatable Log Format, Log Event Metadata and Clock Synchronization (+2 more)

### Community 25 - "V6 Authentication (5)"
Cohesion: 0.22
Nodes (10): V6 Authentication, Authentication, Authentication Pathway Documentation, Context-specific Password Blocklist Documentation, ASVS 6.1.1, ASVS 6.1.2, ASVS 6.1.3, V6.1 Authentication Documentation (+2 more)

### Community 26 - "V9 Self-contained Tokens"
Cohesion: 0.20
Nodes (10): V9 Self-contained Tokens, V9.1 Token source and integrity, ASVS 9.1.1, ASVS 9.1.2, ASVS 9.1.3, V9.2 Token content, ASVS 9.2.1, ASVS 9.2.2 (+2 more)

### Community 27 - "V11 Cryptography (2)"
Cohesion: 0.22
Nodes (9): V11 Cryptography, V11.5 Random Values, ASVS 11.5.1, ASVS 11.5.2, V11.6 Public Key Cryptography, ASVS 11.6.1, ASVS 11.6.2, V11.7 In-Use Data Cryptography (+1 more)

### Community 28 - "V11 Cryptography (3)"
Cohesion: 0.36
Nodes (5): V11.1 Cryptographic Inventory and Documentation, ASVS 11.1.1, ASVS 11.1.2, ASVS 11.1.3, ASVS 11.1.4

### Community 29 - "V14 Data Protection (2)"
Cohesion: 0.25
Nodes (9): V14 Data Protection, Sensitive Response Cache Policy, Browser Cache-Control: no-store, Browser Storage Data Restrictions, Client-side Session Cleanup, ASVS 14.3.1, ASVS 14.3.2, ASVS 14.3.3 (+1 more)

### Community 31 - "V6 Authentication (6)"
Cohesion: 0.22
Nodes (9): Administrator-initiated Password Reset, ASVS 6.4.1, ASVS 6.4.2, ASVS 6.4.3, ASVS 6.4.4, ASVS 6.4.5, ASVS 6.4.6, Temporary Activation Secrets (+1 more)

### Community 32 - "V11 Cryptography (4)"
Cohesion: 0.25
Nodes (6): V11.2 Secure Cryptography Implementation, ASVS 11.2.1, ASVS 11.2.2, ASVS 11.2.3, ASVS 11.2.4, ASVS 11.2.5

### Community 34 - "V11 Cryptography (6)"
Cohesion: 0.29
Nodes (5): V11.4 Hashing and Hash-based Functions, ASVS 11.4.1, ASVS 11.4.2, ASVS 11.4.3, ASVS 11.4.4

### Community 35 - "V14 Data Protection (3)"
Cohesion: 0.39
Nodes (8): ASVS 14.1.1, ASVS 14.1.2, Data Protection, Protection Level Requirements, Sensitive Data Classification, V14.1 Data Protection Documentation, Protection Level Enforcement, Sensitivity-aware Logging

### Community 37 - "V3 Web Frontend Security (3)"
Cohesion: 0.25
Nodes (4): ASVS 3.5.4, ASVS 3.5.5, ASVS 3.5.6, ASVS 3.5.7

### Community 40 - "V6 Authentication (7)"
Cohesion: 0.33
Nodes (7): Authentication Certificate Integrity, Challenge Nonce Uniqueness, ASVS 6.7.1, ASVS 6.7.2, Cryptographic Challenge–Response, V6.7 Cryptographic authentication mechanism, Authentication Assertion Signature Validation

### Community 41 - "V6 Authentication (8)"
Cohesion: 0.29
Nodes (7): ASVS 6.8.1, ASVS 6.8.2, ASVS 6.8.3, ASVS 6.8.4, Identity Provider Namespacing, SAML Assertion Replay Protection, V6.8 Authentication with an Identity Provider

### Community 43 - "V3 Web Frontend Security (5)"
Cohesion: 0.33
Nodes (5): ASVS 3.4.3, ASVS 3.4.5, ASVS 3.4.6, ASVS 3.4.7, ASVS 3.4.8

## Knowledge Gaps
- **277 isolated node(s):** `File Handling`, `Per-user File Quotas`, `Non-executable File Storage`, `Password Length and Handling`, `Compromise-driven Password Rotation` (+272 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 316 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **13 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `General TLS Security Guidance` connect `V12 Secure Communication` to `V11 Cryptography (5)`?**
  _High betweenness centrality (0.156) - this node is a cross-community bridge._
- **What connects `File Handling`, `Per-user File Quotas`, `Non-executable File Storage` to the rest of the system?**
  _277 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `V10 OAuth and OIDC` be split into smaller, more focused modules?**
  _Cohesion score 0.05079825834542816 - nodes in this community are weakly interconnected._
- **Why does `V12.3 General Service to Service Communication Security` connect `V13 Configuration` to `V12 Secure Communication`?**
  _High betweenness centrality (0.142) - this node is a cross-community bridge._
- **Should `V7 Session Management` be split into smaller, more focused modules?**
  _Cohesion score 0.056025369978858354 - nodes in this community are weakly interconnected._
- **Why does `V12 Secure Communication` connect `V12 Secure Communication` to `V13 Configuration`?**
  _High betweenness centrality (0.136) - this node is a cross-community bridge._
- **Should `V13 Configuration` be split into smaller, more focused modules?**
  _Cohesion score 0.06507936507936508 - nodes in this community are weakly interconnected._

## Original Markdown coverage

- V1.1.md · 33 lines reviewed.
- V1.2.md · 46 lines reviewed.
- V1.3.md · 36 lines reviewed.
- V1.4.md · 29 lines reviewed.
- V1.5.md · 46 lines reviewed.
- V2.1.md · 33 lines reviewed.
- V2.2.md · 37 lines reviewed.
- V2.3.md · 29 lines reviewed.
- V2.4.md · 35 lines reviewed.
- V3.1.md · 25 lines reviewed.
- V3.2.md · 25 lines reviewed.
- V3.3.md · 26 lines reviewed.
- V3.4.md · 30 lines reviewed.
- V3.5.md · 35 lines reviewed.
- V3.6.md · 21 lines reviewed.
- V3.7.md · 37 lines reviewed.
- V4.1.md · 34 lines reviewed.
- V4.2.md · 29 lines reviewed.
- V4.3.md · 25 lines reviewed.
- V4.4.md · 37 lines reviewed.
- V5.1.md · 25 lines reviewed.
- V5.2.md · 30 lines reviewed.
- V5.3.md · 27 lines reviewed.
- V5.4.md · 33 lines reviewed.
- V6.1.md · 35 lines reviewed.
- V6.2.md · 39 lines reviewed.
- V6.3.md · 36 lines reviewed.
- V6.4.md · 30 lines reviewed.
- V6.5.md · 44 lines reviewed.
- V6.6.md · 29 lines reviewed.
- V6.7.md · 28 lines reviewed.
- V6.8.md · 42 lines reviewed.
- V7.1.md · 39 lines reviewed.
- V7.2.md · 25 lines reviewed.
- V7.3.md · 22 lines reviewed.
- V7.4.md · 30 lines reviewed.
- V7.5.md · 27 lines reviewed.
- V7.6.md · 30 lines reviewed.
- V8.1.md · 31 lines reviewed.
- V8.2.md · 28 lines reviewed.
- V8.3.md · 24 lines reviewed.
- V8.4.md · 30 lines reviewed.
- V9.1.md · 32 lines reviewed.
- V9.2.md · 34 lines reviewed.
- V10.1.md · 64 lines reviewed.
- V10.2.md · 27 lines reviewed.
- V10.3.md · 32 lines reviewed.
- V10.4.md · 40 lines reviewed.
- V10.5.md · 29 lines reviewed.
- V10.6.md · 25 lines reviewed.
- V10.7.md · 54 lines reviewed.
- V11.1.md · 46 lines reviewed.
- V11.2.md · 27 lines reviewed.
- V11.3.md · 27 lines reviewed.
- V11.4.md · 27 lines reviewed.
- V11.5.md · 23 lines reviewed.
- V11.6.md · 27 lines reviewed.
- V11.7.md · 32 lines reviewed.
- V12.1.md · 43 lines reviewed.
- V12.2.md · 23 lines reviewed.
- V12.3.md · 37 lines reviewed.
- V13.1.md · 32 lines reviewed.
- V13.2.md · 28 lines reviewed.
- V13.3.md · 26 lines reviewed.
- V13.4.md · 37 lines reviewed.
- V14.1.md · 34 lines reviewed.
- V14.2.md · 31 lines reviewed.
- V14.3.md · 39 lines reviewed.
- V15.1.md · 41 lines reviewed.
- V15.2.md · 30 lines reviewed.
- V15.3.md · 32 lines reviewed.
- V15.4.md · 36 lines reviewed.
- V16.1.md · 29 lines reviewed.
- V16.2.md · 32 lines reviewed.
- V16.3.md · 30 lines reviewed.
- V16.4.md · 26 lines reviewed.
- V16.5.md · 36 lines reviewed.
- V17.1.md · 43 lines reviewed.
- V17.2.md · 36 lines reviewed.
- V17.3.md · 38 lines reviewed.

The subagent API did not provide semantic token usage. Zero counters indicate unavailable data.

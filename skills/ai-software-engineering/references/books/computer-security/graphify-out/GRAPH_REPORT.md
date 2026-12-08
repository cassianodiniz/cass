# Graph Report - chapters  (2026-12-08)

## Corpus Check
- 24 files · ~282,373 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1133 nodes · 1439 edges · 77 communities (49 shown, 28 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 21 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Symmetric Encryption and Message Confidentiality
- User Authentication
- Access Control
- Intrusion Detection
- IT Security Management and Risk
- Malicious Software
- Legal and Ethical Aspects
- Firewalls and Intrusion Prevention Systems
- Operating System Security
- Cloud and IoT Security
- Security Auditing
- Denial-of-Service Attacks
- Security Auditing 2
- Cloud and IoT Security 2
- Physical and Infrastructure Security
- Wireless Network Security
- Operating System Security 2
- Wireless Network Security 2
- Public-Key Cryptography and Message Authentication
- Overview
- Public-Key Cryptography and Message Authentication 2
- Access Control 2
- Cryptographic Tools
- Wireless Network Security 3
- Cryptographic Tools 2
- Wireless Network Security 4
- Cryptographic Tools 3
- Legal and Ethical Aspects 2
- Wireless Network Security 5
- IT Security Controls, Plans, and
- Human Resources Security 2
- Internet Authentication Applications 2
- Wireless Network Security 6
- Wireless Network Security 7
- Cryptographic Tools 4
- Database and Data Center Security
- Wireless Network Security 8
- Overview 4
- Cryptographic Tools 5
- Database and Data Center Security 2
- Operating System Security 3
- Internet Security Protocols and Standards 4
- Wireless Network Security 9
- Database and Data Center Security 3
- Database and Data Center Security 4
- Operating System Security 4
- Internet Authentication Applications 3
- Cryptographic Tools 6
- Database and Data Center Security 5
- Database and Data Center Security 6
- Database and Data Center Security 7
- Operating System Security 5
- Overview 7
- Database and Data Center Security 8
- Database and Data Center Security 9
- Operating System Security 6
- Legal and Ethical Aspects 3
- Wireless Network Security 10
- Cryptographic Tools 7
- Operating System Security 7
- Cryptographic Tools 8
- Denial-of-Service Attacks 2
- Security Auditing 3

## God Nodes (most connected - your core abstractions)
1. `Firewall` - 17 edges
2. `X.509 Certificate` - 15 edges
3. `Intrusion Detection System` - 14 edges
4. `User Authentication` - 12 edges
5. `Security audit trail` - 12 edges
6. `Fundamental Security Design Principles` - 11 edges
7. `Role-Based Access Control (RBAC)` - 11 edges
8. `Network-Based Intrusion Detection` - 11 edges
9. `Employment Practices and Policies` - 11 edges
10. `Cipher Block Modes of Operation` - 11 edges

## Surprising Connections (you probably didn't know these)
- `Context and System Characterization` --semantically_similar_to--> `Cloud Shared Responsibility`  [INFERRED] [semantically similar]
  ch14-source.md → ch13-source.md
- `Offset Codebook Mode` --semantically_similar_to--> `Nonce Uniqueness`  [INFERRED] [semantically similar]
  ch21-source.md → ch20-source.md
- `Least Privilege` --conceptually_related_to--> `Attribute-Based Access Control (ABAC)`  [INFERRED]
  ch01-source.md → ch04-source.md
- `Least Privilege` --conceptually_related_to--> `Role-Based Access Control (RBAC)`  [INFERRED]
  ch01-source.md → ch04-source.md
- `Defense in Depth` --conceptually_related_to--> `Stateful Inspection Firewall`  [INFERRED]
  ch01-source.md → ch09-source.md

## Hyperedges (group relationships)
- **Three core objectives of computer security** — references_chapters_ch01_source_confidentiality, references_chapters_ch01_source_integrity, references_chapters_ch01_source_availability [EXTRACTED 1.00]
- **Specification, implementation, and assurance** — references_chapters_ch01_source_security_policy, references_chapters_ch01_source_security_implementation, references_chapters_ch01_source_assurance [EXTRACTED 1.00]
- **Registration and Authentication Trust Roles** — references_chapters_ch03_source_registration_authority_ra, references_chapters_ch03_source_credential_service_provider_csp, references_chapters_ch03_source_claimant, references_chapters_ch03_source_verifier, references_chapters_ch03_source_relying_party_rp, references_chapters_ch03_source_authenticated_assertion [EXTRACTED 1.00]
- **Salted Password Storage and Verification** — references_chapters_ch03_source_password_based_authentication, references_chapters_ch03_source_password_hashing, references_chapters_ch03_source_password_salt, references_chapters_ch03_source_figure_3_3_unix_password_scheme [EXTRACTED 1.00]
- **Attributes and policy combined for ABAC decisions** — references_chapters_ch04_source_subject_attributes, references_chapters_ch04_source_object_attributes, references_chapters_ch04_source_environment_attributes, references_chapters_ch04_source_abac_policies [EXTRACTED 1.00]
- **Independent administration functions in the bank case** — references_chapters_ch04_source_human_resource_department, references_chapters_ch04_source_application_administration, references_chapters_ch04_source_authorization_administration, references_chapters_ch04_source_security_profile [EXTRACTED 1.00]
- **Role assignment, permission and activation in a session** — references_chapters_ch04_source_role, references_chapters_ch04_source_permission, references_chapters_ch04_source_session, references_chapters_ch04_source_least_privilege [EXTRACTED 1.00]
- **Distributed host audit and analysis flow** — references_chapters_ch08_source_host_agent, references_chapters_ch08_source_lan_monitor_agent, references_chapters_ch08_source_host_audit_record, references_chapters_ch08_source_central_manager [EXTRACTED 1.00]
- **Intrusion detection and response interoperability** — references_chapters_ch08_source_rfc_4766, references_chapters_ch08_source_intrusion_detection_message_exchange_format, references_chapters_ch08_source_intrusion_detection_exchange_protocol, references_chapters_ch08_source_figure_8_7_model_for_intrusion_detection_message_exchange [EXTRACTED 1.00]
- **Two firewall DMZ** — references_chapters_ch09_source_dmz_network, references_chapters_ch09_source_external_firewall, references_chapters_ch09_source_internal_firewall [EXTRACTED 1.00]
- **Runtime memory protections** — references_chapters_ch10_source_executable_address_space_protection, references_chapters_ch10_source_address_space_randomization, references_chapters_ch10_source_guard_pages [EXTRACTED 1.00]
- **Input form, size, origin, and numerical checks** — references_chapters_ch11_source_validating_input_syntax, references_chapters_ch11_source_input_size_and_buffer_overflow, references_chapters_ch11_source_canonicalization, references_chapters_ch11_source_numeric_input_validation [EXTRACTED 1.00]
- **Cloud computing service-model responsibility allocation** — references_chapters_ch13_source_figure_13_2_separation_of_responsibilities_in_cloud_service_models, references_chapters_ch13_source_software_as_a_service, references_chapters_ch13_source_platform_as_a_service, references_chapters_ch13_source_infrastructure_as_a_service, references_chapters_ch13_source_cloud_service_provider, references_chapters_ch13_source_cloud_service_consumer [EXTRACTED 1.00]
- **NIST reference architecture cloud actors** — references_chapters_ch13_source_cloud_service_provider, references_chapters_ch13_source_cloud_service_consumer, references_chapters_ch13_source_cloud_auditor, references_chapters_ch13_source_cloud_broker, references_chapters_ch13_source_cloud_carrier [EXTRACTED 1.00]
- **Risk assessment evidence and treatment priority** — references_chapters_ch14_source_asset, references_chapters_ch14_source_threat, references_chapters_ch14_source_existing_security_controls, references_chapters_ch14_source_risk_likelihood, references_chapters_ch14_source_risk_consequence, references_chapters_ch14_source_risk_level_determination, references_chapters_ch14_source_risk_register [EXTRACTED 1.00]
- **Incident Handling Functions** — references_chapters_ch17_source_detecting_incidents, references_chapters_ch17_source_triage_function, references_chapters_ch17_source_responding_to_incidents, references_chapters_ch17_source_documenting_incidents [EXTRACTED 1.00]
- **Four Layers of the IT Learning Continuum** — references_chapters_ch17_source_security_awareness, references_chapters_ch17_source_cybersecurity_basics_and_literacy, references_chapters_ch17_source_role_based_training, references_chapters_ch17_source_education_and_certification [EXTRACTED 1.00]
- **AES full-round state transformations** — references_chapters_ch20_source_aes_state, references_chapters_ch20_source_subbytes, references_chapters_ch20_source_shiftrows, references_chapters_ch20_source_mixcolumns, references_chapters_ch20_source_addroundkey [EXTRACTED 1.00]
- **Symmetric session-key distribution trust relationships** — references_chapters_ch20_source_session_key, references_chapters_ch20_source_permanent_key, references_chapters_ch20_source_key_distribution_center, references_chapters_ch20_source_security_service_module [EXTRACTED 1.00]
- **Nested HMAC construction** — references_chapters_ch21_source_secure_hash_function, references_chapters_ch21_source_hmac, references_chapters_ch21_source_hmac_inner_and_outer_pads, references_chapters_ch21_source_hmac_key_normalization, references_chapters_ch21_source_figure_21_4_hmac_structure [EXTRACTED 1.00]
- **Four Core S/MIME Content Protection Functions** — references_chapters_ch22_source_enveloped_data, references_chapters_ch22_source_signed_data, references_chapters_ch22_source_clear_signed_data, references_chapters_ch22_source_signed_and_enveloped_data [EXTRACTED 1.00]
- **PKIX Certificate and Revocation Lifecycle Roles** — references_chapters_ch23_source_end_entity, references_chapters_ch23_source_registration_authority_ra, references_chapters_ch23_source_certificate_authority_ca, references_chapters_ch23_source_crl_issuer, references_chapters_ch23_source_certificate_or_crl_repository [EXTRACTED 1.00]
- **Certified public-key use in a digital envelope** — references_chapters_ch02_source_public_key_certificates, references_chapters_ch02_source_certificate_authority_ca, references_chapters_ch02_source_public_key, references_chapters_ch02_source_private_key, references_chapters_ch02_source_secret_key, references_chapters_ch02_source_symmetric_encryption, references_chapters_ch02_source_digital_envelopes [EXTRACTED 1.00]
- **Integrated SQLi countermeasures** — references_chapters_ch05_source_sqli_countermeasures, references_chapters_ch05_source_defensive_coding, references_chapters_ch05_source_parameterized_query_insertion, references_chapters_ch05_source_input_type_checking, references_chapters_ch05_source_sqli_detection, references_chapters_ch05_source_run_time_prevention [EXTRACTED 1.00]
- **Layered malware visibility** — references_chapters_ch06_source_malware_detection, references_chapters_ch06_source_host_based_scanners_and_signature_based_anti_virus, references_chapters_ch06_source_perimeter_scanning_approaches, references_chapters_ch06_source_distributed_intelligence_gathering_approaches [EXTRACTED 1.00]
- **Coordinated response to link saturation** — references_chapters_ch07_source_responding_to_a_denial_of_service_attack, references_chapters_ch07_source_traffic_baseline, references_chapters_ch07_source_nonnetworked_isp_contact, references_chapters_ch07_source_incident_traffic_capture_and_analysis, references_chapters_ch07_source_upstream_filtering, references_chapters_ch07_source_contingency_strategy [EXTRACTED 1.00]
- **Reference monitor policy enforcement conditions** — references_chapters_ch12_source_reference_monitor, references_chapters_ch12_source_complete_mediation, references_chapters_ch12_source_reference_monitor_isolation, references_chapters_ch12_source_verifiability, references_chapters_ch12_source_security_kernel_database, references_chapters_ch12_source_audit_file [EXTRACTED 1.00]
- **Trusted computing services** — references_chapters_ch12_source_trusted_platform_module_tpm, references_chapters_ch12_source_authenticated_boot_service, references_chapters_ch12_source_certification_service, references_chapters_ch12_source_encryption_service [EXTRACTED 1.00]
- **Virtualized infrastructure traffic isolation** — references_chapters_ch12_source_virtualized_infrastructure_security, references_chapters_ch12_source_management_traffic, references_chapters_ch12_source_infrastructure_traffic, references_chapters_ch12_source_application_traffic, references_chapters_ch12_source_virtual_firewall [EXTRACTED 1.00]
- **Distributed audit trail flow** — references_chapters_ch18_source_security_audit_trail, references_chapters_ch18_source_audit_dispatcher, references_chapters_ch18_source_audit_trail_collector, references_chapters_ch18_source_figure_18_2_distributed_audit_trail_model_x_816 [EXTRACTED 1.00]
- **Security audit and alarms flow** — references_chapters_ch18_source_event_discriminator, references_chapters_ch18_source_audit_recorder, references_chapters_ch18_source_security_audit_trail, references_chapters_ch18_source_audit_analyzer, references_chapters_ch18_source_alarm_processor [EXTRACTED 1.00]
- **Common Criteria Privacy Class areas** — references_chapters_ch19_source_common_criteria_privacy_class, references_chapters_ch19_source_anonymity, references_chapters_ch19_source_pseudonymity, references_chapters_ch19_source_unlinkability, references_chapters_ch19_source_unobservability [EXTRACTED 1.00]
- **IEEE 802.11i RSN connection lifecycle** — references_chapters_ch24_source_discovery_phase, references_chapters_ch24_source_authentication_phase, references_chapters_ch24_source_key_management_phase, references_chapters_ch24_source_protected_data_transfer_phase, references_chapters_ch24_source_connection_termination [EXTRACTED 1.00]
- **Mobile device security control layers** — references_chapters_ch24_source_device_security, references_chapters_ch24_source_traffic_security, references_chapters_ch24_source_barrier_security, references_chapters_ch24_source_figure_24_2_mobile_device_security_elements [EXTRACTED 1.00]
- **RSN port-based network access** — references_chapters_ch24_source_supplicant, references_chapters_ch24_source_authenticator, references_chapters_ch24_source_authentication_server_as, references_chapters_ch24_source_controlled_port, references_chapters_ch24_source_uncontrolled_port, references_chapters_ch24_source_extensible_authentication_protocol_eap, references_chapters_ch24_source_4_way_handshake [EXTRACTED 1.00]

## Communities (77 total, 28 thin omitted)

### Community 0 - "Symmetric Encryption and Message Confidentiality"
Cohesion: 0.06
Nodes (12): AES round example Add Round Key, Figure 20.3 AES Encryption and Decryption, Figure 20.5 ChaCha20 State Matrix Initialization and Indexing, Figure 20.9 Automatic Key Distribution for Connection-Oriented Protocol, FIPS 197, FIPS 46 and FIPS 46-3, NIST SP 800-38A, NIST SP 800-67 (+4 more)

### Community 1 - "User Authentication"
Cohesion: 0.05
Nodes (7): Figure 3.1. The NIST SP 800-63-3 E-Authentication Architectural Model, Figure 3.2. Multifactor Authentication, Figure 3.3. UNIX Password Scheme, Iris Biometric System, NIST SP 800-171 Identification and Authentication Requirements, NIST SP 800-63-3 Digital Identity Guidelines, NIST SP 800-63B Authentication and Lifecycle Management

### Community 3 - "Intrusion Detection"
Cohesion: 0.06
Nodes (6): Figure 8.3 Agent Architecture, Figure 8.7 Model for Intrusion Detection Message Exchange, Figure 8.9 Snort Architecture, Intrusion Detection Exchange Protocol, Intrusion Detection Message Exchange Format, RFC 4766

### Community 4 - "IT Security Management and Risk"
Cohesion: 0.08
Nodes (7): Figure 14.3 Risk Assessment Process, ISO 31000:2018, ISO/IEC 27000 Series, ISO/IEC 27005:2018, NIST SP 800-30, NIST SP 800-53, Table 14.6 Silver Star Mines Risk Register

### Community 6 - "Malicious Software"
Cohesion: 0.07
Nodes (36): A Broad Classification of Malware, Activity traps, Advanced Persistent Threat (APT), Application allowlisting, Blended attack, Command-and-control traffic, Credential theft, phishing, and persistence, Distributed Intelligence Gathering Approaches (+28 more)

### Community 7 - "Legal and Ethical Aspects"
Cohesion: 0.06
Nodes (35): Data generation, Accountability for personal data processing, Anonymity, Authorized user observability, Codes of Conduct, Common Criteria Privacy Class, Computing artifact, Confidentiality (+27 more)

### Community 8 - "Firewalls and Intrusion Prevention Systems"
Cohesion: 0.08
Nodes (5): Figure 8.5 Example of NIDS Sensor Deployment, Figure 9.2 Example Firewall Configuration, Figure 9.6 Unified Threat Management Appliance, NIST SP 800-41, Table 9.2 Example Stateful Firewall Connection State Table

### Community 9 - "Operating System Security"
Cohesion: 0.06
Nodes (34): Application allow-listing, Application file permissions, Application Security, Archive, Australian hosting provider backup incident, Backup, BitLocker, Chroot jail (+26 more)

### Community 10 - "Cloud and IoT Security"
Cohesion: 0.09
Nodes (4): Figure 13.2 Separation of Responsibilities in Cloud Service Models, Figure 13.5 Security Considerations for Cloud Computing Assets, NIST SP 800-144, NIST SP 800-146

### Community 11 - "Security Auditing"
Cohesion: 0.08
Nodes (31): Alarm processor, Audit analysis timing, Audit analyzer, Audit archiver, Audit archives, Audit capture points, Audit dispatcher, Audit provider (+23 more)

### Community 12 - "Denial-of-Service Attacks"
Cohesion: 0.09
Nodes (29): Botnet, 2016 Dyn incident, Application resources, Attack detection and filtering, Attack prevention and preemption, Attack reaction, Attack source traceback and identification, Availability (+21 more)

### Community 13 - "Security Auditing 2"
Cohesion: 0.08
Nodes (29): Agent-based SIEM collection, Agentless SIEM collection, Application-Level Audit Trails, Audit analysis, Audit record prioritization, Audit review, Automatic response, Baselining (+21 more)

### Community 14 - "Cloud and IoT Security 2"
Cohesion: 0.09
Nodes (5): Figure 13.11 IoT Gateway Security Functions, ITU-T Y.2066, ITU-T Y.2067, NIST SP 800-145, NISTIR 8259

### Community 16 - "Wireless Network Security"
Cohesion: 0.11
Nodes (23): Application allowlisting, Barrier Security, Bring-your-own-device (BYOD), De-perimeterization, Device Security, Figure 24.2. Mobile Device Security Elements, Interaction with Other Systems, Intrusion detection and intrusion prevention systems (+15 more)

### Community 17 - "Operating System Security 2"
Cohesion: 0.11
Nodes (19): Application traffic, Container virtualization, Figure 12.2. Comparison of Virtual Machines and Containers, Guest OS isolation, Hypervisor, Hypervisor Firewall, Hypervisor Security, Infrastructure traffic (+11 more)

### Community 18 - "Wireless Network Security 2"
Cohesion: 0.18
Nodes (17): 4-way handshake, EAPOL-Key Confirmation Key (EAPOL-KCK), EAPOL-Key Encryption Key (EAPOL-KEK), Figure 24.10. IEEE 802.11i Key Hierarchies, Figure 24.11. IEEE 802.11i Phases of Operation: 4-Way Handshake and Group Key Handshake, Figure 24.12. IEEE 802.11i Pseudorandom Function, Group key handshake, Group keys (+9 more)

### Community 19 - "Public-Key Cryptography and Message Authentication"
Cohesion: 0.14
Nodes (3): Digital Signature Standard, Figure 21.8 Example of RSA Algorithm, Figure 21.9 The Diffie-Hellman Key Exchange Algorithm

### Community 21 - "Public-Key Cryptography and Message Authentication 2"
Cohesion: 0.17
Nodes (5): Figure 21.2 Message Digest Generation Using SHA-512, Figure 21.4 HMAC Structure, FIPS 180-4, FIPS 202, RFC 2104

### Community 23 - "Cryptographic Tools"
Cohesion: 0.22
Nodes (13): Advanced Encryption Standard (AES), Block cipher, Ciphertext, Cryptanalysis, Data Encryption Standard (DES), Electronic codebook (ECB) mode, Exhaustive key search, Modes of operation (+5 more)

### Community 24 - "Wireless Network Security 3"
Cohesion: 0.17
Nodes (13): Accidental association, IEEE 802.11, IEEE 802.11i, IEEE 802 Protocol Architecture, Rogue access point, Wi-Fi Alliance, Wi-Fi Protected Access (WPA), Wired Equivalent Privacy (WEP) (+5 more)

### Community 25 - "Cryptographic Tools 2"
Cohesion: 0.20
Nodes (12): Authenticated Encryption Modes of Use, Certificate authority (CA), Confidentiality, Digital Envelopes, Figure 2.8. Public-Key Certificate Use, Figure 2.9. Digital Envelopes, Post-quantum cryptography, Private key (+4 more)

### Community 28 - "Wireless Network Security 4"
Cohesion: 0.20
Nodes (12): Access control, Authentication Phase, Cipher suite, Connection termination, Discovery Phase, Figure 24.7. IEEE 802.11i Phases of Operation, Figure 24.8. IEEE 802.11i Phases of Operation: Capability Discovery, Authentication, and Association, IEEE 802.11i Phases of Operation (+4 more)

### Community 29 - "Cryptographic Tools 3"
Cohesion: 0.20
Nodes (11): Collision resistance, HMAC, Intrusion detection with file hashes, Keyed hash MAC, One-Way Hash Function, Preimage resistance, Second preimage resistance, Secure Hash Algorithm (SHA) (+3 more)

### Community 31 - "Legal and Ethical Aspects 2"
Cohesion: 0.24
Nodes (11): Clearinghouse, Consumer, Content provider, Copyrights, Digital Millennium Copyright Act (DMCA), Digital Rights Management (DRM), Distributor, Figure 19.2. DRM Components (+3 more)

### Community 32 - "Wireless Network Security 5"
Cohesion: 0.31
Nodes (11): Access point (AP), Basic service set (BSS), Distribution system (DS), Extended service set (ESS), Figure 24.5. IEEE 802.11 Extended Service Set, Independent BSS (IBSS), Integration, Protected Data Transfer Phase (+3 more)

### Community 37 - "Wireless Network Security 6"
Cohesion: 0.24
Nodes (10): AES in CTR mode, Cipher block chaining message authentication code (CBC-MAC), Counter Mode-CBC MAC Protocol (CCMP), EAP over LAN (EAPOL), Extensible Authentication Protocol (EAP), Figure 24.6. Elements of IEEE 802.11i, Privacy with message integrity, Remote Authentication Dial In User Service (RADIUS) (+2 more)

### Community 38 - "Wireless Network Security 7"
Cohesion: 0.24
Nodes (10): Authentication and key management (AKM) suite, Authentication, authorization, and accounting key (AAAK), Authentication server (AS), Authenticator, Controlled port, Figure 24.9. 802.1X Access Control, IEEE 802.1X, Pairwise primary key (PPK) (+2 more)

### Community 40 - "Cryptographic Tools 4"
Cohesion: 0.22
Nodes (9): Cipher-based Message Authentication Code (CMAC), Data integrity, Diffie–Hellman Key Agreement, Figure 2.3. Message Authentication Using a Message Authentication Code (MAC), Message authentication, Message authentication code (MAC), Secret key, Symmetric Key Exchange Using Public-Key Encryption (+1 more)

### Community 41 - "Database and Data Center Security"
Cohesion: 0.28
Nodes (9): Database auditing, Figure 5.8. Inference Example, Foreign key, Inference, Primary key, Relational database, SQL injection (SQLi), Structured Query Language (SQL) (+1 more)

### Community 44 - "Wireless Network Security 8"
Cohesion: 0.22
Nodes (9): Figure 24.1. Wireless Networking Components, MAC address filtering, MAC spoofing, Wireless eavesdropping, Wireless networking, Wireless Security Measures, Wireless site surveys, Wireless transmission encryption (+1 more)

### Community 46 - "Cryptographic Tools 5"
Cohesion: 0.36
Nodes (8): Digital Signature, Digital Signature Algorithm (DSA), Digital Signature Standard (DSS), Elliptic Curve Cryptography (ECC), Elliptic Curve Digital Signature Algorithm (ECDSA), Figure 2.7. Simplified Depiction of Essential Elements of Digital Signature Process, RSA, Table 2.3. Applications for Public-Key Cryptosystems

### Community 47 - "Database and Data Center Security 2"
Cohesion: 0.25
Nodes (8): Fixed database roles, Fixed server roles, Inference channel, Inference detection at query time, Inference detection during database design, Role-Based Access Control (RBAC), Table 5.2. Fixed Roles in Microsoft SQL Server, User-defined roles

### Community 48 - "Operating System Security 3"
Cohesion: 0.25
Nodes (8): Authenticated Boot Service, Certification Service, Encryption Service, Figure 12.4. TPM functional components, Figure 12.5. Decrypting a File Using a Protected Key, Protected Storage, Storage root key, Trusted Platform Module (TPM)

### Community 52 - "Wireless Network Security 9"
Cohesion: 0.29
Nodes (8): Cyclic redundancy check (CRC), Figure 24.3. IEEE 802.11 Protocol Stack, Figure 24.4. General IEEE 802 MPDU Format, Logical link control (LLC), MAC protocol data unit (MPDU), MAC service data unit (MSDU), Medium access control (MAC), Physical layer

### Community 54 - "Database and Data Center Security 3"
Cohesion: 0.29
Nodes (7): Authorization tables, Data definition language (DDL), Data manipulation language (DML), Database and Data Center Security, Database management system (DBMS), Figure 5.1. DBMS Architecture, Transaction manager

### Community 55 - "Database and Data Center Security 4"
Cohesion: 0.29
Nodes (7): Data center Tier 1, Data center Tier 2, Data center Tier 3, Data center Tier 4, Figure 5.13. TIA-942 Compliant Data Center Showing Key Functional Areas, Table 5.4. Data Center Tiers Defined in TIA-942, TIA-942

### Community 56 - "Operating System Security 4"
Cohesion: 0.29
Nodes (7): Audit file, Complete mediation, Figure 12.3. Reference Monitor Concept, Reference monitor, Reference monitor isolation, Security kernel database, Verifiability

### Community 59 - "Cryptographic Tools 6"
Cohesion: 0.33
Nodes (6): Keystream, Pseudorandom number generator (PRNG), Random and Pseudorandom Numbers, Stream ciphers, True random number generator (TRNG), Unpredictability

### Community 60 - "Database and Data Center Security 5"
Cohesion: 0.33
Nodes (6): Anomaly-based SQLi detection, Code analysis for SQLi, Run-time prevention, Signature-based SQLi detection, SQLi Countermeasures, SQLi detection

### Community 61 - "Database and Data Center Security 6"
Cohesion: 0.33
Nodes (6): Data Center Security, Figure 5.12. Data Center Security Model, Network Security, Physical Security, Site Security, Top-of-rack (ToR) switches

### Community 62 - "Database and Data Center Security 7"
Cohesion: 0.40
Nodes (5): Defensive coding, Input type checking, Least privilege for database applications, Parameterized query insertion, SQL DOM

### Community 63 - "Operating System Security 5"
Cohesion: 0.33
Nodes (6): Assurance requirements, Common Criteria (CC), Evaluation assurance levels (EALs), Functional requirements, Target of evaluation (TOE), Trusted Computer System Evaluation Criteria (TCSEC)

### Community 66 - "Database and Data Center Security 8"
Cohesion: 0.40
Nodes (5): Attribute indexes for encrypted records, Data Security, Database Encryption, Figure 5.9. A Database Encryption Scheme, Table 5.3. Encrypted Database Example

### Community 67 - "Database and Data Center Security 9"
Cohesion: 0.50
Nodes (5): Cascading Authorizations, Database Access Control, Figure 5.6. Teri Revokes Privilege from David, GRANT OPTION, REVOKE

### Community 68 - "Operating System Security 6"
Cohesion: 0.50
Nodes (5): Active Directory (AD), Security Account Manager (SAM), Security ID (SID), Windows Registry, Windows Security

### Community 69 - "Legal and Ethical Aspects 3"
Cohesion: 0.40
Nodes (5): Cybercrime and Computer Crime, Law Enforcement Challenges, Legal and Ethical Aspects, Table 19.1. Cybercrimes Cited in the Convention on Cybercrime, Table 19.2. CERT 2007 E-Crime Watch Survey Results

### Community 70 - "Wireless Network Security 10"
Cohesion: 0.70
Nodes (5): Association, Disassociation, Distribution, Reassociation, Table 24.2. IEEE 802.11 Services

### Community 71 - "Cryptographic Tools 7"
Cohesion: 0.50
Nodes (4): Back-end appliance, Background laptop and PC data encryption, Encryption of Stored Data, Library-based tape encryption

### Community 72 - "Operating System Security 7"
Cohesion: 0.67
Nodes (3): Linux/Unix Security, Pluggable authentication modules (PAM), Unix/Linux discretionary access control

## Knowledge Gaps
- **240 isolated node(s):** `FIPS 200`, `Cryptographic Tools`, `Plaintext`, `Ciphertext`, `Cryptanalysis` (+235 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 416 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **28 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Defense in Depth` connect `Overview 4` to `Firewalls and Intrusion Prevention Systems`?**
  _High betweenness centrality (0.016) - this node is a cross-community bridge._
- **What connects `FIPS 200`, `Cryptographic Tools`, `Plaintext` to the rest of the system?**
  _240 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Symmetric Encryption and Message Confidentiality` be split into smaller, more focused modules?**
  _Cohesion score 0.05660377358490566 - nodes in this community are weakly interconnected._
- **Why does `Fundamental Security Design Principles` connect `Overview 2` to `Overview 7`, `Overview 6`, `Overview 4`?**
  _High betweenness centrality (0.014) - this node is a cross-community bridge._
- **Should `User Authentication` be split into smaller, more focused modules?**
  _Cohesion score 0.05279034690799397 - nodes in this community are weakly interconnected._
- **Should `Access Control` be split into smaller, more focused modules?**
  _Cohesion score 0.0603921568627451 - nodes in this community are weakly interconnected._
- **Should `Intrusion Detection` be split into smaller, more focused modules?**
  _Cohesion score 0.05959183673469388 - nodes in this community are weakly interconnected._

Semantic token usage is unavailable from the host subagent API. The zero-valued counters above do not mean zero model usage.


## Source coverage

- ch01-source.md: 1342 of 1342 lines reviewed.
- ch02-source.md: 1553 of 1553 lines reviewed.
- ch03-source.md: 1514 of 1514 lines reviewed.
- ch04-source.md: 1565 of 1565 lines reviewed.
- ch05-source.md: 1282 of 1282 lines reviewed.
- ch06-source.md: 1336 of 1336 lines reviewed.
- ch07-source.md: 762 of 762 lines reviewed.
- ch08-source.md: 1286 of 1286 lines reviewed.
- ch09-source.md: 1054 of 1054 lines reviewed.
- ch10-source.md: 955 of 955 lines reviewed.
- ch11-source.md: 1238 of 1238 lines reviewed.
- ch12-source.md: 1389 of 1389 lines reviewed.
- ch13-source.md: 1544 of 1544 lines reviewed.
- ch14-source.md: 1269 of 1269 lines reviewed.
- ch15-source.md: 892 of 892 lines reviewed.
- ch16-source.md: 852 of 852 lines reviewed.
- ch17-source.md: 942 of 942 lines reviewed.
- ch18-source.md: 1449 of 1449 lines reviewed.
- ch19-source.md: 1187 of 1187 lines reviewed.
- ch20-source.md: 1386 of 1386 lines reviewed.
- ch21-source.md: 1508 of 1508 lines reviewed.
- ch22-source.md: 1051 of 1051 lines reviewed.
- ch23-source.md: 675 of 675 lines reviewed.
- ch24-source.md: 1292 of 1292 lines reviewed.

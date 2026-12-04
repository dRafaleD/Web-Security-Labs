# Web-Security-Labs

[🇬🇧 English](#english) | [🇹🇷 Türkçe](#türkçe)

# English

A beginner-friendly, hands-on web security learning journal.

The goal is to understand how web applications communicate before studying vulnerabilities. Labs focus on harmless local or explicitly authorized exercises.

## Labs

- [Day 1 — HTTP Fundamentals and Request/Response Analysis](labs/01-http-fundamentals/notes.md)
- [Day 2 — HTTP Methods, Headers, Cookies, Sessions and Authentication](labs/02-http-state-and-authentication/notes.md)
- [Day 3 — Browser Security, Same-Origin Policy, CORS and CSRF Foundations](labs/03-browser-security-sop-cors-csrf/notes.md)
- [Day 4 — XSS Foundations: Output Encoding and DOM Context](labs/04-xss-foundations-and-safe-rendering/notes.md)
- [Day 5 — Cookies, Sessions and Authentication Security](labs/05-cookies-sessions-and-authentication/notes.md)
- [Day 6 — Authorization and Access Control Foundations](labs/06-authorization-and-access-control/notes.md)
- [Day 7 — SQL Injection Foundations, Parameterized Queries and Input Boundaries](labs/07-sql-injection-and-parameterized-queries/notes.md)
- [Day 8 — Path Traversal, File Handling and Safe Resource Mapping](labs/08-path-traversal-and-safe-file-handling/notes.md)
- [Day 9 — File Upload Security, Content Validation, Storage Isolation and Safe Serving](labs/09-file-upload-security-and-safe-serving/notes.md)
- [Day 10 — SSRF Foundations, URL Parsing, Redirects and Egress Boundaries](labs/10-ssrf-url-parsing-and-egress-boundaries/notes.md)
- [Day 11 — API Security: BOLA, Mass Assignment and Rate-Limit Design](labs/11-api-security-bola-mass-assignment-and-rate-limits/notes.md)
- [Day 12 — CSRF, SameSite, Origin Validation and Request Intent](labs/12-csrf-samesite-origin-and-intent/notes.md)
- [Day 13 — CSP, Clickjacking and HTTP Response Headers](labs/13-csp-clickjacking-and-response-headers/notes.md)
- [Day 14 — CORS Origin Validation, Preflight and Credential Boundaries](labs/14-14-cors-origin-validation-and-preflight/notes.md)
- [Day 15 — Session Fixation, Cookie Rotation and Secure Logout](labs/15-session-fixation-cookie-rotation-and-logout/notes.md)
- [Day 16 — Password Recovery, Token Expiry and One-Time Use](labs/16-password-recovery-one-time-tokens/notes.md)
- [Day 17 — API Idempotency Keys, Replay Handling and Safe Retries](labs/17-api-idempotency-and-replay-defense/notes.md)
- [Day 18 — API Pagination, Resource Limits and Exhaustion Defense](labs/18-api-pagination-resource-limits/notes.md)
- [Day 19 — JWT Claims, Signature Verification and Authorization Boundaries](labs/19-jwt-signature-claims-and-authorization/notes.md)
- [Day 20 — File Upload Validation And Storage](labs/20-file-upload-validation-and-storage/notes.md)
- [Day 21 — Open Redirect Allowlists And URL Validation](labs/21-open-redirect-allowlists-and-url-validation/notes.md)
- [Bonus — Day 21 — CSRF And Samesite Cookie Boundaries](labs/21-csrf-and-samesite-cookie-boundaries/notes.md)
- [Day 22 — Input Canonicalization Before Validation](labs/22-input-canonicalization-before-validation/notes.md)
- [Day 23 — Login Throttling And Account Lockout Design](labs/23-login-throttling-and-account-lockout-design/notes.md)
- [Day 24 — Password Hashing Salts And Constant Time Compare](labs/24-password-hashing-salts-and-constant-time-compare/notes.md)
- [Day 25 — Set Cookie Attribute Audit](labs/25-set-cookie-attribute-audit/notes.md)
- [Day 26 — Session Idle And Absolute Timeouts](labs/26-session-idle-and-absolute-timeouts/notes.md)
- [Day 27 — Request Smuggling Header Ambiguity Checks](labs/27-request-smuggling-header-ambiguity-checks/notes.md)
- [Day 28 — Content Type Validation And Mime Sniffing](labs/28-content-type-validation-and-mime-sniffing/notes.md)
- [Day 29 — Secure Random Tokens Length And Entropy](labs/29-secure-random-tokens-length-and-entropy/notes.md)
- [Day 30 — Error Handling And Information Disclosure](labs/30-error-handling-and-information-disclosure/notes.md)
- [Day 31 — Dependency Pinning And Advisory Checks](labs/31-dependency-pinning-and-advisory-checks/notes.md)
- [Day 32 — Sensitive Data Redaction In Web Logs](labs/32-sensitive-data-redaction-in-web-logs/notes.md)
- [Day 33 — Subresource Integrity Hashes](labs/33-subresource-integrity-hashes/notes.md)
- [Day 34 — Password Policy Length And Breached Password Checks](labs/34-password-policy-length-and-breached-password-checks/notes.md)
- [Day 35 — Safe API Error Responses and Data Minimization](labs/35-api-error-response-data-minimization/notes.md)
- [Day 36 — Webhook HMAC Signatures and Replay Windows](labs/36-webhook-hmac-signatures-and-replay-windows/notes.md)
- [Day 37 — JSON Body Limits and Duplicate Keys](labs/37-json-body-limits-and-duplicate-keys/notes.md)
- [Day 38 — JSON Schema and Mass Assignment Guard](labs/38-json-schema-and-mass-assignment-guard/notes.md)
- [Day 39 — PATCH Field Authorization and Version Checks](labs/39-patch-field-authorization-and-version-checks/notes.md)
- [Day 40 — Idempotency Keys and Replay-Safe PATCH](labs/40-idempotency-keys-and-replay-safe-patch/notes.md)
- [Day 41 — Idempotency Expiry and Replay Boundaries](labs/41-idempotency-expiry-and-replay-boundaries/notes.md)
- [Day 42 — Concurrent Retries, Version Checks and Idempotency](labs/42-concurrent-retries-version-checks-and-idempotency/notes.md)
- [Day 43 — Idempotency Pending States and Retry Decisions](labs/43-idempotency-pending-states-and-retry-decisions/notes.md)
- [Day 44 — Pending Lease Expiry and Fencing Tokens](labs/44-pending-lease-expiry-and-fencing-tokens/notes.md)
- [Day 45 — Canonical Request Fingerprints and Scoped Idempotency](labs/45-canonical-request-fingerprints-and-scoped-idempotency/notes.md)
- [Day 46 — Duplicate JSON Keys and Canonical Request Identity](labs/46-duplicate-json-keys-and-canonical-request-identity/notes.md)
- [Day 47 — Request Size, Nesting Depth and Idempotency Boundaries](labs/47-request-size-depth-and-idempotency-boundaries/notes.md)
- [Day 48 — Unicode Normalization and Idempotency Equivalence](labs/48-unicode-normalization-and-idempotency-equivalence/notes.md)
- [Day 49 — Versioned Unicode Canonicalization and Idempotency Retries](labs/49-versioned-unicode-canonicalization-and-idempotency-retries/notes.md)
- [Day 50 — Idempotency Key Expiry and Reuse Tombstones](labs/50-idempotency-key-expiry-and-reuse-tombstones/notes.md)
- [Day 51 — Idempotent Operation Receipts and Reconciliation](labs/51-idempotent-operation-receipts-and-reconciliation/notes.md)
- [Day 52 — Practice Day: Object Authorization and Response Contracts](labs/52-object-authorization-matrix-practice/notes.md)
- [Day 53 — Response Field Allowlists and Role-Specific DTOs](labs/53-response-field-allowlists-and-role-specific-dtos/notes.md)
- [Day 54 — Response Contract Regression Tests](labs/54-response-contract-regression-tests/notes.md)
- [Day 55 — Nested Response Contracts and Projection](labs/55-nested-response-contracts-and-projection/notes.md)
- [Day 56 — Collection Response Contracts and Item Validation](labs/56-collection-response-contracts-and-item-validation/notes.md)
- [Day 57 — Collection Pagination and Response Bounds](labs/57-collection-pagination-and-response-bounds/notes.md)
- [Day 58 — Tenant-Scoped Keyset Pagination](labs/58-tenant-scoped-keyset-pagination/notes.md)
- [Day 59 — Pagination Cursor Scope Validation](labs/59-pagination-cursor-scope-validation/notes.md)
- [Day 60 — Pagination Stable Order and Tie Breakers](labs/60-pagination-stable-order-and-tie-breakers/notes.md)
- [Day 61 — Pagination Snapshot Revisions](labs/61-pagination-snapshot-revisions/notes.md)
- [Day 62 — Pagination Page Contract](labs/62-pagination-page-contract/notes.md)

## Learning path

Future labs will gradually cover headers, cookies, sessions, authentication, authorization, browser security controls, XSS, CSRF, SQL injection, path traversal, file upload security, SSRF, and API security.

## Safety

Practice security testing only against applications you own, intentionally vulnerable training targets, or systems you have explicit permission to test.

# Türkçe

Temelden başlayan, uygulamalı bir web güvenliği öğrenme günlüğü.

Amaç güvenlik açıklarını incelemeden önce web uygulamalarının nasıl iletişim kurduğunu anlamaktır. Lab'ler zararsız yerel veya açıkça izin verilmiş çalışmalar üzerine kuruludur.

## Lab'ler

- [Gün 1 — HTTP Temelleri ve Request/Response Analizi](labs/01-http-fundamentals/notes.tr.md)
- [Gün 2 — HTTP Methodları, Header'lar, Cookie'ler, Session ve Kimlik Doğrulama](labs/02-http-state-and-authentication/notes.tr.md)
- [Gün 3 — Browser Güvenliği, Same-Origin Policy, CORS ve CSRF Temelleri](labs/03-browser-security-sop-cors-csrf/notes.tr.md)
- [Gün 4 — XSS Temelleri: Output Encoding ve DOM Context](labs/04-xss-foundations-and-safe-rendering/notes.tr.md)
- [Gün 5 — Cookie, Session ve Authentication Güvenliği](labs/05-cookies-sessions-and-authentication/notes.tr.md)
- [Gün 6 — Authorization ve Access Control Temelleri](labs/06-authorization-and-access-control/notes.tr.md)
- [Gün 7 — SQL Injection Temelleri, Parametreli Sorgular ve Input Sınırları](labs/07-sql-injection-and-parameterized-queries/notes.tr.md)
- [Gün 8 — Path Traversal, File Handling ve Güvenli Resource Mapping](labs/08-path-traversal-and-safe-file-handling/notes.tr.md)
- [Gün 9 — File Upload Güvenliği, Content Validation, Storage Isolation ve Güvenli Serving](labs/09-file-upload-security-and-safe-serving/notes.tr.md)
- [Gün 10 — SSRF Temelleri, URL Ayrıştırma, Redirect ve Egress Güvenliği](labs/10-ssrf-url-parsing-and-egress-boundaries/notes.tr.md)
- [Gün 11 — API Güvenliği: BOLA, Mass Assignment ve Rate Limit Tasarımı](labs/11-api-security-bola-mass-assignment-and-rate-limits/notes.tr.md)
- [Gün 12 — CSRF, SameSite, Origin Doğrulaması ve İstek Niyeti](labs/12-csrf-samesite-origin-and-intent/notes.tr.md)
- [Gün 13 — CSP, Clickjacking ve HTTP Yanıt Başlıkları](labs/13-csp-clickjacking-and-response-headers/notes.tr.md)
- [Gün 14 — CORS Origin Doğrulama, Preflight ve Credential Sınırları](labs/14-14-cors-origin-validation-and-preflight/notes.tr.md)
- [Gün 15 — Session Fixation, Çerez Yenileme ve Güvenli Çıkış](labs/15-session-fixation-cookie-rotation-and-logout/notes.tr.md)
- [Gün 16 — Parola Kurtarma, Token Süresi ve Tek Kullanım](labs/16-password-recovery-one-time-tokens/notes.tr.md)
- [Gün 17 — API Idempotency Anahtarları, Tekrar Oynatma ve Güvenli Yeniden Deneme](labs/17-api-idempotency-and-replay-defense/notes.tr.md)
- [Gün 18 — API Sayfalama, Kaynak Limitleri ve Tüketim Koruması](labs/18-api-pagination-resource-limits/notes.tr.md)
- [Gün 19 — JWT Claim, İmza Doğrulama ve Yetkilendirme Sınırları](labs/19-jwt-signature-claims-and-authorization/notes.tr.md)
- [Gün 20 — File Upload Validation And Storage](labs/20-file-upload-validation-and-storage/notes.tr.md)
- [Gün 21 — Open Redirect Allowlists And URL Validation](labs/21-open-redirect-allowlists-and-url-validation/notes.tr.md)
- [Ek çalışma — Gün 21 — CSRF And Samesite Cookie Boundaries](labs/21-csrf-and-samesite-cookie-boundaries/notes.tr.md)
- [Gün 22 — Input Canonicalization Before Validation](labs/22-input-canonicalization-before-validation/notes.tr.md)
- [Gün 23 — Login Throttling And Account Lockout Design](labs/23-login-throttling-and-account-lockout-design/notes.tr.md)
- [Gün 24 — Password Hashing Salts And Constant Time Compare](labs/24-password-hashing-salts-and-constant-time-compare/notes.tr.md)
- [Gün 25 — Set Cookie Attribute Audit](labs/25-set-cookie-attribute-audit/notes.tr.md)
- [Gün 26 — Session Idle And Absolute Timeouts](labs/26-session-idle-and-absolute-timeouts/notes.tr.md)
- [Gün 27 — Request Smuggling Header Ambiguity Checks](labs/27-request-smuggling-header-ambiguity-checks/notes.tr.md)
- [Gün 28 — Content Type Validation And Mime Sniffing](labs/28-content-type-validation-and-mime-sniffing/notes.tr.md)
- [Gün 29 — Secure Random Tokens Length And Entropy](labs/29-secure-random-tokens-length-and-entropy/notes.tr.md)
- [Gün 30 — Error Handling And Information Disclosure](labs/30-error-handling-and-information-disclosure/notes.tr.md)
- [Gün 31 — Dependency Pinning And Advisory Checks](labs/31-dependency-pinning-and-advisory-checks/notes.tr.md)
- [Gün 32 — Sensitive Data Redaction In Web Logs](labs/32-sensitive-data-redaction-in-web-logs/notes.tr.md)
- [Gün 33 — Subresource Integrity Hashes](labs/33-subresource-integrity-hashes/notes.tr.md)
- [Gün 34 — Password Policy Length And Breached Password Checks](labs/34-password-policy-length-and-breached-password-checks/notes.tr.md)
- [Gün 35 — Güvenli API Hata Yanıtları ve Veri Minimizasyonu](labs/35-api-error-response-data-minimization/notes.tr.md)
- [Gün 36 — Webhook HMAC İmzaları ve Replay Süresi](labs/36-webhook-hmac-signatures-and-replay-windows/notes.tr.md)
- [Gün 37 — JSON Gövde Sınırları ve Yinelenen Anahtarlar](labs/37-json-body-limits-and-duplicate-keys/notes.tr.md)
- [Gün 38 — JSON Şeması ve Toplu Alan Atama Savunması](labs/38-json-schema-and-mass-assignment-guard/notes.tr.md)
- [Gün 39 — PATCH Alan Yetkisi ve Sürüm Kontrolü](labs/39-patch-field-authorization-and-version-checks/notes.tr.md)
- [Gün 40 — PATCH Tekrarları ve Idempotency Key](labs/40-idempotency-keys-and-replay-safe-patch/notes.tr.md)
- [Gün 41 — Idempotency Süresi ve Replay Sınırları](labs/41-idempotency-expiry-and-replay-boundaries/notes.tr.md)
- [Gün 42 — Eşzamanlı İstekler, Sürüm ve Idempotency](labs/42-concurrent-retries-version-checks-and-idempotency/notes.tr.md)
- [Gün 43 — Idempotency PENDING Durumu ve Tekrar İstek Kararları](labs/43-idempotency-pending-states-and-retry-decisions/notes.tr.md)
- [Gün 44 — Bekleyen İşlem Kiraları ve Fencing Token](labs/44-pending-lease-expiry-and-fencing-tokens/notes.tr.md)
- [Gün 45 — Standart İstek Özeti ve Idempotency Kapsamı](labs/45-canonical-request-fingerprints-and-scoped-idempotency/notes.tr.md)
- [Gün 46 — JSON Tekrar Anahtarlar ve İstek Kimliği](labs/46-duplicate-json-keys-and-canonical-request-identity/notes.tr.md)
- [Gün 47 — JSON Boyut/Derinlik Sınırları ve Idempotency](labs/47-request-size-depth-and-idempotency-boundaries/notes.tr.md)
- [Gün 48 — Unicode Normalizasyonu ve Idempotency Eşitliği](labs/48-unicode-normalization-and-idempotency-equivalence/notes.tr.md)
- [Gün 49 — Sürümlü Unicode Normalizasyonu ve Idempotency](labs/49-versioned-unicode-canonicalization-and-idempotency-retries/notes.tr.md)
- [Gün 50 — Idempotency Anahtarı Süresi ve Tombstone](labs/50-idempotency-key-expiry-and-reuse-tombstones/notes.tr.md)
- [Gün 51 — Idempotent İşlem Makbuzları ve Uzlaştırma](labs/51-idempotent-operation-receipts-and-reconciliation/notes.tr.md)
- [Gün 52 — Uygulama Günü: Nesne Yetkilendirmesi ve Yanıt Sözleşmesi](labs/52-object-authorization-matrix-practice/notes.tr.md)
- [Gün 53 — Yanıt Alanı İzin Listesi ve Role Özel DTO](labs/53-response-field-allowlists-and-role-specific-dtos/notes.tr.md)
- [Gün 54 — Yanıt Sözleşmesi Regresyon Testleri](labs/54-response-contract-regression-tests/notes.tr.md)
- [Gün 55 — İç İçe API Yanıt Sözleşmeleri ve Alan Projeksiyonu](labs/55-nested-response-contracts-and-projection/notes.tr.md)
- [Gün 56 — Liste Yanıtı Sözleşmeleri ve Öğe Doğrulama](labs/56-collection-response-contracts-and-item-validation/notes.tr.md)
- [Gün 57 — Liste Sayfalama ve Yanıt Sınırları](labs/57-collection-pagination-and-response-bounds/notes.tr.md)
- [Gün 58 — Kiracı Kapsamlı Anahtar Tabanlı Sayfalama](labs/58-tenant-scoped-keyset-pagination/notes.tr.md)
- [Gün 59 — Sayfalama Cursor Kapsamı Doğrulama](labs/59-pagination-cursor-scope-validation/notes.tr.md)
- [Gün 60 — Sayfalamada Kararlı Sıra ve Eşitlik Anahtarı](labs/60-pagination-stable-order-and-tie-breakers/notes.tr.md)
- [Gün 61 — Sayfalama snapshot sürümleri](labs/61-pagination-snapshot-revisions/notes.tr.md)
- [Gün 62 — Sayfalama yanıt sözleşmesi](labs/62-pagination-page-contract/notes.tr.md)

## Öğrenme yolu

İlerleyen lab'lerde header'lar, cookie'ler, session'lar, authentication, authorization, browser güvenlik kontrolleri, XSS, CSRF, SQL injection, path traversal, file upload güvenliği, SSRF ve API security konuları adım adım işlenecektir.

## Güvenlik

Güvenlik testlerini yalnızca sahibi olduğunuz uygulamalarda, kasıtlı olarak savunmasız eğitim hedeflerinde veya test etmek için açık izin aldığınız sistemlerde gerçekleştirin.

## Latest lab

- **Day 62 — Pagination Page Contract**
- [English notes](labs/62-pagination-page-contract/notes.md) · [Türkçe notlar](labs/62-pagination-page-contract/notes.tr.md) · [Exercise and checks](labs/62-pagination-page-contract/lab.py)

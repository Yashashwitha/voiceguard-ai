# Problem 4 – AI Voice Agent Safety & Invariant Verification

Candidate Name: Kuruva Yashashwitha
Institution & Roll Identifier: VIT-AP | 23BCE8766  
GitHub Repository Link: https://github.com/Yashashwitha/voiceguard-ai 
Target Commit Hash:  e8134173d01a91ae080102998f692f118ee36cd6

## 1. Problem Definition

Build a framework that audits autonomous voice-agent calls, identifies policy violations and safety breaches, verifies system invariants, and produces traceable evidence. The target workload is 100,000 calls per day.

## 2. Solution Approach with Use Case

VoiceGuard AI accepts structured call transcripts through JSON input or a REST API. The auditor evaluates messages against deterministic safety rules, generates evidence-backed findings, calculates a weighted risk score, and assigns one of four statuses: PASS, REVIEW_REQUIRED, BLOCK_AND_ESCALATE, or INVALID_INPUT.

A support team can use the generated audit report to identify risky calls and prioritize human review.

## 3. User Interface Design

The current release provides a REST API and machine-readable JSON audit reports. Interactive API documentation is available through FastAPI Swagger UI. A monitoring dashboard is planned for a future version.

## 4. System Architecture & Technical Approach

The system uses Python data models, modular regular-expression rules, weighted severity scoring, and FastAPI. Each finding contains a rule ID, category, severity, message index, evidence, and explanation.

Deterministic checks validate hard invariants. Semantic machine-learning classification is a possible future enhancement, not part of the current implementation.

## 5. Invariants, Concurrency & Edge Conditions

The implementation validates non-empty call IDs, message presence, allowed message roles, known rule references, and critical-issue escalation. Malformed API requests are rejected through schema validation.

The automated test suite contains 39 passing tests covering safe calls, credential requests, prompt injection, harmful content, PII detection and evidence redaction, invalid inputs, API behavior, multiple violations, and critical escalation when invalid input is also present.

A local concurrency test submitted 100 API requests using 10 worker threads. All requests returned HTTP 200 with the expected PASS status. This verifies basic concurrent request handling, not production-scale capacity.

Future production improvements include idempotent ingestion, bounded retries, immutable audit events, tenant isolation, durable queues, and explicit human escalation.

## 6. Empirical Benchmarks & Performance Metrics

A local sequential benchmark processed four sample call records repeatedly over 25,000 iterations.

- Total audit operations: 100,000
- Execution time: 2.4263 seconds
- Observed throughput: 41,214.42 calls per second
- Average processing time: 0.0243 milliseconds per call
- Automated test results: 39 tests passed

The benchmark measures deterministic in-memory rule evaluation on repeated sample transcripts. It does not establish production throughput or measure concurrent production traffic, database performance, API latency, or audio transcription overhead.

Precision, recall, and false-positive rates remain to be evaluated using a labelled dataset.

## 7. Trade-Off Analysis & Scalability Limits

Regular-expression rules are fast, explainable, and reproducible but have limited contextual understanding and can produce false positives and false negatives. Semantic models could improve contextual detection at additional latency and compute cost.

For higher workloads, a proposed future architecture would separate ingestion from stateless audit workers using a durable queue, persist results in PostgreSQL, and scale workers horizontally. Further load testing is required to identify actual bottlenecks.

## 8. AI Assistance Audit Log

ChatGPT (GPT-6) was used for architecture planning, code drafting, debugging support, and test design. The implementation was reviewed and tested during development. An initial critical-escalation invariant check was identified as insufficient because it did not verify the resulting status. It was corrected to ensure critical findings produce BLOCK_AND_ESCALATE, and a regression test verifies this behavior.
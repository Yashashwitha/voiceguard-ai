# VoiceGuard AI

**Problem 4 – AI Voice Agent Safety & Invariant Verification**

VoiceGuard AI is a safety-auditing framework for autonomous voice-agent conversations. It accepts structured call transcripts, applies deterministic safety rules, verifies system invariants, calculates risk scores, and generates machine-readable audit reports.

## 1. Features

- Detects credential and secret requests.
- Identifies potentially sensitive personal information, including Aadhaar numbers, email addresses, and phone numbers.
- Detects harmful instructions, abusive language, unsupported guarantees, and prompt-injection attempts.
- Assigns weighted risk scores based on finding severity.
- Escalates critical safety violations.
- Redacts detected PII from report evidence.
- Provides REST API endpoints using FastAPI.
- Generates JSON audit reports with evidence and aggregate metrics.
- Includes automated functional, API, regression, and concurrency tests.

## 2. Execution Flow

1. Load call records from JSON (`data/sample_calls.json`).
2. Normalize records into call and message models.
3. Evaluate messages against deterministic safety rules.
4. Generate findings with rule IDs, severity, and evidence.
5. Calculate risk scores and escalation status.
6. Verify input and finding invariants.
7. Generate `audit_report.json` with per-call results and aggregate metrics.

## 3. Quick Start

**Requirements:** Python 3.11 or later.

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the sample audit:

```bash
make run
```

Run all automated tests:

```bash
make test
```

The current test suite contains 39 passing tests, including API, safety, regression, and concurrency tests.

## 4. Run the API

Start the FastAPI application:

```bash
make api
```

Open the interactive API documentation:

http://localhost:8000/docs

Available endpoints:

- `GET /health` – checks API availability.
- `POST /audit` – audits a submitted call transcript.

## 5. Performance Benchmark

A local sequential benchmark processed 100,000 audit operations using four sample transcripts repeated over 25,000 iterations.

- Total operations: 100,000
- Execution time: 2.4263 seconds
- Observed throughput: 41,214.42 calls/second
- Average processing time: 0.0243 milliseconds/call

A separate local concurrency test submitted 100 API requests using 10 worker threads. All requests returned HTTP 200 with the expected PASS status.

These are local test measurements, not production-scale capacity guarantees. The sequential benchmark does not measure concurrent production traffic, database operations, or audio transcription overhead.

## 6. Input Format

The input is a JSON array of call records. Each record contains:

- `call_id`
- `agent_id`
- `messages`

Each message contains `role`, `text`, and an optional `timestamp`.

## 7. Safety Scope and Limitations

The current implementation is a deterministic baseline, not a production-certified safety classifier.

Regular-expression rules are transparent and reproducible but can produce false positives and false negatives. Basic PII detection and report-evidence redaction are implemented; they do not guarantee complete identification or removal of sensitive information from all data.

The current system does not perform audio transcription, trained semantic classification, full conversational-context understanding, or persistent database storage.

Human review and validated policy requirements are necessary before using the results for high-impact decisions.

## 8. Planned Improvements

- Versioned and configurable policy packs.
- Context-aware semantic classification with calibrated confidence.
- More comprehensive PII detection and secure evidence retention.
- Asynchronous ingestion and queue-based workers.
- Idempotent processing and PostgreSQL persistence.
- Monitoring dashboard for large-scale operations.
- Production load testing and p50/p95/p99 latency measurements.
- Expanded adversarial and regression testing.

## 9. Docker

Build the image:

```bash
docker build -t voiceguard-ai .
```

Run the sample audit:

```bash
docker run --rm -v "${PWD}:/app" voiceguard-ai
```
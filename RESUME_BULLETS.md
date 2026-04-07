# Resume Bullets

Use the set that best matches the internship you are applying for. Keep 2 to 4 bullets, not all of them.

## AI/ML Internship

### Stronger technical bullets

- Built a real-time privacy-preserving computer vision platform for face detection, tracking, and anonymization using Python, OpenCV, DeepSORT, and optional YOLO-based inference.
- Engineered a modular inference pipeline that produced structured frame-level outputs including detections, tracked identities, anonymization mode, and latency metrics.
- Designed configurable vision backends and privacy filters to support multiple anonymization strategies such as Gaussian blur, pixelation, and black-box masking.
- Added synthetic benchmarking and runtime observability to evaluate inference latency and monitor processing performance across pipeline modes.

### Shorter resume-safe bullets

- Built a real-time computer vision pipeline for face anonymization using OpenCV, DeepSORT, and FastAPI.
- Added inference metrics and benchmark reporting to track latency and performance regressions.
- Designed privacy-preserving image processing workflows for live and uploaded media.

## Backend Internship

### Stronger technical bullets

- Exposed a computer vision pipeline as a FastAPI service with endpoints for health checks, configuration inspection, runtime metrics, image anonymization, and metadata reporting.
- Improved deployability by Dockerizing the API service and separating runtime, CI, and local development dependencies for cleaner environment management.
- Added GitHub Actions CI to run compile checks, unit tests, and benchmark artifact generation on every push and pull request.
- Structured the codebase into service, pipeline, processing, and utility layers to improve maintainability and support multiple interfaces from the same core logic.

### Shorter resume-safe bullets

- Built and Dockerized a FastAPI service for privacy-preserving image processing.
- Added CI pipelines for automated testing, validation, and benchmark artifact generation.
- Refactored the project into modular backend components for maintainability and reuse.

## Software Engineering Internship

### Stronger technical bullets

- Developed an end-to-end privacy engineering project spanning real-time processing, API design, dashboard integration, CI automation, Docker deployment, and performance reporting.
- Refactored a prototype into a modular production-style codebase with clear separation of concerns across application interfaces, core pipeline logic, and utilities.
- Implemented logging, runtime metrics, benchmark scripts, and reproducible reports to improve project reliability and engineering maturity.
- Built reusable tooling so the same privacy pipeline could support a desktop app, web dashboard, API service, and automated benchmark workflow.

### Shorter resume-safe bullets

- Built an end-to-end software project combining computer vision, backend APIs, CI, and Docker deployment.
- Improved maintainability by modularizing the architecture and adding runtime monitoring utilities.
- Added reusable scripts and reporting workflows to make the project more production-ready.

## Selection guide

- Use AI/ML bullets when the role mentions machine learning, computer vision, model deployment, or AI engineering.
- Use Backend bullets when the role emphasizes APIs, microservices, infrastructure, deployment, or system design.
- Use Software Engineering bullets when the role is broader and you want to show full-stack project ownership without overselling ML research.

## Quick customization tips

- If space is tight, prefer one architecture bullet, one deployment/CI bullet, and one measurable performance or observability bullet.
- If the company is AI-focused, mention `computer vision`, `inference pipeline`, and `latency metrics`.
- If the company is backend-focused, mention `FastAPI`, `Docker`, `CI`, and `modular service design`.
- If the company is general SWE-focused, emphasize `end-to-end engineering`, `maintainability`, and `deployment readiness`.

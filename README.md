# swe-study

A software-engineering study project: a deep knowledge taxonomy and an assessment platform built on top of it.

## Contents

- `ML/docs/` - the machine-learning knowledge taxonomy. One markdown file per top-level topic, each a four-level hierarchy (topic, subtopic, chapter, subchapter) with question themes under every leaf.
- `ML/backend/` - the backend service. An offline generator turns the taxonomy into question banks; an API serves them as multiple-choice tests and open-ended questions. Runs in Docker.
- `getRemovableIndices/` - a sample coding task (statement, solution, test cases).

## Backend layout

- `app/core` - configuration
- `app/schemas` - data models for stored questions
- `app/services` - business logic, including the language-model client
- `app/api` - HTTP routes
- `app/repositories` - data access
- `scripts/generation` - the offline question generator
- `tests` - the test suite

## Question banks

Multiple-choice questions are stored as JSON Lines under `data/mcq/`, open-ended questions as JSON under `data/open_q/`, one file per topic.

## Configuration and services

The environment template is `ML/backend/.env.example`. Services are defined in `ML/backend/docker-compose.yaml`.

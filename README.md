# Finora

Track personal income and expenses in one simple local dashboard.

## Overview and existing setup

Local income and expense tracker with balance calculations, categories and JSON export.

## Run locally
Serve the repository with a static HTTP server, or open index.html for basic functionality. 

## Deploy on Vercel
Import this repository, select Other as the framework preset, leave build and install commands empty, and serve the repository root. No dependencies or environment variables are required.

## Scope
Browser-only prototype. No server, account system, shared database or cloud synchronization. Browser end-to-end tests and live deployment have not been performed.

## Technology stack

HTML, CSS, JavaScript and localStorage.

## System architecture

```mermaid
flowchart TD
    N0["Transaction form"] --> N1
    N1["Validate amount and category"] --> N2
    N2["Income / expense records"] --> N3
    N3["Balance calculation"] --> N4
    N4["Local storage and JSON export"]
```

## Application workflow

```mermaid
flowchart LR
    N0["Add an income record"] --> N1
    N1["Add an expense record"] --> N2
    N2["Select a category"] --> N3
    N3["Review totals and balance"] --> N4
    N4["Export transaction records"]
```

## How to use

1. Add an income record.
2. Add an expense record.
3. Select a category.
4. Review totals and balance.
5. Export transaction records.

## Project structure

```text
finora/
├── README.md
└── index.html
```

## Suggested verification checklist

- [ ] Add sample income and expense and check balance.
- [ ] Refresh and verify the records.
- [ ] Search or export sample transactions.

This is a reproducible checklist for local verification; the documentation update does not claim that these tests were executed.

## Repository and portfolio

[Source code](https://github.com/Harsh496-rajput/finora) · [Harsh Raj portfolio](https://www.harshrajportfolio.in/)

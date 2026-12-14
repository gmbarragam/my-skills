# introducing software factories as code

- author: @poteto
- date: 2026-12-11
- url: https://x.com/poteto/status/2131281895103385616
- likes: 5623, replies: 342
- kept by hand (`manual` in sources.tsv): refresh.py indexes this file and never rewrites it, because the diagram lives in an image

**Satire.** Every box below is what she mocks, not what she recommends: an intake that ices the real bug, agents that approve their own PRs and grade YAML formatting, a dashboard of rigor scores and merged PRs whose net output is one poteto, and the actual product squeezed into the last two minutes. Never quote a line of it as her practice. Read it as the joke version of "centralized software factories are planned economies" (2026-12-06).

## Post

introducing software factories as code

> image: a QR code. It decodes to a mermaid.live link of this flowchart (decoded 2026-12-13; the same diagram as the link the owner shared):

```mermaid
flowchart TD
  subgraph IN["1. Strategic Alignment & Intake"]
    U["Customer Bug<br/>(Checkout broken since Oct)"] -->|"auto-triage: out of scope"| B["Backlog Icebox<br/>(Est. Q4 2029)"]
    VP["VP reads X post<br/>about Software Factories"] --> F1["factory.yaml v4.1"]
  end

  subgraph FAC["2. Enterprise Software Factory"]
    F1 --> L["Spec Linter Agent"]
    L -->|"validates indentation"| O["Orchestrator Agent"]
    O --> MA["Meta-Architect Agent"]
    O --> WA["Whitespace Quota Agent"]
    O --> RA["RFC Writer Agent"]
    O --> PR["Prompt Refiner Agent"]
    RA -->|"RFC-419"| MA
    PR -->|"adds rigor"| MA
    MA -->|"proposes v4.2"| SR["Spec Reviewer Agent"]
    SR -->|"approves own PR"| G{"Governance Gate"}
    G -->|"needs more rigor"| SF["Sub-Factory Generator"]
    SF -->|"emits factory.yaml"| MF["Meta-Factory v1.0"]
    MF -->|"generates prompts"| O
    G -->|"approved"| EV["Eval Harness"]
    EV -->|"grades yaml formatting"| D["Factory Dashboard<br/>99.4% Rigor Score"]
    WA -->|"10,000 PRs merged"| D
    D -->|"drift detected"| MA
  end

  subgraph GOV["3. Governance & Synergy"]
    D --> SY["Factory Sync<br/>(48 attendees, MWF)"]
    SY -->|"action item"| QR["Migrate factory.yaml<br/>to factory.qr.png"]
    QR -->|"opens RFC"| L
    SY -->|"Q4 deliverable"| POT["Net Output:<br/>1 (one) poteto"]
    SY -.->|"last 2m if time"| P["Actual Product"]
    P -.->|"blocked on Meta-Factory v2"| B
  end

  style U fill:#fee2e2,stroke:#b91c1c
  style P fill:#fee2e2,stroke:#b91c1c
  style B fill:#f3f4f6,stroke:#6b7280,stroke-dasharray: 5 5
  style D fill:#dcfce7,stroke:#15803d
  style POT fill:#fef3c7,stroke:#b45309

```

## Q&A by @poteto

None kept: her replies under the post continue the joke.

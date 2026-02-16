# Agentic Workflow — Multi-Agent Email Campaign Orchestration

A structured agent-based workflow built with CrewAI to generate, validate, and execute bulk email campaigns through coordinated task delegation.

This project explores how distinct AI agents can collaborate in a controlled pipeline where content creation, review, and execution are intentionally separated.

---

## Concept

The workflow models a three-stage process:

1. Campaign creation
2. Content supervision and validation
3. Tool-driven execution

Instead of relying on a single agent to complete all steps, the system distributes responsibilities across specialized roles to maintain clarity, review checkpoints, and deterministic execution of actions.

---

## Architecture Overview

CampaignCreator → Supervisor → EmailSender (Tool Execution)
↓ ↓ ↓
Draft Content Reviewed Content Bulk Dispatch via CSV


Each stage operates independently, while passing structured output forward through task context.

The final stage explicitly invokes a tool (`send_bulk_email_tool`) rather than generating simulated confirmation, reinforcing controlled automation over generative output.

---

## Repository Structure

Agentic-workflow/
├── agent.py # Agent role definitions
├── crew.py # Crew configuration and orchestration
├── tasks.py # Task definitions and execution flow
├── tools.py # Tool implementations (bulk email sender)
├── contacts.csv # Recipient dataset
├── requirements.txt
└── README.md


---

## Workflow Components

### Campaign Creator

Generates a campaign strategy based on:

- Occasion
- Product
- Discount value
- Audience considerations

Produces structured messaging including outline and positioning elements.

---

### Supervisor

Reviews and refines generated content:

- Evaluates clarity and relevance
- Adjusts tone if necessary
- Approves the final email body

Acts as a control layer between generation and execution.

---

### Email Sender

Executes the approved content by:

- Calling `send_bulk_email_tool`
- Using `contacts.csv` as recipient source
- Returning a confirmation log of execution

Tool execution is mandatory — the system does not rely on generated confirmation text.

---

## Design Considerations

- Separation of generation and execution
- Explicit tool invocation over simulated output
- Context-aware task chaining
- Modular agent responsibilities
- Expandable task structure

The workflow prioritizes structured delegation rather than monolithic prompts.

---

## Current Repository State

- Single `master` branch
- No open issues
- No open pull requests

Development is centralized and iterative.

---

## Setup

### Install Dependencies

```bash
pip install -r requirements.txt
Configure Contacts
Ensure contacts.csv contains the appropriate recipient fields required by send_bulk_email_tool.

Run
Execute the Crew orchestration entrypoint:

python crew.py
(Or the script responsible for initializing the Crew.)

Potential Extensions
Campaign personalization variables per recipient

Retry logic and delivery validation

Rate limiting strategies

Logging and campaign metrics

Template abstraction layer

Segmented campaign routing

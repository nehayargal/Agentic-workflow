# Agentic Workflow for GitHub Repository Analysis

A collaborative AI-oriented automation workflow designed to analyze GitHub repositories using an ensemble of specialized agents.

This project demonstrates how coordinated tools and agents can extract structured repository insights, generate navigable documentation, and summarize project components using programmatic GitHub interactions.

---

## 🧩 What the Project Does

The Agentic Workflow brings together a set of modular agents to:

- Discover and list repository files
- Summarize structural elements in a Markdown file tree
- Retrieve open issues and pull requests
- Summarize branch information
- Combine outputs into cohesive summaries

Agents are backed by custom tools that interface with the GitHub MCP server to retrieve repository content without manual browsing.

---

## 🧠 Core Components

### 🔹 Agents

Each agent is configured to perform a specific role:

- **Repository Structure Auditor**  
  Lists directories and files in a repository and generates a Markdown file tree.

- **GitHub Issue Analyst**  
  Lists and summarizes open issues.

- **Pull Request Lister**  
  Retrieves the most recent pull requests.

- **Branch Reporter**  
  Summarizes branches and their status.

Agents are constructed using a uniform pattern that emphasizes reusability and clarity.

---

## 🛠 Architecture Overview

User Input (GitHub URL)
↓
Django UI Form
↓
CrewAI Execution
↓
Tool calls to MCP GitHub Server
↓
Structured JSON + Markdown Outputs
↓
Rendered HTML + Downloadable Reports


This workflow separates concerns between:

- Data acquisition (tools)
- Task orchestration (agents)
- Human interaction (Django UI)

---

## 📁 Project Structure

Agentic-workflow/
├── mcp_integration/
│ ├── mcp_manager/
│ │ ├── agents/
│ │ ├── tools/
│ │ ├── tasks/
│ │ ├── templates/
│ │ └── views.py
│ ├── generated_docs/
│ └── settings.py
├── manage.py
└── README.md


---

## 🛠 Tools Used

- **Python 3.11**
- **Django**
- **CrewAI**
- **GitHub MCP Server**
- **Markdown & HTML Renderer**
- **GitHub Personal Access Token (PAT)**
- **Environment variable configuration**

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/nehayargal/Agentic-workflow
cd Agentic-workflow
2. Create a Python environment
python3 -m venv venv
source venv/bin/activate
3. Install dependencies
pip install -r requirements.txt
4. Configure credentials
Create a .env file:

touch .env
Add:

OPENAI_API_KEY=your_openai_key
GITHUB_PERSONAL_ACCESS_TOKEN=your_github_pat
And ensure .env is excluded from version control.

5. Start the server
python manage.py runserver
Visit:

http://localhost:8000
🧠 How It Works
Users enter a GitHub repository URL

The Django UI captures input

Agents trigger tools to collect:

File structures

Issues

Pull requests

Branch summaries

Output is compiled into Markdown and optionally converted to HTML for presentation

Results can be downloaded from the UI

🚀 Practical Use Cases
Quickly exploring complex GitHub repositories

Aggregating documentation structure

Summarizing active development signals

Generating navigable file listings without manual inspection

Building a foundation for automated code review or onboarding workflows

⚙️ Design Principles
Modularity — Clear boundaries between tools and agents

Extensibility — Agents can be extended with additional capabilities

Separation of Concerns — UI, orchestration, and data retrieval remain decoupled

Security — Credentials managed via environment variables only

🔐 Security Considerations
Secrets (API keys, tokens) must be provided via environment variables

.env is excluded from the repository

No credentials should exist in commit history

📈 Future Enhancements
Add model-based summarization of code content

Include support for downloading structured documentation outputs

Implement caching layer for repeated agent calls

Add user authentication and personalized workflows

Integrate CI/CD for automated analysis pipelines# Crew-AI-Crash-course

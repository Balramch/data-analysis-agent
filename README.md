# 🤖 Data Analysis Agent

### An AI-Powered Autonomous Data Analysis System Built with Deep Agents, LangChain, and Python
**Data Analysis Agent** is a hands-on Agentic AI engineering project that explores how AI agents can independently inspect datasets, perform exploratory data analysis (EDA), identify data quality issues, calculate business metrics, generate visualizations, and produce actionable analytical reports.

The project uses Deep Agents, LangChain, Groq LLMs, Python, Pandas, and Matplotlib to build an intelligent data analysis workflow with reusable skills, specialized subagents, and a dedicated workspace.

This repository is being developed incrementally, with a focus on understanding agent architecture, tool execution, context engineering, skills, and practical AI-powered data analysis.

---

## 🎯 Project Objectives

The goal is to build an intelligent data analysis system that can:

- Analyze CSV datasets using natural language instructions.
- Automatically inspect dataset structure and data types.
- Perform exploratory data analysis (EDA).
- Identify missing values, duplicate records, and data quality issues.
- Calculate sales metrics and business KPIs.
- Identify top-performing products and revenue trends.
- Delegate visualization tasks to specialized agents.
- Generate business insights and recommendations.
- Produce structured Markdown reports.
- Use reusable AI agent skills for consistent analysis.

---

## 🏗️ Architecture

The current implementation follows a Deep Agent architecture with a primary analysis agent, a specialized visualization subagent, reusable skills, and a local workspace.

```mermaid
flowchart TD
    A["User"] --> B["Sales Analysis Application"]
    B --> C["Deep Agent"]

    C --> D["Groq LLM"]
    C --> E["Todo Middleware"]
    C --> F["Pandas Analysis Skill"]
    C --> G["Local Workspace Backend"]

    G --> H["sales.csv"]

    C --> I["Visualization Subagent"]
    I --> J["Python + Matplotlib"]

    J --> K["Charts / PNG"]

    C --> L["Analysis Report Generator"]
    L --> M["analysis_report.md"]

    K --> N["Workspace Reports"]
    M --> N
```

### Architecture Components

| Component | Responsibility |
|---|---|
| User Interface | Accepts analysis requests through the application |
| Deep Agent | Coordinates the analysis workflow |
| Groq LLM | Provides language-model reasoning and tool-calling capabilities |
| Todo Middleware | Helps organize complex analysis tasks |
| Pandas Analysis Skill | Provides reusable data-analysis instructions |
| LocalShellBackend | Provides the agent's local workspace backend |
| Visualization Subagent | Handles specialized chart generation |
| Pandas | Performs data processing and analysis |
| Matplotlib | Generates data visualizations |
| Report Generator | Produces Markdown-based analytical reports |

---

## 🧠 Current Capabilities

### 1. Dataset Inspection

- Load and inspect CSV datasets.
- Identify dataset dimensions.
- Inspect column names and data types.
- Generate descriptive statistics.

### 2. Data Quality Analysis

- Detect missing values.
- Identify duplicate records.
- Detect invalid values.
- Identify inconsistent data types.
- Investigate potential outliers.

### 3. Sales Analysis

- Calculate total revenue.
- Calculate total units sold.
- Identify top-selling products.
- Calculate revenue by product.
- Analyze monthly revenue trends.
- Compare product performance.

### 4. Data Visualization

The visualization subagent uses Matplotlib to generate:

- Revenue trend charts.
- Top-selling product charts.
- Product performance charts.

All generated charts are intended to be saved as PNG files in the reports directory.

### 5. Business Intelligence

The agent is instructed to generate:

- Business insights.
- Key performance indicators (KPIs).
- Data-driven recommendations.
- Analysis methodology.
- Identified assumptions and limitations.

### 6. Automated Reporting

The agent generates a structured Markdown report containing:

- Dataset overview.
- Data quality findings.
- Sales performance.
- Key business metrics.
- Visualizations.
- Business insights.
- Recommendations.
- Limitations.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Deep Agents | Agent orchestration and execution |
| LangChain | Agent framework and integrations |
| Groq | LLM inference provider |
| GPT-OSS-120B | Language model used by the current implementation |
| Pandas | Data analysis and processing |
| Matplotlib | Data visualization |
| python-dotenv | Environment configuration |
| LangSmith | LLM observability and tracing |
| uv | Python dependency and environment management |

---

## 📁 Project Structure

```text
data-analysis-agent/
│
├── .vscode/
│
├── skills/
│   └── pandas-pattern/
│       └── SKILL.md
│
├── workspace/
│   ├── sales.csv
│   ├── reports/
│   │   ├── analysis_report.md
│   │   └── analysis_report.txt
│   │
│   └── skills/
│
├── .gitignore
├── .python-version
├── main.py
├── sale-analyzer.py
├── pyproject.toml
├── requirements.txt
├── uv.lock
└── README.md
```

### Directory Explanation

**`skills/`**

Contains reusable agent skills that define how the agent should perform specific data-analysis tasks.

**`skills/pandas-pattern/SKILL.md`**

Defines instructions for dataset inspection, data quality analysis, sales calculations, visualization, and reporting.

**`workspace/`**

Contains the datasets and working files available to the agent.

**`workspace/reports/`**

Stores generated Markdown reports and visualizations.

**`sale-analyzer.py`**

The current main application entry point. Initializes the LLM, backend, skills, visualization subagent, and Deep Agent.

**`main.py`**

Reserved for future application entry-point integration.

**`pyproject.toml`**

Defines project metadata, Python requirements, and dependencies.

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.14 or later.
- [uv](https://docs.astral.sh/uv/).
- A Groq API key.
- Basic knowledge of Python and data analysis.

### 1. Clone the Repository

```bash
git clone https://github.com/Balramch/data-analysis-agent.git

cd data-analysis-agent
```

### 2. Install Dependencies

Using uv:

```bash
uv sync
```

Alternatively, using pip:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```bash
touch .env
```

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit your `.env` file or expose API credentials in source code.

### 4. Add Your Dataset

Place your sales dataset inside the workspace:

```text
workspace/
└── sales.csv
```

The current application expects the dataset to be named `sales.csv`.

### 5. Run the Agent

```bash
uv run python sale-analyzer.py
```

The agent will:

1. Initialize the Groq language model.
2. Initialize the local workspace backend.
3. Load the available pandas analysis skill.
4. Create the Deep Agent.
5. Inspect the sales dataset.
6. Perform the requested analysis.
7. Delegate visualization to the visualization subagent.
8. Generate the analytical report.

### 6. View Generated Reports

After execution, check:

```text
workspace/
└── reports/
    ├── analysis_report.md
    └── analysis_report.txt
```

The actual chart filenames depend on the visualization tasks completed by the agent.

---

## 🔐 Security Considerations

The project uses a local workspace backend to organize agent file operations.

Current design considerations:

- Keep analysis datasets inside the designated workspace.
- Do not expose API keys or credentials.
- Avoid processing confidential datasets without appropriate access controls.
- Validate generated analytical results.
- Preserve original datasets.
- Review agent-generated files before using them in business decisions.

**Note:** The local workspace backend is not, by itself, a complete operating-system security sandbox. Production deployment will require additional execution isolation, filesystem permissions, resource limits, and security controls.

---

## 🚧 Development Roadmap

This project is being developed incrementally.

### Phase 1 — Foundation

- [x] Initialize Python project using uv.
- [x] Integrate Groq LLM.
- [x] Initialize Deep Agent.
- [x] Configure local workspace backend.
- [x] Create reusable pandas analysis skill.
- [x] Implement sales analysis workflow.
- [x] Configure visualization subagent.
- [x] Implement Markdown report generation.

### Phase 2 — Advanced Agent Architecture

- [ ] Introduce LangGraph-based workflow orchestration.
- [ ] Implement dedicated data-cleaning agents.
- [ ] Implement specialized EDA agents.
- [ ] Introduce structured outputs.
- [ ] Implement human-in-the-loop approval.
- [ ] Add error handling and retry mechanisms.
- [ ] Improve agent state and execution management.

### Phase 3 — Advanced Data Intelligence

- [ ] Support Excel, JSON, and Parquet datasets.
- [ ] Add SQL database connectivity.
- [ ] Implement automated data profiling.
- [ ] Introduce statistical analysis.
- [ ] Add advanced visualization capabilities.
- [ ] Implement multi-dataset analysis.
- [ ] Introduce historical analysis and trend comparisons.

### Phase 4 — Production Engineering

- [ ] Add automated testing with pytest.
- [ ] Implement execution sandboxing.
- [ ] Add observability and execution tracing.
- [ ] Implement structured logging.
- [ ] Add configuration management.
- [ ] Introduce RAG for analytical knowledge.
- [ ] Build an API layer.
- [ ] Develop a user interface.
- [ ] Containerize the application.
- [ ] Implement deployment and CI/CD pipelines.

---

## 📚 Learning Focus

This repository is also a practical learning environment for Agentic AI engineering.

Key concepts explored:

- LLM-powered agents.
- Agent orchestration.
- Deep Agent architecture.
- LangChain integrations.
- Agent skills and context engineering.
- Specialized subagents.
- Tool execution and delegation.
- Workspace and backend management.
- Exploratory Data Analysis.
- Automated reporting.
- LLM observability.

---

## 🤝 Contributions

Contributions, suggestions, and discussions are welcome.

If you have ideas for improving agent orchestration, data analysis workflows, visualization, or production architecture, feel free to open an issue or submit a pull request.

---

## 👨‍💻 Author

**Balram Chaudhary**

Senior Cloud & Platform Engineer | SRE | DevSecOps | Agentic AI | Bug Bounty

Interested in building intelligent automation systems, AI-powered developer tools, cloud-native platforms, and production-grade AI agents.

- GitHub: [@Balramch](https://github.com/Balramch)

---

## 📄 License

This project is intended to be released under the MIT License. Add a `LICENSE` file to the repository to make that licensing explicit.

---

**Building intelligent data analysis workflows, one agent at a time. 🚀**

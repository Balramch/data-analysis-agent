
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents.middleware import TodoListMiddleware

from deepagents import create_deep_agent
from deepagents.backends import LocalShellBackend


# =====================================================
# 1. ENVIRONMENT CONFIGURATION
# =====================================================

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise EnvironmentError(
        "GROQ_API_KEY is missing from .env"
    )


# =====================================================
# 2. PROJECT DIRECTORIES
# =====================================================

WORKSPACE = BASE_DIR / "workspace"
SKILLS_DIR = BASE_DIR / "skills"

REPORTS_DIR = WORKSPACE / "reports"
BACKEND_SKILLS_DIR = WORKSPACE / "skills"

WORKSPACE.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)
BACKEND_SKILLS_DIR.mkdir(parents=True, exist_ok=True)

if not SKILLS_DIR.is_dir():
    raise FileNotFoundError(
        f"Skills directory not found: {SKILLS_DIR}"
    )


# =====================================================
# 3. INITIALIZE LOCAL BACKEND
# =====================================================

backend = LocalShellBackend(
    root_dir=str(WORKSPACE),
    virtual_mode=True,
    timeout=60,
    inherit_env=False,
)


# =====================================================
# 4. UPLOAD SKILLS TO BACKEND
# =====================================================

skill_files = []

for path in sorted(SKILLS_DIR.rglob("*")):

    if not path.is_file():
        continue

    relative_path = path.relative_to(SKILLS_DIR)

    backend_path = (
        f"/skills/{relative_path.as_posix()}"
    )

    skill_files.append(
        (backend_path, path.read_bytes())
    )

if not skill_files:
    raise RuntimeError(
        f"No skill files found inside {SKILLS_DIR}"
    )

upload_results = backend.upload_files(skill_files)

print(f"Uploaded {len(skill_files)} skill file(s).")


# =====================================================
# 5. INITIALIZE GROQ MODEL
# =====================================================

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    max_retries=2,
    api_key=GROQ_API_KEY,
)


# =====================================================
# 6. DEFINE VISUALIZER SUBAGENT
# =====================================================

visualizer = {
    "name": "visualizer",

    "description": (
        "Specialized data visualization agent. "
        "Creates charts and visualizations from "
        "datasets using Python and matplotlib."
    ),

    "system_prompt": """
    You are a professional Data Visualization Specialist.

    Responsibilities:

    1. Inspect the available dataset.
    2. Use Python and pandas for data preparation.
    3. Generate meaningful business charts.
    4. Use matplotlib for visualization.
    5. Save all charts as PNG files.

    Requirements:

    - Never fabricate data.
    - Use actual dataset values.
    - Include meaningful chart titles.
    - Label axes properly.
    - Use readable legends where applicable.
    - Save visualizations inside /reports/.
    - Do not modify the original dataset.

    Return the names of generated chart files.
    """,

    "model": llm,
}


# =====================================================
# 7. SYSTEM PROMPT
# =====================================================

SYSTEM_PROMPT = """
You are an AI Data Analysis Agent.

Your responsibility is to analyze datasets and
generate accurate, actionable business insights.

CAPABILITIES:

1. Dataset inspection
2. Data cleaning
3. Missing value analysis
4. Duplicate detection
5. Exploratory Data Analysis
6. Sales and revenue calculations
7. Product performance analysis
8. Trend analysis
9. Data visualization
10. Business report generation

WORKFLOW:

1. Inspect the workspace.
2. Identify the available dataset.
3. Read the relevant data-analysis skill.
4. Create a task plan for complex analysis.
5. Analyze the dataset using Python and pandas.
6. Delegate visualization tasks to the visualizer.
7. Validate calculations and findings.
8. Generate the final Markdown report.

RULES:

- Work only with datasets in the workspace.
- Use actual data for all calculations.
- Never fabricate analytical results.
- Explain your methodology.
- Identify assumptions and limitations.
- Do not modify original datasets.
- Save all reports inside /reports/.
- Save all visualizations inside /reports/.
- Verify that generated files exist before reporting success.
"""


# =====================================================
# 8. CONFIGURE MIDDLEWARE
# =====================================================

middleware = [
    TodoListMiddleware(),
]


# =====================================================
# 9. CREATE DEEP AGENT
# =====================================================

agent = create_deep_agent(
    model=llm,

    backend=backend,

    skills=["/skills/"],

    subagents=[
        visualizer,
    ],

    middleware=middleware,

    system_prompt=SYSTEM_PROMPT,
)


# =====================================================
# 10. ANALYZE SALES DATA
# =====================================================

def analyze_sales():

    dataset = WORKSPACE / "sales.csv"

    report_path = (
        REPORTS_DIR / "analysis_report.md"
    )

    if not dataset.is_file():
        raise FileNotFoundError(
            f"Dataset not found: {dataset}"
        )

    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": """
                    Analyze the sales.csv dataset.

                    Follow the relevant data-analysis skill.

                    Perform the following analysis:

                    1. Inspect dataset dimensions.
                    2. Identify columns and data types.
                    3. Calculate missing values.
                    4. Detect duplicate records.
                    5. Calculate total revenue.
                    6. Identify top-selling products.
                    7. Analyze revenue trends.
                    8. Identify important business insights.
                    9. Delegate chart generation to the visualizer.
                    10. Validate all calculations.

                    Save the complete report as:

                    /reports/analysis_report.md

                    Save charts inside:

                    /reports/

                    Do not modify sales.csv.

                    Include methodology, findings,
                    limitations, and recommendations.
                    """
                }
            ]
        }
    )

    print(
        "\n========== DATA ANALYSIS REPORT ==========\n"
    )

    final_message = response["messages"][-1]

    print(final_message.content)

    if report_path.is_file():
        print(
            f"\nReport successfully generated: {report_path}"
        )
    else:
        print(
            "\nWARNING: The agent did not create "
            "the expected report file."
        )


# =====================================================
# 11. MAIN ENTRY POINT
# =====================================================

if __name__ == "__main__":
    analyze_sales()

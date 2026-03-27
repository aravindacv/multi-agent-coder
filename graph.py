from langgraph.graph import StateGraph, END
from typing import TypedDict
from agents.planner import run_planner
from agents.architect import run_architect
from agents.coder import run_coder, extract_file_names


# Define the state structure that flows between agents
class AgentState(TypedDict):
    user_request: str
    project_plan: str
    architecture: str
    generated_files: dict
    file_names: list
    status: str


# Node 1: Planner
def planner_node(state: AgentState) -> AgentState:
    print("🧠 Planner Agent is working...")
    plan = run_planner(state["user_request"])
    return {
        **state,
        "project_plan": plan,
        "status": "planned"
    }


# Node 2: Architect
def architect_node(state: AgentState) -> AgentState:
    print("🏗️ Architect Agent is working...")
    architecture = run_architect(state["project_plan"])
    file_names = extract_file_names(architecture)
    return {
        **state,
        "architecture": architecture,
        "file_names": file_names,
        "status": "architected"
    }


# Node 3: Coder
def coder_node(state: AgentState) -> AgentState:
    print("💻 Coder Agent is working...")
    generated_files = {}

    for file_name in state["file_names"]:
        print(f"   ✍️ Writing {file_name}...")
        code = run_coder(state["architecture"], file_name)
        generated_files[file_name] = code

    return {
        **state,
        "generated_files": generated_files,
        "status": "completed"
    }


# Build the LangGraph pipeline
def build_graph():
    graph = StateGraph(AgentState)

    # Add nodes
    graph.add_node("planner", planner_node)
    graph.add_node("architect", architect_node)
    graph.add_node("coder", coder_node)

    # Add edges (flow)
    graph.set_entry_point("planner")
    graph.add_edge("planner", "architect")
    graph.add_edge("architect", "coder")
    graph.add_edge("coder", END)

    return graph.compile()


def run_pipeline(user_request: str) -> AgentState:
    graph = build_graph()
    initial_state = AgentState(
        user_request=user_request,
        project_plan="",
        architecture="",
        generated_files={},
        file_names=[],
        status="starting"
    )
    result = graph.invoke(initial_state)
    return result
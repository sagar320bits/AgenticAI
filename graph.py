from agents import*
from langgraph.graph import StateGraph,END
from typing import TypedDict

class MyState(TypedDict):
    topic: str
    research: str
    formatted: str

def node_research(state):
    topic=state['topic']
    research=research_agent(topic)
    return {"topic":topic,"research":research}

def node_format(state):
    research=state['research']
    formatted=formatter_agent(research)
    return {"topic":state["topic"],"research":research,"formatted":formatted}

graph=StateGraph(MyState)
graph.add_node("research",node_research)
graph.add_node("format",node_format)
graph.add_edge("research","format")

graph.set_entry_point("research")
graph.add_edge("research","format")
graph.add_edge("format",END)
runnable=graph.compile()
from langgraph.graph import StateGraph
from typing import TypedDict

class AgentState(TypedDict):
    message:str

def greet_node(state:AgentState) -> AgentState:
    state['message'] = "Hello " + state['message'] + " your doing good to learn langgraph"
    return state

graph = StateGraph(AgentState)

graph.add_node("greeter",greet_node)

graph.set_entry_point("greeter")
graph.set_finish_point("greeter")

app = graph.compile()

result = app.invoke({"message":"nyaganya"})

print(result["message"])
from typing import TypedDict,List
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    name:str
    values:List[int]
    operation:str
    result:str


def calculate_node(state:AgentState) -> AgentState:
    if state["operation"] == "+":
        total = sum(state["values"])
        state["result"] = f"Hi {state['name']} your answer is {total}"
    else:
        a,b,c = state["values"]
        product = a * b * c
        state["result"] = f"Hi {state['name']} your answer is {product}"


    return state

graph = StateGraph(AgentState)
graph.add_node("calculator",calculate_node)

graph.set_entry_point("calculator")
graph.set_finish_point("calculator")

app = graph.compile()

answer = app.invoke({"name":"nyaganya","values":[2,2,2],"operation":"*","result":""})

print(answer["result"])
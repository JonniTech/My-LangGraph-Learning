from typing import TypedDict,List
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    values:List[int]
    name:str
    result:str

def process_values(state:AgentState) -> AgentState:
    """ This is a function handles multiple input values"""

    state['result'] = f"Hello {state['name']} you have total of {sum(state['values'])}"
    return state

graph = StateGraph(AgentState)

graph.add_node("processor",process_values)

graph.set_entry_point("processor")
graph.set_finish_point("processor")

app = graph.compile()

result = app.invoke({"values":[2,3,5],"name":"nyaganya","result":""})

print(result["result"])
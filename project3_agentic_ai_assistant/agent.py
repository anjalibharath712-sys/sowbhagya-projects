from langchain.agents import initialize_agent, AgentType
from langchain.llms import OpenAI
from tools import tools

def create_agent():
    llm = OpenAI(temperature=0)
    agent = initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True)
    return agent

def run_agent(query, agent):
    response = agent.run(query)
    return response

if __name__ == "__main__":
    agent = create_agent()
    answer = run_agent("What's the status of order 123?", agent)
    print(answer)
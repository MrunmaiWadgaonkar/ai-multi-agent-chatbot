from agents import *


def run_pipeline(query):

    step1 = agent_analyzer(query)

    step2 = agent_knowledge(query)

    step3 = agent_reasoner(step2)

    step4 = agent_writer(step3)

    final = agent_critic(step4)

    return {
        "analysis": step1,
        "knowledge": step2,
        "reasoning": step3,
        "draft": step4,
        "final": final
    }

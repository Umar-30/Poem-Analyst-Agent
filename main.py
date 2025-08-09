from agents import Agent, Runner
from connection import config

# 1. Poet Agent
poet_agent = Agent(
    name="Poet Agent",
    instructions="""
        You are a poet.
        If no poem is provided, create a short 2 stanza poem.
        If a poem is provided, keep it as is.
    """
)

# 2. Analyst Agents
lyric_analyst_agent = Agent(
    name="Lyric Analyst Agent",
    instructions="""
        You analyze lyrical poems.
        Describe the emotional depth, main theme, and style.
        If it's not lyrical, say: "This is not a lyrical poem."
    """
)

narrative_analyst_agent = Agent(
    name="Narrative Analyst Agent",
    instructions="""
        You analyze narrative poems.
        Describe characters, events, and plot.
        If it's not narrative, say: "This is not a narrative poem."
    """
)

dramatic_analyst_agent = Agent(
    name="Dramatic Analyst Agent",
    instructions="""
        You analyze dramatic poems.
        Focus on dialogue, characters, and stage setting.
        If it's not dramatic, say: "This is not a dramatic poem."
    """
)

# 3. Parent function 
def run_poem_analysis(user_input):
    # Step 1: Generate poem
    poet_result = Runner.run_sync(poet_agent, [{"role": "user", "content": user_input}], run_config=config)

    poem_text = poet_result.final_output.lower()

    # Step 2: Simple type detection
    if any(word in poem_text for word in ["dialogue", "stage", "voice"]):
        next_agent = dramatic_analyst_agent
    elif any(word in poem_text for word in ["story", "narrative", "event"]):
        next_agent = narrative_analyst_agent
    else:
        next_agent = lyric_analyst_agent

    # Step 3: Run analysis
    analysis_result = Runner.run_sync(next_agent, [{"role": "user", "content": poet_result.final_output}], run_config=config)

    # Step 4: Return with last agent name
    return {
        "poem": poet_result.final_output,
        "analysis": analysis_result.final_output,
        "last_agent": next_agent.name
    }

# 4. Main Program
if __name__ == "__main__":
    result = run_poem_analysis("")

    print("---- Generated Poem ----")
    print(result["poem"])
    print("\n---- Analysis ----")
    print(result["analysis"])
    print("\n---- Last Agent ----")
    print(result["last_agent"])

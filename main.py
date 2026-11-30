from agents.plot_agent import PlotAgent

agent = PlotAgent()

story = "A samurai fighting for revenge"

event = agent.propose(story)

print(event)

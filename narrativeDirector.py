class narrativeDirector:
    def __init__(self, agents):
        self.agents = agents

    def collect_proposals(self,story_state):
        proposals = []

        for agent in self.agents:
            proposals.append(agent.propose(story_state))
        return proposals


    def check_coherency(self, proposal):
        pass
    def refine_plot():
        pass
    def validate_event(self,)
    def progress_story():
        pass


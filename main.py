from agents.plot_agent import PlotAgent
from agents.character_agent import CharacterAgent
from agents.dialogue_agent import DialogueAgent
from story_state import StoryState
from narrative_director import NarrativeDirector

story = StoryState( premise = "A samurai seeking revenge")
agents = [PlotAgent()]
director = NarrativeDirector(story,agents)


director.progress_story()

print(story.events)

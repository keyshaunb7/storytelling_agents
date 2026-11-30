import ollama

class PlotAgent :

    def __init__(self):
        pass

    def propose (self, story_state):
        response = ollama.chat(
                model = "qwen3:4b",
                messages =[
                    {
                    "role" : "system",
                    "content" : "You are a plot agent. Generate the next event in the story"},
                    {
                        "role" : "user",
                        "content":str(story_state)                
                    }
                ]
        )

        return response.message.content
    def evaluate(self,proposal,story_state):
        pass






    
    def initialise_plot(self):
        pass
    def summarise_plot(self):
        pass
    def get_storyState(self):
        pass




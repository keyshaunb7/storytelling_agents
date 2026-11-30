class StoryState:

    def _init_(self,setting):
        self.setting = setting 
        self.characters =[]
        self.events = []
        self.current_scene =""
        self.narrative = ""
        self.version =0


    def add_character(self,character):
        self.characters.append(character)
        self.version +=1

    def add_event (self , event ):
        self.events.append(event)
        self.versiom +=1

    def update_scene (self, scene):
        self.current_scene = scene 
        self.version += 1

    

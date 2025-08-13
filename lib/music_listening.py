class MusicStore: 
    def __init__(self):
        self.store = {}
        
    def add(self, artist, track_name):
        if artist not in self.store.keys():
            self.store[artist] = [track_name]
        else:
            if track_name in self.store[artist]:
                raise Exception('This song already exists in the store')
            self.store[artist].append(track_name)
        
    
    def list_music(self):
        return self.store
    
    def get_artist(self, artist):
        return self.store.get(artist)
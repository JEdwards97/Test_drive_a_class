# {{PROBLEM}} Class Design Recipe

## 1. Describe the Problem

As a user
So that I can keep track of my music listening
I want to add tracks I've listened to and see a list of them.

## 2. Design the Class Interface

_Include the initializer, public properties, and public methods with all parameters, return values, and side-effects._

```python
# EXAMPLE

class MusicStore:
    # User-facing properties:
    #   name: string

    def __init__(self):
        # no input 
        # self.store = {}
        pass

    def add(self, artist, track_name):
        # Parameters:
        #   track_name: string representing the name of the track
        #   artist: string representing the name of the artist
        # Action:
        #   Store track_name and artist in the music store 
        # Side Effect:
        #  raise Exception if added name already exists in the store --> "This track already exists"
        pass

    def list_music(self):
        # Returns:
        #   A list of arist: song name 
        pass
        
     def get_artist(self, artist):
        # Returns:
        #   A list songs by artist
        pass
```

## 3. Create Examples as Tests

_Make a list of examples of how the class will behave in different situations._

``` python
# EXAMPLE

"""
Test if Music has somewhere to be stored. 

    exp = {} 

Test if music both artist and song name add to the dictionary 
    Test Returning Dictionary from init. following add 
        musicstore.add('Nickleback', 'Rockstar')
        assert music_store.store == exp {'Nickleback': ['Rockstar']} 
        musicstore.add('Nickleback', 'Rockstar')
        assert error_message = exp 'This song already exists in the store'

        exp: {'Nickleback': ['Rockstar']} 
        &&
        exp'This song already exists in the store'

Test if when requested a list of artist and song name are returned to the user (multiple)
    
   i ('Nickleback', 'Rockstar')
   i ('Nickleback', 'Photograph')
   i ('Nickleback', 'How you remind me')
   i ('Eminem', 'Lose yourself')
   i ('Eminem', 'Infinite')

   exp {'Nickleback': ['Rockstar' , 'Photograph'], 
        'Eminem': ['Lose yourself', 'Infinite']} etc 

Test if when searching by artist it retuns all songs by that artist

def test_if_searching_by_artist_it_returns_all_songs_by_artist(): 
    
    i. ('Nickleback', 'Rockstar')
    i. ('Nickleback', 'Photograph')
    i. ('Nickleback', 'How you remind me')
    i. ('Eminem', 'Lose yourself')
    i. ('Eminem', 'Infinite')

    exp ['Rockstar', 'Photograph', 'How you remind me']

```

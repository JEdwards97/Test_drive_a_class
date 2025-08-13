import pytest
from lib.music_listening import * 


def test_music_listening_init(): 
    music_store = MusicStore() 
    assert music_store.store == {} 

def test_music_listening_add(): 
    music_store = MusicStore() 
    music_store.add('Nickleback', 'Rockstar')
    assert music_store.store == {'Nickleback': ['Rockstar']}
    with pytest.raises(Exception) as e: 
        music_store.add('Nickleback', 'Rockstar')
    error_message = str(e.value)
    assert error_message == 'This song already exists in the store'

def test_music_listening_list_music(): 
    music_store = MusicStore() 
    music_store.add('Nickleback', 'Rockstar')
    music_store.add('Nickleback', 'Photograph')
    music_store.add('Nickleback', 'How you remind me')
    music_store.add('Eminem', 'Lose yourself')
    music_store.add('Eminem', 'Infinite')
    assert music_store.list_music() == {'Nickleback': ['Rockstar', 'Photograph', 'How you remind me'], 'Eminem': ['Lose yourself', 'Infinite']}

def test_if_searching_by_artist_it_returs_all_songs_by_artist():
    music_store = MusicStore() 
    music_store.add('Nickleback', 'Rockstar')
    music_store.add('Nickleback', 'Photograph')
    music_store.add('Nickleback', 'How you remind me')
    music_store.add('Eminem', 'Lose yourself')
    music_store.add('Eminem', 'Infinite')
    assert music_store.get_artist('Nickleback') == ['Rockstar', 'Photograph', 'How you remind me']
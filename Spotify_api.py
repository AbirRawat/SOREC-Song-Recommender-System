import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

client_id = "8bb70a4c06f145db95cddb345de2e1fd"
client_secret = "d401c95015df4d7883096086f789c97a"

# Creating instance/object
sp = spotipy.Spotify(client_credentials_manager=SpotifyClientCredentials(client_id=client_id, client_secret=client_secret))


def get_trackid_from_song(song_artist_dict):
    tracks_list = []
    for items in song_artist_dict.items():
        query = f"song: {items[0]} artist: {items[1]}"

        try:
            response_ = sp.search(q=query, type='track')
            track_id = response_['tracks']['items'][0]['id']
            tracks_list.append(track_id)
        except IndexError:
            print("Song not found. Please double-check the song name or try different search terms.")

    return tracks_list


# # finding out who is the artist of the song that the get_trackid_from_song() method provided
# dsongtrack = get_trackid_from_song('Happy', "pharrell williams")  # dsongtrack = siaADFBNV2190
# track11 = sp.track(dsongtrack)
# artist1 = track11['artists'][0]['name']
# # print("artist: ", artist1)
# print(track11["name"])


# # Metadata
# seed_artists = ["5eAWCfyUhZtHHtBdNk56l1"]
# seed_tracks = ["6lanRgr6wXibZr8KgzXxBl"]
# # multiple seed_track error: if more than 2 seed tracks, then you can't give seed_artists or seed_genre
# seed_genres = ["love", "happy", "joy"]

"""
Some example seed tracks:

12upObhJOLy2imb3xcWSL1 : Thandi Hawa Ye Chandni Suhani
6ljbkNIzfmFrGyYUTUAleN : Remember the Name
2DlHlPMa4M17kufBvI2lEN : Chop Soey
6lanRgr6wXibZr8KgzXxBl : A Thousand Years
6rrKbzJGGDlSZgLphopS49 : Unstoppable
0L7lTy1aRn1TYYCTazcO5j : Run for your life
"""


def get_sp_recommendations(seed_tracks, seed_genres="", seed_artists="", limit=10):
    # Spotify only allows a max of 5 seed values in total
    seed_tracks = seed_tracks[:5]  # Limit to 5 tracks

    try:
        response1 = sp.recommendations(
            seed_tracks=seed_tracks,
            seed_artists=seed_artists,
            seed_genres=seed_genres,
            limit=limit
        )
        return response1

    except Exception as e:
        print(f"Spotify API error: {e}")
        return {"tracks": []}  # Return empty response to avoid Streamlit crash


def get_songs_artists_from_response(response):
    song_artist = {}
    # Get the songs' and artists' names from the results
    for track in response['tracks']:
        artist = track['artists'][0]['name']
        song = track['name']
        preview_links = track["preview_url"]
        song_artist.update({song: {
            "artist": artist,
            "preview_url": preview_links
        }
        })
    return song_artist

#     response = get_sp_recommendations(["12upObhJOLy2imb3xcWSL1"])

# if __name__ == "__main__":
#     print(response)
#
#     song_artist = get_songs_artists_from_response(response)
    # for i, j in song_artist.items():
    #     if j.get("preview_url"):
    #         print(i, '-', j.get("preview_url"))

import re
# Song list separator from the response
def get_songs_artist(response):
    names = {}
    lines = response.split("\n")
    i = 1

    for each_string in lines:

        if each_string != "" and ("english songs" not in each_string.lower() and "hindi songs" not in each_string.lower()):

            upd1 = re.sub(r"^\d+.", "", each_string)  # removing the numbering at the start, eg: "1."//

            # ['"Song" - "Artist"']   --->   ['Song ', ' Artist']   --->  song, artist = 'Song', 'Artist'
            song, artist = upd1.split("-")[0].strip(" '\""), upd1.split("-")[1].strip(" '\"")  # \"  to remove " ' & spaces

            names[i] = [song, artist]

            i += 1

    return names

def get_genre_from_song(song_name):
    pass

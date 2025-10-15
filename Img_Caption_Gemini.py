import google.generativeai as genai
import os
import Methods
import Spotify_api

genai.configure(api_key="AIzaSyCG02mZ1O4sRaDB1NI5Q7OwDZ8Ml18mVXw")


def upload_img(image_str):
    img = genai.upload_file(image_str)
    img_obj = genai.get_file(img.name)
    return img_obj


def recommend(img_obj, opp=False, year="2024"):
    model = genai.GenerativeModel("gemini-1.5-flash")

    response = model.generate_content(
        [img_obj, "\n\n", "Describe the image in a few lines"]
    )
    print(response.text)

    text = f" around the time of {year}" if len(year) > 0 else ""

    if opp:
        recommendations = model.generate_content(
            f"Based on the mood and vibe of the following sentence, suggest 5 kpop songs{text} that are thematically similar and/or would still create a harmonious and engaging combination\n {response}"
            f"\n\n Give the song list strictly in this format and no extra details: \"1. Song name - Singer name\"")
    else:
        recommendations = model.generate_content(
            f"Recommand 5 kpop songs that best match the mood of the given sentence\n {response}"
            f"\n\n Give the song list strictly in this format and no extra details: \"1. Song name - Singer name\"")

    print("\n\n", recommendations.text)

    song_artist_names = Methods.get_songs_artist(recommendations.text)

    return song_artist_names  # return dictionary of song:artist


if __name__ == "__main__":
    img1 = upload_img("image.png")
    gemini_song_list = recommend(img1)
        # song_tracks = Spotify_api.get_trackid_from_song(gemini_song_list)
        #
        # sp_response = Spotify_api.get_sp_recommendations(song_tracks)
        #
        # final_songs_list = Spotify_api.get_songs_artists_from_response(sp_response)

        # for i, j in final_songs_list.items():
        #     print(i, "--------", j)

import streamlit as st
from PIL import Image
import tempfile

# Your backend methods
import google.generativeai as genai
import Methods
import Spotify_api

genai.configure(api_key="AIzaSyCG02mZ1O4sRaDB1NI5Q7OwDZ8Ml18mVXw")


def upload_img(image_path):
    img = genai.upload_file(image_path)
    img_obj = genai.get_file(img.name)
    return img_obj


def recommend(img_obj, opp=False, year="2024"):
    model = genai.GenerativeModel("gemini-1.5-flash")

    response = model.generate_content(
        [img_obj, "\n\n", "Describe the image in a few lines"]
    )

    text = f" around the time of {year}" if len(year) > 0 else ""

    if opp:
        recommendations = model.generate_content(
            f"Based on the mood and vibe of the following sentence, suggest 5 songs{text} that are thematically different but would still create a harmonious and engaging combination\n {response}"
            f"\n\n Give the song list strictly in this format and no extra details: \"1. Song name - Singer name\"")
    else:
        recommendations = model.generate_content(
            f"Recommend 5 songs that best match the mood of the given sentence\n {response}"
            f"\n\n Give the song list strictly in this format and no extra details: \"1. Song name - Singer name\"")

    song_artist_names = Methods.get_songs_artist(recommendations.text)
    return song_artist_names


# --- Streamlit UI ---
st.set_page_config(page_title="AI Song Recommender", layout="centered")
st.title("🎵 Upload an Image for Song Recommendations")

uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
        image_path = tmp.name
        image.save(image_path)

        with st.spinner("Generating recommendations..."):
            try:
                # Gemini process
                img_obj = upload_img(image_path)
                gemini_song_list = recommend(img_obj)

                # Spotify process
                track_ids = Spotify_api.get_trackid_from_song(gemini_song_list)
                sp_response = Spotify_api.get_sp_recommendations(track_ids)
                final_songs = Spotify_api.get_songs_artists_from_response(sp_response)

                # Display results
                st.subheader("🎧 Recommended Songs with Spotify:")
                for idx, (song, artist) in enumerate(final_songs.items(), 1):
                    song_link = Spotify_api.get_spotify_link(song, artist)  # optional method if available
                    if song_link:
                        st.markdown(f"**{idx}. [{song} – {artist}]({song_link})**")
                    else:
                        st.markdown(f"**{idx}. {song}** – *{artist}*")

            except Exception as e:
                st.error(f"Oops! Something went wrong: {e}")

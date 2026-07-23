from bs4 import BeautifulSoup
import requests
import spotipy
from spotipy.oauth2 import SpotifyOAuth, SpotifyClientCredentials

date = input("Which year do you want to go to in the format YYYY-MM-DD:")
response = requests.get(f"https://www.billboard.com/charts/hot-100/{date}/")
webpage = response.text

soup = BeautifulSoup(webpage, "html.parser")

top_100 = soup.select(selector="li h3")

song_list = []

for songs in top_100:
    song = songs.getText()
    cleaned_song = ''.join(char for char in song if char not in ('\n', '\t'))

    song_list.append(song)

print(song_list)

USER_ID = "88tl10kb3fbdx0wk6h3nautid"
CLIENT_ID = "41f4bff99aa94feab8d7a55146bcce99"
CLIENT_SECRET = "dda3db831604411fb7ec070fb34b574a"
SCOPE = "playlist-modify-private"
ENDPOINT = "https://api.spotify.com/v1/users/88tl10kb3fbdx0wk6h3nautid/playlists"
OAUTH_AUTHORIZE_URL = 'https://accounts.spotify.com/authorize'
OAUTH_TOKEN_URL = 'https://accounts.spotify.com/api/token'

parameter = {
    "user": USER_ID,
    "name": "August Playlist",
    "description": "Throw back to 2016 hits, the year that music was just too good.",

}

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    scope="playlist-modify-private",
    redirect_uri="http://localhost:8888/callback",
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    show_dialog=True,
    cache_path="token.txt")

)
playlist = sp.user_playlist_create(user=USER_ID, name="Fresh off the boat ", public=False)

play_id = playlist["id"]

song_uris = []
year = date.split("-")[0]
for song in song_list:
    result = sp.search(q=f"track:{song} year:{year}", type="track")
    print(result)
    try:
        uri = result["tracks"]["items"][0]["uri"]
        song_uris.append(uri)


    except IndexError:
        print(f"{song} doesn't exist in Spotify. Skipped.")

sp.playlist_add_items(playlist_id=play_id, items=song_uris, position=None)

from pyscript import display
from js import document

players = [
    "Ayson, K.",
    "Basilio, B.",
    "Basilio, S.",
    "Becker, Y.",
    "Buñag, E.",
    "Capati, M.",
    "Castro, S.",
    "Chua, J.",
    "Crisostomo, A.",
    "David, V.",
    "Dizon, S.",
    "Dumandan, M.",
    "Ferrer, S.",
    "Galang, J.",
    "Garcia, A.",
    "Gorospe, K.",
    "Joson, M.",
    "Manaloto, A.",
    "Marcelo, C.",
    "Muyrong, A.",
    "Pangilinan, E.",
    "Panlaqui, M.",
    "Pare, A.",
    "Ponio, M.",
    "Sunga, Q.",
    "Sze, D.",
    "Wijangco, P.",
    "Yabut, T."
]

def Players(event):
    player_list = document.getElementById("playerlist")
    
    document.getElementById("playerlist").innerHTML = ""

    for player in players:
        li = document.createElement("li")
        li.innerText = player
        document.getElementById("playerlist").appendChild(li)
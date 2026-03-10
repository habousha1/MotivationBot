from flask import Flask, render_template, request

app = Flask(__name__)

# Dictionnaire de mots-clés et réponses motivantes
RESPONSES = {
    # Fatigue & Épuisement
    "fatigué": "Prends une petite pause puis continue, tu peux y arriver !",
    "fatigue": "Il est important de se reposer. Prends quelques minutes pour toi, ferme les yeux.",
    "épuisé": "C'est le signe qu'il faut recharger les batteries. Un bon sommeil est ta meilleure arme !",
    "flemme": "Je comprends, c'est dur de s'y mettre. Essaie la méthode Pomodoro : juste 15 minutes, et vois si tu veux continuer.",
    "pas envie": "Commence par le plus petit pas possible. Juste ouvrir ton cahier. Le reste suivra.",
    
    # Stress & Anxiété
    "stressé": "Respire profondément, tu fais de ton mieux. Le stress ne fait qu'anticiper la douleur.",
    "stresse": "Ne t'inquiète pas trop, prends les choses une par une. Tu as le temps.",
    "stress": "Concentre-toi sur ta respiration. Tout va bien se passer.",
    "peur": "La peur est normale. Affronte-la un petit pas à la fois, le pire n'arrive presque jamais.",
    "panique": "Stop. Respire. Baisse les épaules. Quoi qu'il arrive, tu vas gérer. Tu as déjà survécu à 100% de tes mauvais jours.",
    "sous l'eau": "Découpe ton travail en petites tâches. Ne regarde pas la montagne, regarde juste la prochaine marche.",
    
    # Démotivation & Doutes
    "abandonner": "N'abandonne pas maintenant, tu as déjà parcouru beaucoup de chemin ! Fais une pause, pas un arrêt.",
    "nul": "Tu n'es pas nul(le), comprendre prend du temps. Chaque difficulté est une opportunité d'apprendre.",
    "nulle": "Tu n'es pas nulle, tu es juste en train d'apprendre. Sois indulgente avec toi-même.",
    "dur": "C'est difficile, mais c'est comme ça qu'on progresse. La difficulté muscle ton cerveau, courage !",
    "triste": "C'est normal d'avoir des moments difficiles. Fais quelque chose que tu aimes ce soir pour te changer les idées.",
    "bloqué": "Prends l'air pendant 10 minutes, bois un verre d'eau. La solution viendra quand tu relâcheras la pression."
}

def get_bot_response(user_message):
    message_lower = user_message.lower()
    for keyword, response in RESPONSES.items():
        if keyword in message_lower:
            return response
    return "Je suis là pour t'écouter. Si tu te sens débordé(e), rappelle-toi que l'important c'est d'avancer à ton rythme. Tu es capable de grandes choses !"

@app.route("/", methods=["GET", "POST"])
def index():
    user_message = None
    bot_response = None
    if request.method == "POST":
        user_message = request.form.get("message", "").strip()
        if user_message:
            bot_response = get_bot_response(user_message)
    return render_template("index.html", user_message=user_message, bot_response=bot_response)

# Configuration par défaut exigée par PythonAnywhere
if __name__ == "__main__":
    app.run(debug=True)

"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os
from pathlib import Path

app = FastAPI(title="Mergington High School API",
              description="API for viewing and signing up for extracurricular activities")

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# In-memory activity database
activities = {
   "Clube de Xadrez": {
      "description": "Aprenda estratégias e participe de torneios de xadrez",
      "schedule": "Sextas, 15h30 - 17h",
      "max_participants": 12,
      "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
   },
   "Aula de Programação": {
      "description": "Aprenda fundamentos de programação e desenvolva projetos de software",
      "schedule": "Terças e quintas, 15h30 - 16h30",
      "max_participants": 20,
      "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
   },
   "Educação Física": {
      "description": "Educação física e atividades esportivas",
      "schedule": "Segundas, quartas e sextas, 14h - 15h",
      "max_participants": 30,
      "participants": ["john@mergington.edu", "olivia@mergington.edu"]
   },
   "Voleibol Escolar": {
      "description": "Treine em equipe e participe de jogos amistosos de voleibol",
      "schedule": "Segundas e quartas, 16h - 17h30",
      "max_participants": 18,
      "participants": ["lucas@mergington.edu"]
   },
   "Corrida de Rua": {
      "description": "Melhore seu condicionamento físico com treinos de corrida e resistência",
      "schedule": "Terças e quintas, 17h - 18h30",
      "max_participants": 25,
      "participants": ["isabela@mergington.edu"]
   },
   "Teatro Juvenil": {
      "description": "Aprenda atuação, expressão corporal e participe de apresentações teatrais",
      "schedule": "Quartas e sextas, 16h - 17h30",
      "max_participants": 20,
      "participants": ["mariana@mergington.edu"]
   },
   "Oficina de Música": {
      "description": "Toque instrumentos, cante e desenvolva habilidades musicais coletivas",
      "schedule": "Segundas e quintas, 16h - 17h30",
      "max_participants": 20,
      "participants": ["gabriel@mergington.edu"]
   },
   "Clube de Ciências": {
      "description": "Explorar projetos científicos, experimentos e feiras de ciências",
      "schedule": "Terças e sextas, 15h30 - 17h",
      "max_participants": 20,
      "participants": ["ana@mergington.edu"]
   },
   "Clube de Leitura": {
      "description": "Discuta livros, autores e desenvolva pensamento crítico em grupo",
      "schedule": "Quintas, 15h30 - 17h",
      "max_participants": 20,
      "participants": ["beatriz@mergington.edu"]
   }
}


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    return activities


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):    
    """Sign up a student for an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Atividade não encontrada")

    # Get the specific activity
    activity = activities[activity_name]

    # Prevent duplicate signups
    if email in activity["participants"]:
        raise HTTPException(status_code=400,
                            detail="Estudante já inscrito nesta atividade")

    # Add student
    activity["participants"].append(email)
    return {"message": f"{email} inscrito(a) em {activity_name} com sucesso"}

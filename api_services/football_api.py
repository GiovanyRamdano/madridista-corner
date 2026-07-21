import os
import requests

class FootballAPI:
    def __init__(self):
        self.api_key = os.getenv("FOOTBALL_API_KEY")
        self.base_url = "https://v3.football.api-sports.io"
        self.headers = {
            'x-rapidapi-key': self.api_key,
            'x-rapidapi-host': 'v3.football.api-sports.io'
        }
        self.real_madrid_id = 541  # ID Real Madrid di API-Football

    def get_schedules(self):
        # Jika belum ada API key, pakai data contoh dulu agar tidak error
        if not self.api_key:
            return [{"event_date": "2026-07-20T21:00:00+02:00", "home": "Real Madrid", "away": "Barcelona", "venue": "Santiago Bernabéu"}]
        
        url = f"{self.base_url}/fixtures?team={self.real_madrid_id}&next=5"
        response = requests.get(url, headers=self.headers)
        return response.json().get('response', [])

    def get_standings(self):
        if not self.api_key:
            return [{"rank": 1, "team": "Real Madrid", "points": 85}]
            
        url = f"{self.base_url}/standings?league=140&season=2026"
        response = requests.get(url, headers=self.headers)
        return response.json().get('response', [])

    def get_squad(self):
        if not self.api_key:
            return [{"name": "Vini Jr", "position": "Attacker"}]
            
        url = f"{self.base_url}/players/squads?team={self.real_madrid_id}"
        response = requests.get(url, headers=self.headers)
        return response.json().get('response', [])
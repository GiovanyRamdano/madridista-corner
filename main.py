import requests
from flask import Flask, render_template
from dotenv import load_dotenv
from api_services.football_api import FootballAPI
from datetime import datetime, timedelta

# Membaca file konfigurasi .env
load_dotenv()

app = Flask(__name__)
football_service = FootballAPI()

# DATA SKUAD LENGKAP DENGAN STATISTIK TOTAL (ALL-TIME DI REAL MADRID)
SQUAD_DATA = [
    # GOALKEEPERS
    {
        'name': 'Thibaut Courtois', 'position': 'Goalkeeper', 'nationality': 'Belgium', 'shirtNumber': 'tc', 'dateOfBirth': '1992-05-11',
        'contract': {'duration': '2028-06-30', 'fee': '€35M (From Chelsea)'},
        'stats': {'match': 240, 'conceded': 212, 'cleansheet': 98, 'save': 685}
    },
    {
        'name': 'Andriy Lunin', 'position': 'Goalkeeper', 'nationality': 'Ukraine', 'shirtNumber': 13, 'dateOfBirth': '1999-02-11',
        'contract': {'duration': '2030-06-30', 'fee': '€8.5M (From Zorya)'},
        'stats': {'match': 54, 'conceded': 51, 'cleansheet': 18, 'save': 156}
    },
    
    # DEFENDERS
    {
        'name': 'Éder Militão', 'position': 'Defence', 'nationality': 'Brazil', 'shirtNumber': 3, 'dateOfBirth': '1998-01-18',
        'contract': {'duration': '2028-06-30', 'fee': '€50M (From Porto)'},
        'stats': {'match': 165, 'goal': 11, 'assist': 5, 'yellow': 28, 'red': 1}
    },
    {
        'name': 'Trent Alexander-Arnold', 'position': 'Defence', 'nationality': 'England', 'shirtNumber': 12, 'dateOfBirth': '1998-10-07',
        'contract': {'duration': '2031-06-30', 'fee': 'Free Transfer (From Liverpool)'},
        'stats': {'match': 35, 'goal': 0, 'assist': 6, 'yellow': 3, 'red': 0}
    },
    {
        'name': 'Raúl Asencio', 'position': 'Defence', 'nationality': 'Spain', 'shirtNumber': 17, 'dateOfBirth': '2003-02-13',
        'contract': {'duration': '2028-06-30', 'fee': 'Academy (Castilla)'},
        'stats': {'match': 15, 'goal': 0, 'assist': 1, 'yellow': 2, 'red': 0}
    },
    {
        'name': 'Álvaro Carreras', 'position': 'Defence', 'nationality': 'Spain', 'shirtNumber': 18, 'dateOfBirth': '2003-03-23',
        'contract': {'duration': '2031-06-30', 'fee': '€20M (From Benfica)'},
        'stats': {'match': 38, 'goal': 1, 'assist': 4, 'yellow': 5, 'red': 0}
    },
    {
        'name': 'Antonio Rüdiger', 'position': 'Defence', 'nationality': 'Germany', 'shirtNumber': 22, 'dateOfBirth': '1993-03-03',
        'contract': {'duration': '2027-06-30', 'fee': 'Free Transfer (From Chelsea)'},
        'stats': {'match': 110, 'goal': 6, 'assist': 2, 'yellow': 15, 'red': 0}
    },
    {
        'name': 'Ferland Mendy', 'position': 'Defence', 'nationality': 'France', 'shirtNumber': 23, 'dateOfBirth': '1995-06-08',
        'contract': {'duration': '2027-06-30', 'fee': '€48M (From Lyon)'},
        'stats': {'match': 180, 'goal': 6, 'assist': 10, 'yellow': 22, 'red': 0}
    },
    {
        'name': 'Dean Huijsen', 'position': 'Defence', 'nationality': 'Spain', 'shirtNumber': 24, 'dateOfBirth': '2005-04-14',
        'contract': {'duration': '2031-06-30', 'fee': '€25M (From Bournemouth)'},
        'stats': {'match': 28, 'goal': 2, 'assist': 1, 'yellow': 4, 'red': 1}
    },
    {
        'name': 'Denzel Dumfries', 'position': 'Defence', 'nationality': 'Netherlands', 'shirtNumber': 'dd', 'dateOfBirth': '1996-04-18',
        'contract': {'duration': '2029-06-30', 'fee': '€18M (From Inter)'},
        'stats': {'match': 32, 'goal': 2, 'assist': 5, 'yellow': 4, 'red': 0}
    },
    {
        'name': 'Ibrahima Konaté', 'position': 'Defence', 'nationality': 'France', 'shirtNumber': 'mk', 'dateOfBirth': '1999-05-25',
        'contract': {'duration': '2031-06-30', 'fee': '€45M (From Liverpool)'},
        'stats': {'match': 34, 'goal': 3, 'assist': 0, 'yellow': 6, 'red': 0}
    },
    {
        'name': 'Marc Cucurella', 'position': 'Defence', 'nationality': 'Spain', 'shirtNumber': 'mc', 'dateOfBirth': '1998-07-23',
        'contract': {'duration': '2030-06-30', 'fee': '€30M (From Chelsea)'},
        'stats': {'match': 29, 'goal': 1, 'assist': 3, 'yellow': 7, 'red': 0}
    },
    
    # MIDFIELDERS
    {
        'name': 'Jude Bellingham', 'position': 'Midfield', 'nationality': 'England', 'shirtNumber': 5, 'dateOfBirth': '2003-06-29',
        'contract': {'duration': '2029-06-30', 'fee': '€103M (From Dortmund)'},
        'stats': {'match': 92, 'goal': 38, 'assist': 26, 'yellow': 14, 'red': 1}
    },
    {
        'name': 'Eduardo Camavinga', 'position': 'Midfield', 'nationality': 'France', 'shirtNumber': 6, 'dateOfBirth': '2002-11-10',
        'contract': {'duration': '2029-06-30', 'fee': '€31M (From Rennes)'},
        'stats': {'match': 155, 'goal': 5, 'assist': 12, 'yellow': 26, 'red': 0}
    },
    {
        'name': 'Federico Valverde', 'position': 'Midfield', 'nationality': 'Uruguay', 'shirtNumber': 8, 'dateOfBirth': '1998-07-22',
        'contract': {'duration': '2029-06-30', 'fee': '€5M (From Peñarol)'},
        'stats': {'match': 270, 'goal': 24, 'assist': 25, 'yellow': 19, 'red': 1}
    },
    {
        'name': 'Aurélien Tchouaméni', 'position': 'Midfield', 'nationality': 'France', 'shirtNumber': 14, 'dateOfBirth': '2000-01-27',
        'contract': {'duration': '2028-06-30', 'fee': '€80M (From Monaco)'},
        'stats': {'match': 105, 'goal': 4, 'assist': 6, 'yellow': 18, 'red': 0}
    },
    {
        'name': 'Arda Güler', 'position': 'Midfield', 'nationality': 'Turkey', 'shirtNumber': 15, 'dateOfBirth': '2005-02-25',
        'contract': {'duration': '2029-06-30', 'fee': '€20M (From Fenerbahce)'},
        'stats': {'match': 44, 'goal': 12, 'assist': 8, 'yellow': 2, 'red': 0}
    },
    {
        'name': 'Brahim Díaz', 'position': 'Midfield', 'nationality': 'Spain', 'shirtNumber': 21, 'dateOfBirth': '1999-08-03',
        'contract': {'duration': '2027-06-30', 'fee': '€17M (From Man City)'},
        'stats': {'match': 85, 'goal': 18, 'assist': 14, 'yellow': 4, 'red': 0}
    },
    {
        'name': 'Bernardo Silva', 'position': 'Midfield', 'nationality': 'Portugal', 'shirtNumber': 'bs', 'dateOfBirth': '1994-08-10',
        'contract': {'duration': '2029-06-30', 'fee': '€40M (From Man City)'},
        'stats': {'match': 38, 'goal': 7, 'assist': 11, 'yellow': 3, 'red': 0}
    },
    
    # FORWARDS
    {
        'name': 'Vinícius Júnior', 'position': 'Offence', 'nationality': 'Brazil', 'shirtNumber': 7, 'dateOfBirth': '2000-07-12',
        'contract': {'duration': '2027-06-30', 'fee': '€45M (From Flamengo)'},
        'stats': {'match': 280, 'goal': 95, 'assist': 82, 'yellow': 40, 'red': 0}
    },
    {
        'name': 'Kylian Mbappé', 'position': 'Offence', 'nationality': 'France', 'shirtNumber': 10, 'dateOfBirth': '1998-12-20',
        'contract': {'duration': '2029-06-30', 'fee': 'Free Transfer (From PSG)'},
        'stats': {'match': 48, 'goal': 35, 'assist': 12, 'yellow': 3, 'red': 0}
    },
    {
        'name': 'Rodrygo', 'position': 'Offence', 'nationality': 'Brazil', 'shirtNumber': 11, 'dateOfBirth': '2001-01-09',
        'contract': {'duration': '2028-06-30', 'fee': '€45M (From Santos)'},
        'stats': {'match': 225, 'goal': 58, 'assist': 42, 'yellow': 10, 'red': 0}
    },
    {
        'name': 'Gonzalo García', 'position': 'Offence', 'nationality': 'Spain', 'shirtNumber': 16, 'dateOfBirth': '2004-03-29',
        'contract': {'duration': '2028-06-30', 'fee': 'Academy (Castilla)'},
        'stats': {'match': 12, 'goal': 2, 'assist': 1, 'yellow': 0, 'red': 0}
    },
    {
        'name': 'Franco Mastantuono', 'position': 'Offence', 'nationality': 'Argentina', 'shirtNumber': 30, 'dateOfBirth': '2007-08-14',
        'contract': {'duration': '2032-06-30', 'fee': '€45M (From River Plate)'},
        'stats': {'match': 22, 'goal': 4, 'assist': 5, 'yellow': 1, 'red': 0}
    },
    {
        'name': 'Endrick', 'position': 'Offence', 'nationality': 'Brazil', 'shirtNumber': 'E', 'dateOfBirth': '2006-07-21',
        'contract': {'duration': '2030-06-30', 'fee': '€60M (From Palmeiras)'},
        'stats': {'match': 32, 'goal': 11, 'assist': 4, 'yellow': 3, 'red': 0}
    }
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/schedule')
def schedule():
    url = "https://api.football-data.org/v4/teams/86/matches"
    querystring = {"status": "SCHEDULED"} 
    headers = {'X-Auth-Token': "b7db638ed713420e8743c5841a406fbc"}
    
    try:
        response = requests.get(url, headers=headers, params=querystring).json()
        api_matches = response.get('matches', [])
        api_matches = api_matches[:5] 
        
        hari_indo = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
        bulan_indo = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
        
        matches = []
        for item in api_matches:
            competition = item.get('competition', {}).get('name', 'Unknown')
            home_team = item.get('homeTeam', {})
            away_team = item.get('awayTeam', {})
            raw_date = item.get('utcDate', '')
            
            if raw_date:
                dt_utc = datetime.fromisoformat(raw_date.replace('Z', '+00:00'))
                dt_wib = dt_utc + timedelta(hours=7)
                clean_date = f"{hari_indo[dt_wib.weekday()]}, {dt_wib.day} {bulan_indo[dt_wib.month-1]} {dt_wib.year}"
                clean_time = dt_wib.strftime("%H:%M") + " WIB"
            else:
                clean_date = "TBD"
                clean_time = "TBD"
            
            is_home = home_team.get('id') == 86
            stadium_name = "Santiago Bernabéu" if is_home else "Away Stadium"
            
            matches.append({
                "date": clean_date,
                "time": clean_time,
                "competition": competition,
                "home_team": home_team.get('shortName', home_team.get('name', 'TBD')),
                "home_logo": home_team.get('crest', ''),
                "away_team": away_team.get('shortName', away_team.get('name', 'TBD')),
                "away_logo": away_team.get('crest', ''),
                "stadium": stadium_name
            })
            
    except Exception as e:
        print(f"Error fetching API data: {e}")
        matches = [] 
        
    return render_template('schedule.html', matches=matches)

@app.route('/standings')
@app.route('/standings/<liga>')
def standings(liga='laliga'):
    kompetisi = {'laliga': '2014', 'ucl': '2001'}
    id_liga = kompetisi.get(liga, '2014')
    url = f"https://api.football-data.org/v4/competitions/{id_liga}/standings"
    headers = {'X-Auth-Token': "b7db638ed713420e8743c5841a406fbc"}
    
    try:
        response = requests.get(url, headers=headers).json()
        standings_data = response.get('standings', [])
        table = []
        if standings_data:
            table = standings_data[0].get('table', [])
    except Exception as e:
        print(f"Error fetching standings data: {e}")
        table = []
        
    return render_template('standings.html', table=table, active_tab=liga)

@app.route('/squad')
def squad():
    coach = {
        'name': 'Jose Mourinho',
        'nationality': 'Portugal'
    }
    return render_template('squad.html', coach=coach, squad=SQUAD_DATA)

@app.route('/squad/<shirt_num>')
def player_detail(shirt_num):
    player = next((p for p in SQUAD_DATA if str(p['shirtNumber']) == str(shirt_num)), None)
    
    if not player:
        return "Pemain tidak ditemukan", 404
    
    stats_dict = player.get('stats', {})
    
    if player['position'] == 'Goalkeeper':
        player['matches'] = stats_dict.get('match', 0)
        player['conceded'] = stats_dict.get('conceded', 0)
        player['cleansheets'] = stats_dict.get('cleansheet', 0)
        player['saves'] = stats_dict.get('save', 0)
    else:
        player['matches'] = stats_dict.get('match', 0)
        player['goals'] = stats_dict.get('goal', 0)
        player['assists'] = stats_dict.get('assist', 0)
        player['yellowCards'] = stats_dict.get('yellow', 0)
        player['redCards'] = stats_dict.get('red', 0)
        
    return render_template('player_stats.html', player=player)

@app.route('/transfer')
def transfer():
    transfer_data = {
        "arrivals": [
            {
                "name": "Marc Cucurella",
                "position": "Left-Back",
                "from_club": "Chelsea",
                "fee": "€55.00m",
                "salary": "€9.0m/yr",
                "contract_until": "2030"
            },
            {
                "name": "Denzel Dumfries",
                "position": "Right-Back",
                "from_club": "Inter",
                "fee": "€20.00m",
                "salary": "€6.0m/yr",
                "contract_until": "2029"
            },
            {
                "name": "Bernardo Silva",
                "position": "Attacking Midfield",
                "from_club": "Man City",
                "fee": "Free transfer",
                "salary": "€12.0m/yr",
                "contract_until": "2029"
            },
            {
                "name": "Ibrahima Konaté",
                "position": "Centre-Back",
                "from_club": "Liverpool",
                "fee": "Free transfer",
                "salary": "€10.0m/yr",
                "contract_until": "2030"
            },
            {
                "name": "Fran González",
                "position": "Goalkeeper",
                "from_club": "RM Castilla",
                "fee": "-",
                "salary": "€0.5m/yr",
                "contract_until": "2028"
            },
            {
                "name": "Manuel Ángel",
                "position": "Central Midfield",
                "from_club": "RM Castilla",
                "fee": "-",
                "salary": "€0.5m/yr",
                "contract_until": "2028"
            },
            {
                "name": "David Jiménez",
                "position": "Right-Back",
                "from_club": "RM Castilla",
                "fee": "-",
                "salary": "€0.5m/yr",
                "contract_until": "2028"
            },
            {
                "name": "César Palacios",
                "position": "Attacking Midfield",
                "from_club": "RM Castilla",
                "fee": "-",
                "salary": "€0.5m/yr",
                "contract_until": "2028"
            }
        ],
        "departures": [
            {
                "name": "Fran García",
                "position": "Left-Back",
                "to_club": "Real Betis",
                "fee": "€4.00m"
            },
            {
                "name": "Mario Martín",
                "position": "Defensive Midfield",
                "to_club": "Getafe",
                "fee": "€3.50m"
            },
            {
                "name": "Daniel Carvajal",
                "position": "Right-Back",
                "to_club": "Without Club",
                "fee": "-"
            },
            {
                "name": "David Alaba",
                "position": "Centre-Back",
                "to_club": "Without Club",
                "fee": "-"
            },
            {
                "name": "Dani Ceballos",
                "position": "Central Midfield",
                "to_club": "Without Club",
                "fee": "-"
            }
        ]
    }
    
    return render_template('transfer.html', transfers=transfer_data)

if __name__ == '__main__':
    app.run(debug=True)
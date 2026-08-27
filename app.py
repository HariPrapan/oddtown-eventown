from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


def check_eventown(clubs: dict[int,list[int]]):
    for k,v in clubs.items():
        if len(v) % 2 != 0:
            raise Exception(f"Club {k+1} has an odd number of members.")

    for i in range(len(clubs)):
        for j in range(i + 1, len(clubs)):
            intersection_size = len(set(clubs[i]).intersection(clubs[j]))
            if intersection_size % 2 != 0:
                raise Exception(f"Clubs {i+1} and {j+1} have an odd number of common members.")
    
    return True


def check_oddtown(clubs: dict[int,list[int]]):

    for k,v in clubs.items():
        if len(v) ==0:
            raise Exception("Clubs cannot be empty")
        if len(v) % 2 == 0:
            raise Exception(f"Club {k+1} has an even number of members.")

    
    for i in range(len(clubs)):
        for j in range(i + 1, len(clubs)):
            intersection_size = len(set(clubs[i]).intersection(clubs[j]))
            if intersection_size % 2 != 0:
                raise Exception(f"Clubs {i+1} and {j+1} have an odd number of common members.")
    
    return True



@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        try:
            data = request.get_json()
            num_people = int(data['num_people'])
            num_clubs = int(data['num_clubs'])
            clubs = {idx: club for idx, club in enumerate(data['clubs'])}
            game_type  = data['town_type']
            print(data)


            if game_type =="0":
                oddtown = check_oddtown(clubs)
                if oddtown:
                    return jsonify(result="Oddtown will form.")

            elif game_type == "1":
                eventown = check_eventown(clubs)
                if eventown:
                    return jsonify(result="Eventown will form.")
            else: 
                return jsonify(result="Invalid input")


        except Exception as e:
            return jsonify(result=f"Error: {e}")

    return render_template('form.html')

if __name__ == '__main__':
    app.run(debug=True)

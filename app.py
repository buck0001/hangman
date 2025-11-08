from flask import Flask,render_template,redirect,request,url_for

import functions
  
app = Flask(__name__) 

secret_word = None
word_set = None
to_display = None
tries = None
blanks = None


@app.after_request
def set_response_headers(response):
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate','max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response
  
@app.route('/') 
@app.route('/home') 
def home(): 
    return render_template('home.html')


@app.route('/game')
def game():
	global secret_word
	global word_set
	global to_display
	global tries
	global blanks	
	secret_word = functions.get_random_word()
	word_set = "abcdefghijklmnopqrstuvwxyz"
	blanks = 0
	to_display = []
	for i,char in enumerate(secret_word):
		if char==" ":
			to_display.append(" ")
			
		else:
			to_display.append("_")
			blanks+=1

	tries = 0
	return render_template('game.html',to_display=to_display,word_set=word_set,tries="/static/hangmanimage%d.gif"%tries)


@app.route('/add_char',methods=["POST"])
def add_char():
	global secret_word
	global word_set
	global to_display
	global tries
	global blanks	

	letter = request.form["letter"]
	
	chance_lost = True
	for i,char in enumerate(secret_word):
		if char==letter:
			chance_lost = False
			to_display[i] = letter
			blanks-=1

	word_set = word_set.replace(letter,'')
	print("blanks",blanks)
	if chance_lost==True:
		tries += 1
		if tries==6:
			return redirect('/game_lost')

	if blanks==0:
		return redirect('/game_won')

	return render_template('game.html',to_display=to_display,word_set=word_set,tries="/static/hangmanimage%r.gif"%tries)





@app.route('/game_lost')
def game_lost_landing():
   
    return render_template('game_lost.html',secret_word=secret_word)
@property



@app.route('/game_won')
def game_won_landing():
	return render_template('game_won.html',secret_word=secret_word)

if __name__ == '__main__': 
    app.run(debug=True) 
from flask import Flask,request,render_template,send_file
import qrcode

app = Flask(__name__)

@app.route('/' , methods = ['GET', 'POST'])
def home ():
    if request.method == 'POST':
        text = request.form['text']
        qrcode.make(text).save('qr.png')
        return send_file('qr.png', mimetype='image/png')
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
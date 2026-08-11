from flask import Flask, render_template
from src import create_app


app = create_app('development')



if __name__== '__main__':
    print('frontend corriendo en http://127.0.0.1:5001')
    app.run(debug=True, port=5001)







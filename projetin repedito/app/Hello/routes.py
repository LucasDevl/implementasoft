from flask import Blueprint

hello_bp = Blueprint('Hello', __name__)

@hello_bp.route('/')

def index():
    return "Dae Lucão"

@hello_bp.route('/sobre')

def index2():
    return "Dae Lucão"
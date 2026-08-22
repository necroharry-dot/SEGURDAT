from flask import Blueprint, render_template, redirect, url_for, request, flash, session, url_for
from src.controllers.auth_controller import login_required

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
@login_required
def index():
    return render_template('home/index.html')
from flask import Blueprint, render_template
from models.classroom import Classroom

classroom_bp = Blueprint('classroom', __name__)

@classroom_bp.route('/classrooms')
def list_classrooms():
    classrooms = Classroom.get_all()
    return render_template('classrooms.html', classrooms=classrooms)

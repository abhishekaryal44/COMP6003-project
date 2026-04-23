from flask import Blueprint, render_template, request
from models.course import Course
from models.program import Program

course_bp = Blueprint('course', __name__)

@course_bp.route('/courses', methods=['GET', 'POST'])
def search_courses():
    courses = []
    programs = Program.get_all()
    selected_program = None
    selected_semester = None
    
    if request.method == 'POST':
        selected_program = request.form.get('program_id')
        selected_semester = request.form.get('semester')
        if selected_program and selected_semester:
            courses = Course.search(selected_program, int(selected_semester))
            
    return render_template('courses.html', 
                           courses=courses, 
                           programs=programs,
                           selected_program=selected_program,
                           selected_semester=selected_semester)

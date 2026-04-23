from flask import Blueprint, render_template
from models.program import Program

program_bp = Blueprint('program', __name__)

@program_bp.route('/programs')
def list_programs():
    programs = Program.get_all()
    return render_template('programs.html', programs=programs)

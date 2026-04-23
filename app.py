from flask import Flask, render_template
from routes import program_bp, course_bp, student_bp, classroom_bp

def create_app():
    app = Flask(__name__)

    # Register Blueprints
    app.register_blueprint(program_bp)
    app.register_blueprint(course_bp)
    app.register_blueprint(student_bp)
    app.register_blueprint(classroom_bp)

    @app.route('/')
    def index():
        return render_template('index.html')

    return app

if __name__ == '__main__':
    app = create_app()
    print("DIMS Application starting at http://127.0.0.1:5000")
    app.run(debug=True)

import flask, os
from aluno.routes import aluno_routes
from professor.routes import professor_routes
from post.routes import post_routes
from auth.routes import auth_routes

app = flask.Flask(__name__)

# -=-=-=-=-= ROUTES APP =-=-=-=-=-
app.register_blueprint(aluno_routes, url_prefix = "/aluno")
app.register_blueprint(professor_routes, url_prefix = "/professor")
app.register_blueprint(post_routes, url_prefix = "/post")
app.register_blueprint(auth_routes, url_prefix = "/auth")

# -=-=-=-=-= RUN APP =-=-=-=-=-
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
from flask import Flask, render_template, request, Response
from facade.association_facade import AssociationFacade
from facade.association_facade import AssociationFacade
facade = AssociationFacade()

app = Flask(__name__)
app.secret_key = "dev"


facade = AssociationFacade()


@app.route("/")
def index():
    members = facade.get_all_members()
    return render_template("members_list.html", members=members)


@app.route("/member/<student_id>")
def member_details(student_id):
    member = facade.get_member_details(student_id)
    events = facade.get_member_events(student_id)
    interests = facade.get_member_interests(student_id)
    return render_template("member_details.html", member=member, events=events, interests=interests)


@app.route("/stats")
def stats_page():
    stats = facade.get_statistics()
    return render_template("stats.html", stats=stats)


@app.route("/stats/plot")
def stats_plot():
    img = facade.get_subscription_plot()
    return Response(img, mimetype="image/png")

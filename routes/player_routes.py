# ./routes/player_routes.py

from ast import If

from flask import Blueprint, json, render_template, request, current_app, flash
import urllib.parse
import copy

from flask_wtf import FlaskForm
from wtforms.fields import DateField
from wtforms.validators import DataRequired
from wtforms import validators, SubmitField

player_bp = Blueprint('player_bp', __name__)


class InfoForm(FlaskForm):
    playerdate = DateField('End Date', format='%Y-%m-%d', validators=(validators.DataRequired(),))
    submit = SubmitField('End Date')


@player_bp.route('/player/<string:player_tag>/info', methods=['GET'])
def display_player_info(player_tag):
    # get_player_info() replace player()
    PlayerMetric = ['warStars', 'attackWins', 'donations', 'donationsReceived']
    from_date = request.args.get('playerdate')
    player_data = None
    form = InfoForm()
    try:
        if from_date:
            player_data = current_app.coc_api_client.get_player_info(player_tag, from_date)
        else:
            player_data = current_app.coc_api_client.get_player_info(player_tag)
        if player_data and 'error' in player_data:
            flash(f"Error fetching player data: {player_data['error']}", 'danger')
            player_data = None # Ensure PlayerData is None for the template to show error state
        elif not player_data: # If API call returns None for some reason
            flash(f"Could not retrieve data for player tag: {player_tag}.", 'warning')
    except Exception as e: # Catch network errors or issues with coc_api_client itself
        current_app.logger.error(f"Error calling player API for {player_tag}: {e}")
        flash("An unexpected error occurred while fetching player data. Please try again later.", 'danger')
        player_data = None # Ensure PlayerData is None

    if player_data and 'history' in player_data['playerprogress'] and \
        player_data['playerprogress']['history']:
        player_history = player_data['playerprogress']['history']
        player_history_len = len(player_data['playerprogress']['history'])
        for achievement in player_data['achievements']:
            Activity_data = [None] * ( player_history_len - 1 )
            Activity_sum = 0
            for i in range(1, player_history_len-1):
                if player_history[i] in player_data['playerprogress'] and \
                    achievement['name'] in player_data['playerprogress'][player_history[i]]:
                    Activity_data[player_history_len - i - 1] = player_data['playerprogress'][player_history[i]][achievement['name']]
                    Activity_sum += Activity_data[player_history_len - i - 1]
            achievement['Activity_data'] = Activity_data
            achievement['Activity_sum'] = Activity_sum
            achievement['Activity_data_len'] = len(Activity_data)

    dumpdata = json.dumps(player_data, indent=4).replace("\n", "<br>")  
    return render_template('player_info.html', ThisHTML="player", PlayerData=player_data, 
                           PlayerMetric=PlayerMetric, form=form, 
                           dumpdata=dumpdata,
                           cocparm=current_app.cocinfo_cocparm)

@player_bp.route('/player/<string:player_tag>/upgrade/progress', methods=['GET'])
def display_player_progress(player_tag):
    player_data = None # Initialize
    try:
        player_data = current_app.coc_api_client.get_player_progress(player_tag)
        if player_data and 'error' in player_data:
            flash(f"Error fetching player upgrade data: {player_data['error']}", 'danger')
            player_data = None
        elif not player_data:
            flash(f"Could not retrieve upgrade data for player tag: {player_tag}.", 'warning')
    except Exception as e:
        current_app.logger.error(f"Error calling player upgrade progress API for {player_tag}: {e}")
        flash("An unexpected error occurred while fetching player upgrade data. Please try again later.", 'danger')
        player_data = None

    return render_template('playerprogress.html', ThisHTML="player", PlayerData=player_data,
                           cocparm=current_app.cocinfo_cocparm)




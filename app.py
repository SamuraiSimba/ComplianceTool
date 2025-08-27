# app.py
from flask import Flask, render_template, request, redirect, url_for
from itcat_data import COMPLIANCE_ACTIVITIES

app = Flask(__name__)

# Route for the main form
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        task_id = request.form['task_selection']
        if task_id in COMPLIANCE_ACTIVITIES:
            # Redirect to the dashboard with the selected task
            return redirect(url_for('dashboard', task_id=task_id))
    
    # Render the main form on GET request
    return render_template('index.html', compliance_tasks=COMPLIANCE_ACTIVITIES)

# Route for the dashboard
@app.route('/dashboard/<task_id>')
def dashboard(task_id):
    # Get the selected task's data from our dictionary
    task_data = COMPLIANCE_ACTIVITIES.get(task_id)
    if not task_data:
        # Handle case where an invalid task ID is provided
        return "Task not found!", 404
        
    return render_template('dashboard.html', task=task_data)

if __name__ == '__main__':
    app.run(debug=True)

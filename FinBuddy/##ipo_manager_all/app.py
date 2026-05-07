from flask import Flask, render_template, request, jsonify, send_file
from database import Database
from ipo_api import IPOApi
from simple_export import SimpleExporter
from path_manager import path_manager
import json
import os

# Get the absolute path for templates
template_dir = path_manager.get_templates_dir()

app = Flask(__name__, template_folder=template_dir)
db = Database()
api = IPOApi()
exporter = SimpleExporter(db)

@app.route('/')
def index():
    return render_template('index.html')

# IPO CRUD Operations
@app.route('/api/ipos')
def get_ipos():
    status = request.args.get('status', 'all')
    if status == 'all':
        ipos = db.get_ipos()
    else:
        ipos = db.get_ipos(status)
    
    ipo_list = []
    for ipo in ipos:
        ipo_list.append({
            'id': ipo[0],
            'name': ipo[1],
            'company': ipo[2],
            'price_range': ipo[3],
            'lot_size': ipo[4],
            'open_date': ipo[5],
            'close_date': ipo[6],
            'status': ipo[7]
        })
    return jsonify(ipo_list)

@app.route('/api/ipos', methods=['POST'])
def add_ipo():
    data = request.json
    try:
        db.add_ipo(
            data['name'], data['company'], data['price_range'],
            data['lot_size'], data['open_date'], data['close_date'], data['status']
        )
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/ipos/<int:ipo_id>', methods=['PUT'])
def update_ipo(ipo_id):
    data = request.json
    try:
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE ipos SET name=?, company=?, price_range=?, lot_size=?, 
            open_date=?, close_date=?, status=? WHERE id=?
        ''', (data['name'], data['company'], data['price_range'], 
              data['lot_size'], data['open_date'], data['close_date'], 
              data['status'], ipo_id))
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/ipos/<int:ipo_id>', methods=['DELETE'])
def delete_ipo(ipo_id):
    try:
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM ipos WHERE id=?', (ipo_id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/ipos/fetch-api', methods=['POST'])
def fetch_ipos_from_api():
    try:
        live_ipos = api.fetch_live_ipos()
        upcoming_ipos = api.fetch_upcoming_ipos()
        all_ipos = live_ipos + upcoming_ipos
        
        for ipo in all_ipos:
            status = api.update_ipo_status(ipo)
            db.add_ipo(
                ipo['name'], ipo['company'], ipo['price_range'],
                ipo['lot_size'], ipo['open_date'], ipo['close_date'], status
            )
        
        return jsonify({'success': True, 'count': len(all_ipos)})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# Client CRUD Operations
@app.route('/api/clients')
def get_clients():
    clients = db.get_clients()
    client_list = []
    for client in clients:
        client_list.append({
            'id': client[0],
            'name': client[1],
            'pan_no': client[2],
            'bank_name': client[3],
            'acc_no': client[4],
            'upi_id': client[5],
            'demat_acc_no': client[6]
        })
    return jsonify(client_list)

@app.route('/api/clients', methods=['POST'])
def add_client():
    data = request.json
    try:
        db.add_client(
            data['name'], data['pan_no'], data.get('bank_name', ''),
            data.get('acc_no', ''), data.get('upi_id', ''), data.get('demat_acc_no', '')
        )
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/clients/<int:client_id>', methods=['PUT'])
def update_client(client_id):
    data = request.json
    try:
        db.update_client(
            client_id, data['name'], data['pan_no'], data.get('bank_name', ''),
            data.get('acc_no', ''), data.get('upi_id', ''), data.get('demat_acc_no', '')
        )
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/clients/<int:client_id>', methods=['DELETE'])
def delete_client(client_id):
    try:
        db.delete_client(client_id)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# Bank CRUD Operations
@app.route('/api/my-banks')
def get_my_banks():
    banks = db.get_my_banks()
    bank_list = []
    for bank in banks:
        bank_list.append({
            'id': bank[0],
            'bank_name': bank[1],
            'acc_no': bank[2],
            'upi_id': bank[3]
        })
    return jsonify(bank_list)

@app.route('/api/my-banks', methods=['POST'])
def add_my_bank():
    data = request.json
    try:
        db.add_my_bank(data['bank_name'], data['acc_no'], data.get('upi_id', ''))
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/my-banks/<int:bank_id>', methods=['PUT'])
def update_my_bank(bank_id):
    data = request.json
    try:
        db.update_my_bank(bank_id, data['bank_name'], data['acc_no'], data.get('upi_id', ''))
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/my-banks/<int:bank_id>', methods=['DELETE'])
def delete_my_bank(bank_id):
    try:
        db.delete_my_bank(bank_id)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# Application Operations
@app.route('/api/applications')
def get_applications():
    applications = db.get_applications()
    app_list = []
    for app in applications:
        app_list.append({
            'id': app[0],
            'ipo_id': app[1],
            'client_id': app[2],
            'bank_type': app[3],
            'upi_id': app[5],
            'lot_quantity': app[6],
            'amount': app[7],
            'status': app[8],
            'date': app[9],
            'ipo_name': app[10],
            'client_name': app[11]
        })
    return jsonify(app_list)

@app.route('/api/ipo/<int:ipo_id>')
def get_ipo_details(ipo_id):
    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM ipos WHERE id = ?', (ipo_id,))
    ipo = cursor.fetchone()
    conn.close()
    
    if ipo:
        return jsonify({
            'id': ipo[0],
            'name': ipo[1],
            'company': ipo[2],
            'price_range': ipo[3],
            'lot_size': ipo[4],
            'open_date': ipo[5],
            'close_date': ipo[6],
            'status': ipo[7]
        })
    return jsonify({'error': 'IPO not found'}), 404

@app.route('/api/ipo/<int:ipo_id>/applications')
def get_ipo_applications(ipo_id):
    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT a.*, i.name as ipo_name, c.name as client_name
        FROM ipo_applications a
        JOIN ipos i ON a.ipo_id = i.id
        JOIN clients c ON a.client_id = c.id
        WHERE a.ipo_id = ?
        ORDER BY a.application_date DESC
    ''', (ipo_id,))
    applications = cursor.fetchall()
    conn.close()
    
    app_list = []
    for app in applications:
        app_list.append({
            'id': app[0],
            'client_name': app[11],
            'bank_type': app[3],
            'upi_id': app[5],
            'lot_quantity': app[6],
            'amount': app[7],
            'status': app[8],
            'date': app[9]
        })
    return jsonify(app_list)

@app.route('/api/apply', methods=['POST'])
def apply_ipo():
    data = request.json
    try:
        db.add_application(
            data['ipo_id'],
            data['client_id'],
            data['bank_type'],
            1,  # bank_id
            data['upi_id'],
            data['lot_quantity'],
            data['amount']
        )
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# Export Operations
@app.route('/api/export/ipo/<int:ipo_id>')
def export_ipo_applications(ipo_id):
    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT name FROM ipos WHERE id = ?', (ipo_id,))
    ipo = cursor.fetchone()
    conn.close()
    
    if ipo:
        success, message = exporter.export_specific_ipo_applications(ipo_id, ipo[0])
        return jsonify({'success': success, 'message': message})
    return jsonify({'error': 'IPO not found'}), 404

@app.route('/api/export/all')
def export_all():
    success, message = exporter.export_complete_report()
    return jsonify({'success': success, 'message': message})

@app.route('/api/export/clients')
def export_clients():
    success, message = exporter.export_clients()
    return jsonify({'success': success, 'message': message})

@app.route('/api/export/applications')
def export_applications():
    success, message = exporter.export_applications()
    return jsonify({'success': success, 'message': message})

@app.route('/api/export/my-banks')
def export_my_banks():
    success, message = exporter.export_my_banks()
    return jsonify({'success': success, 'message': message})

@app.route('/api/stats')
def get_stats():
    clients = db.get_clients()
    ipos = db.get_ipos()
    applications = db.get_applications()
    
    return jsonify({
        'total_clients': len(clients),
        'total_ipos': len(ipos),
        'total_applications': len(applications),
        'live_ipos': len(db.get_ipos('live')),
        'upcoming_ipos': len(db.get_ipos('upcoming')),
        'closed_ipos': len(db.get_ipos('closed')),
        'total_amount': sum([app[7] for app in applications if app[7]])
    })

@app.route('/api/export-folder')
def open_export_folder():
    try:
        folder_path = exporter.export_folder
        return jsonify({'success': True, 'path': folder_path})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
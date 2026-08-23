import sys
import os
import pytest
import json

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app import app, init_db

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SECRET_KEY'] = 'test_secret_key'
    with app.test_client() as client:
        with app.app_context():
            init_db()
        yield client

def test_health_check(client):
    """Test /api/health endpoint returns 200 OK and healthy status."""
    rv = client.get('/api/health')
    assert rv.status_code == 200
    data = rv.get_json()
    assert data['status'] == 'healthy'
    assert 'total_capacity' in data
    assert 'active_vehicles' in data

def test_home_page(client):
    """Test main scanner interface loads successfully."""
    rv = client.get('/')
    assert rv.status_code == 200
    assert b'Campus Park Pro' in rv.data

def test_customer_page(client):
    """Test customer portal loads successfully."""
    rv = client.get('/customer')
    assert rv.status_code == 200

def test_login_page(client):
    """Test admin login page loads successfully."""
    rv = client.get('/login')
    assert rv.status_code == 200

def test_stats_endpoint(client):
    """Test /stats returns valid JSON metrics."""
    rv = client.get('/stats?facility=srm')
    assert rv.status_code == 200
    data = rv.get_json()
    assert 'available_slots' in data
    assert 'ev_available' in data
    assert 'total_slots' in data

def test_slots_endpoint(client):
    """Test /slots returns list of parking slots with is_ev flag."""
    rv = client.get('/slots?facility=srm')
    assert rv.status_code == 200
    slots = rv.get_json()
    assert isinstance(slots, list)
    assert len(slots) > 0
    assert 'is_ev' in slots[0]

def test_export_records_endpoint(client):
    """Test /api/export_records returns CSV content."""
    rv = client.get('/api/export_records?facility=srm')
    assert rv.status_code == 200
    assert rv.mimetype == 'text/csv'
    assert b'Record ID' in rv.data

def test_assign_and_exit_flow(client):
    """Test complete vehicle assignment and exit billing flow."""
    # Pre-book vehicle for guest entry
    book_rv = client.post('/book', data=json.dumps({
        'name': 'Test Visitor',
        'vehicle': 'TN01TEST9999',
        'facility_id': 'srm'
    }), content_type='application/json')
    assert book_rv.status_code == 200

    # Assign slot
    assign_rv = client.post('/assign', data=json.dumps({
        'vehicle': 'TN01TEST9999',
        'facility_id': 'srm',
        'req_ev': True
    }), content_type='application/json')
    assert assign_rv.status_code == 200
    assign_data = assign_rv.get_json()
    assert assign_data['status'] == 'success'
    assert 'slot' in assign_data
    slot_id = assign_data['slot']

    # Process exit
    exit_rv = client.get(f'/exit/{slot_id}')
    assert exit_rv.status_code == 200
    exit_data = exit_rv.get_json()
    assert 'fee' in exit_data
    assert exit_data['vehicle'] == 'TN01TEST9999'

def test_reassign_slot_endpoint(client):
    """Test /api/reassign_slot driver self-correction & guard override endpoint."""
    # Book & assign vehicle to Slot 1
    client.post('/book', data=json.dumps({'name': 'Driver Swap', 'vehicle': 'TN09SWAP1111', 'facility_id': 'srm'}), content_type='application/json')
    client.post('/assign', data=json.dumps({'vehicle': 'TN09SWAP1111', 'facility_id': 'srm'}), content_type='application/json')

    # Reassign to free Slot 17
    reassign_rv = client.post('/api/reassign_slot', data=json.dumps({
        'vehicle': 'TN09SWAP1111',
        'new_slot_id': '17',
        'facility_id': 'srm'
    }), content_type='application/json')
    assert reassign_rv.status_code == 200
    res_data = reassign_rv.get_json()
    assert res_data['status'] == 'success'
    assert res_data['new_slot'] == '17'


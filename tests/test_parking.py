from app.repositories import parking_repository as repo

CAR = dict(plate='PV123', make='Honda', model='Civic', color='Black')

def admin(app, client, register_and_login):
    register_and_login('admin@pvamu.edu')
    result = app.test_cli_runner().invoke(args=['make-admin','admin@pvamu.edu'])
    assert result.exit_code == 0

def vehicle(client):
    return client.post('/vehicles', data=CAR, follow_redirects=True)

def application(client):
    vehicle(client)
    return client.post('/permits', data={'vehicle_id':1,'zone':'Student'}, follow_redirects=True)

def test_vehicle_ac1(client, register_and_login):
    register_and_login()
    assert b'PV123' in vehicle(client).data

def test_vehicle_ac2(client, register_and_login):
    register_and_login()
    for plate in ['X','A!','123456789']:
        assert b'Plate must contain' in client.post('/vehicles',data={**CAR,'plate':plate}).data

def test_vehicle_ac3(client, register_and_login):
    register_and_login(); vehicle(client)
    register_and_login('other@pvamu.edu')
    assert b'This plate is already registered.' in vehicle(client).data
    assert b'PV123' not in client.get('/vehicles').data

def test_vehicle_ac4(client):
    assert '/auth/login' in client.post('/vehicles',data=CAR).location

def test_vehicle_ac5(client, register_and_login):
    register_and_login()
    assert b'Make, model and color are required.' in client.post('/vehicles',data={**CAR,'color':''}).data

def test_permit_ac1(client, register_and_login):
    register_and_login()
    response=application(client)
    assert b'pending' in response.data and b'PV123' in response.data

def test_permit_ac2(client, register_and_login):
    register_and_login(); vehicle(client)
    register_and_login('other@pvamu.edu')
    assert b'Select your own registered vehicle.' in client.post('/permits',data={'vehicle_id':1,'zone':'Student'}).data
    assert b'PV123' not in client.get('/permits').data

def test_permit_ac3(client, register_and_login):
    register_and_login(); vehicle(client)
    assert b'Select a valid zone.' in client.post('/permits',data={'vehicle_id':1,'zone':'Fake'}).data

def test_permit_ac4(client):
    assert '/auth/login' in client.get('/permits').location

def test_approval_ac1(app,client,register_and_login):
    register_and_login(); application(client); admin(app,client,register_and_login)
    assert b'PV123' in client.get('/admin/permits').data

def test_approval_ac2(app,client,register_and_login):
    register_and_login(); application(client); admin(app,client,register_and_login)
    client.post('/admin/permits/1',data={'status':'approved'})
    register_and_login()
    assert b'approved' in client.get('/permits').data

def test_approval_ac3(app,client,register_and_login):
    register_and_login(); application(client); admin(app,client,register_and_login)
    client.post('/admin/permits/1',data={'status':'rejected'})
    register_and_login()
    assert b'rejected' in client.get('/permits').data

def test_approval_ac4(client,register_and_login):
    register_and_login(); application(client)
    assert client.get('/admin/permits').status_code == 302
    assert client.post('/admin/permits/1',data={'status':'approved'}).status_code == 302
    assert b'pending' in client.get('/permits').data

def test_approval_ac5(app,client,register_and_login):
    register_and_login(); application(client); admin(app,client,register_and_login)
    client.post('/admin/permits/1',data={'status':'approved'})
    assert b'Select a pending permit' in client.post('/admin/permits/1',data={'status':'rejected'},follow_redirects=True).data

def test_lot_manage_ac1(app,client,register_and_login):
    admin(app,client,register_and_login)
    client.post('/admin/lots',data={'name':'New Lot','zone':'Student','capacity':50})
    assert b'New Lot' in client.get('/lots/').data

def test_lot_manage_ac2(app,client,register_and_login):
    admin(app,client,register_and_login)
    client.post('/admin/lots/1',data={'name':'Renamed','zone':'Student','capacity':250})
    assert b'Renamed' in client.get('/lots/').data

def test_lot_manage_ac3(app,client,register_and_login):
    admin(app,client,register_and_login)
    for capacity in ['0','-1','abc','1.5']:
        assert b'capacity' in client.post('/admin/lots',data={'name':'Invalid','zone':'Student','capacity':capacity},follow_redirects=True).data.lower()
    assert b'Invalid' not in client.get('/lots/').data

def test_lot_manage_ac4(client,register_and_login):
    register_and_login()
    assert client.get('/admin/lots').status_code==302
    client.post('/admin/lots',data={'name':'Unauthorized','zone':'Student','capacity':50})
    assert b'Unauthorized' not in client.get('/lots/').data

def test_lot_manage_ac5(app,client,register_and_login):
    admin(app,client,register_and_login)
    assert b'capacity cannot be below occupancy' in client.post('/admin/lots/1',data={'name':'Small','zone':'Student','capacity':1},follow_redirects=True).data

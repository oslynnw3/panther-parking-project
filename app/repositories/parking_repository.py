from ..db import get_db

def rows(sql, args=()):
    return [dict(r) for r in get_db().execute(sql, args).fetchall()]

def execute(sql, args):
    db = get_db()
    cur = db.execute(sql, args)
    db.commit()
    return cur.lastrowid

def vehicles(user_id):
    return rows("SELECT * FROM vehicle WHERE user_id=? ORDER BY id", (user_id,))

def plate_exists(plate):
    return bool(rows("SELECT id FROM vehicle WHERE plate=?", (plate,)))

def add_vehicle(user_id, plate, make, model, color):
    return execute("INSERT INTO vehicle(user_id,plate,make,model,color) VALUES(?,?,?,?,?)", (user_id,plate,make,model,color))

def zones():
    return [r['zone'] for r in rows("SELECT DISTINCT zone FROM lot ORDER BY zone")]

def permits(user_id=None):
    sql = "SELECT p.*, v.plate, v.make, v.model, u.email FROM permit p JOIN vehicle v ON p.vehicle_id=v.id JOIN user u ON v.user_id=u.id"
    return rows(sql + (" WHERE v.user_id=? ORDER BY p.id" if user_id is not None else " WHERE p.status='pending' ORDER BY p.id"), (user_id,) if user_id is not None else ())

def add_permit(vehicle_id, zone):
    return execute("INSERT INTO permit(vehicle_id,zone) VALUES(?,?)", (vehicle_id,zone))

def decide(permit_id, status):
    db = get_db()
    cur = db.execute("UPDATE permit SET status=? WHERE id=? AND status='pending'", (status,permit_id))
    db.commit()
    return cur.rowcount

def lot(lot_id):
    result = rows("SELECT * FROM lot WHERE id=?", (lot_id,))
    return result[0] if result else None

def save_lot(name, zone, capacity, lot_id=None):
    if lot_id is None:
        return execute("INSERT INTO lot(name,zone,capacity) VALUES(?,?,?)", (name,zone,capacity))
    return execute("UPDATE lot SET name=?,zone=?,capacity=? WHERE id=?", (name,zone,capacity,lot_id))

def promote(email):
    db = get_db()
    cur = db.execute("UPDATE user SET role='admin' WHERE email=?", (email,))
    db.commit()
    return cur.rowcount

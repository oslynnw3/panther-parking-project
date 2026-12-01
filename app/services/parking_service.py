import re
import sqlite3
from ..repositories import parking_repository as repo
from ..repositories import lot_repository

class ParkingError(Exception):
    pass

class AccessError(ParkingError):
    pass

def require_admin(user):
    if not user or user['role'] != 'admin':
        raise AccessError('Administrator access required.')

def vehicle_page(user):
    return repo.vehicles(user['id'])

def register_vehicle(user, plate, make, model, color):
    plate = (plate or '').strip().upper()
    if not re.fullmatch(r'[A-Z0-9]{2,8}', plate):
        raise ParkingError('Plate must contain 2–8 letters or digits.')
    fields = [(x or '').strip() for x in (make,model,color)]
    if not all(fields):
        raise ParkingError('Make, model and color are required.')
    if repo.plate_exists(plate):
        raise ParkingError('This plate is already registered.')
    try:
        return repo.add_vehicle(user['id'],plate,*fields)
    except sqlite3.IntegrityError:
        raise ParkingError('This plate is already registered.')

def permit_page(user):
    return dict(vehicles=repo.vehicles(user['id']), zones=repo.zones(), permits=repo.permits(user['id']))

def apply_permit(user, vehicle_id, zone):
    if str(vehicle_id) not in {str(v['id']) for v in repo.vehicles(user['id'])}:
        raise ParkingError('Select your own registered vehicle.')
    if zone not in repo.zones():
        raise ParkingError('Select a valid zone.')
    return repo.add_permit(int(vehicle_id),zone)

def approval_page(user):
    require_admin(user)
    return repo.permits()

def decide_permit(user, permit_id, status):
    require_admin(user)
    if status not in ('approved','rejected') or not repo.decide(permit_id,status):
        raise ParkingError('Select a pending permit and valid decision.')

def lot_page(user, lot_id=None):
    require_admin(user)
    selected = repo.lot(lot_id) if lot_id is not None else None
    if lot_id is not None and selected is None:
        raise ParkingError('Lot not found.')
    return dict(lots=lot_repository.list_all(), selected=selected)

def save_lot(user, name, zone, capacity, lot_id=None):
    require_admin(user)
    name, zone = (name or '').strip(), (zone or '').strip()
    try:
        capacity = int(capacity)
    except (TypeError,ValueError):
        raise ParkingError('Capacity must be a positive integer.')
    if not name or not zone or capacity <= 0:
        raise ParkingError('Name, zone and positive capacity are required.')
    if lot_id is not None:
        old = repo.lot(lot_id)
        if old is None or capacity < old['occupied']:
            raise ParkingError('Lot must exist and capacity cannot be below occupancy.')
    try:
        return repo.save_lot(name,zone,capacity,lot_id)
    except sqlite3.IntegrityError:
        raise ParkingError('Lot name already exists.')

def promote(email):
    if not repo.promote(email.strip().lower()):
        raise ParkingError('Account not found. Register it first.')

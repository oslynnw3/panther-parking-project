import click
from flask.cli import with_appcontext
from flask import Blueprint, flash, g, redirect, render_template, request, url_for
from .auth import login_required
from ..services import parking_service as service
from ..services.parking_service import ParkingError, AccessError

bp = Blueprint('parking', __name__)

@bp.errorhandler(AccessError)
def forbidden(error):
    flash(str(error))
    return redirect(url_for('lots.index'))

@bp.route('/vehicles', methods=['GET','POST'])
@login_required
def vehicles():
    if request.method == 'POST':
        try:
            service.register_vehicle(g.user, *(request.form.get(k) for k in ('plate','make','model','color')))
            flash('Vehicle registered.')
            return redirect(url_for('parking.vehicles'))
        except ParkingError as error:
            flash(str(error))
    return render_template('vehicles.html', vehicles=service.vehicle_page(g.user))

@bp.route('/permits', methods=['GET','POST'])
@login_required
def permits():
    if request.method == 'POST':
        try:
            service.apply_permit(g.user, request.form.get('vehicle_id'), request.form.get('zone'))
            flash('Permit application submitted.')
            return redirect(url_for('parking.permits'))
        except ParkingError as error:
            flash(str(error))
    return render_template('permits.html', **service.permit_page(g.user))

@bp.route('/admin/permits')
@login_required
def approvals():
    return render_template('approvals.html', permits=service.approval_page(g.user))

@bp.post('/admin/permits/<int:permit_id>')
@login_required
def decision(permit_id):
    try:
        service.decide_permit(g.user,permit_id,request.form.get('status'))
        flash('Decision saved.')
    except AccessError:
        raise
    except ParkingError as error:
        flash(str(error))
    return redirect(url_for('parking.approvals'))

@bp.route('/admin/lots', methods=['GET','POST'])
@bp.route('/admin/lots/<int:lot_id>', methods=['GET','POST'])
@login_required
def manage_lots(lot_id=None):
    try:
        if request.method == 'POST':
            service.save_lot(g.user, *(request.form.get(k) for k in ('name','zone','capacity')), lot_id=lot_id)
            flash('Lot saved.')
            return redirect(url_for('parking.manage_lots'))
        return render_template('manage_lots.html', **service.lot_page(g.user,lot_id))
    except AccessError:
        raise
    except ParkingError as error:
        flash(str(error))
        return redirect(url_for('parking.manage_lots'))

@click.command('make-admin')
@click.argument('email')
@with_appcontext
def make_admin(email):
    try:
        service.promote(email)
    except ParkingError as error:
        raise click.ClickException(str(error))
    click.echo('Admin role granted.')

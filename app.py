from models import Users, Driver_location, Drivers, Passengers, Trips, Vehicles, Reviews, Payments
from peewee import fn
from geopy.distance import geodesic
import logging
import geopy
from peewee import IntegrityError

logging.basicConfig(
    level=logging.DEBUG,
    filename='cab.log',
    format='%(message)s - %(filename)s - %(asctime)s - %(levelname)s'
)


def calculate_distance(lat1, long1, lat2, long2):
    point1 = (lat1, long1)
    point2 = (lat2, long2)
    # فاصله واقعی روی کره زمین رو محاسبه میکنه
    return geodesic(point1, point2).kilometers


def calculate_price(distance_km):
    rate_per_km = 10000
    min_price = 20000
    price = distance_km*rate_per_km
    if price < min_price:
        return int(min_price)
    else:
        return int(price)


def main():
    while True:
        print('--------main menu--------')
        print('1- insert')
        print('2- delete')
        print('3- update')
        print('4- show')
        print('5- search')
        print('6- extra method(location and trips)')
        print('7- extra method(money)')
        print('8- exit')
        try:
            option = int(input('enter 1...7:'))
        except ValueError:
            print('error! please enter a number.')
            continue
        if option == 1:
            insert_menu()
        elif option == 2:
            delete_menu()
        elif option == 3:
            update_menu()
        elif option == 4:
            show_menu()
        elif option == 5:
            search_menu()
        elif option == 6:
            extra_menu()
        elif option == 7:
            show_money()
        elif option == 8:
            print('finished')
            break
        else:
            print('error!')


def insert_menu():
    while True:
        print('--------Insert menu--------')
        print('1- insert_user')
        print('2- insert_driver')
        print('3- insert_passenger')
        print('4- insert_vehicle')
        print('5- insert_driver_location')
        print('6- insert_trip')
        print('7- insert_payment')
        print('8- insert_review')
        print('9-back to main menu')
        try:
            option = int(input('enter 1...9:'))
        except ValueError:
            print('error! please enter a number.')
            continue
        if option == 1:
            try:
                fullname = input('enter full name:')
                phone = input('enter phone:')
                if not phone.isdigit():
                    print('phone must be number!')
                    continue
                u = Users(fullname=fullname, phone=phone)
                u.save()
                print('user saved successfully.')
                logging.info(
                    f'user record with full name:{fullname} and phone number:{phone} saved.')
            except IntegrityError:
                print('youre phone number already exists!')
        elif option == 2:
            try:
                user_id_input = input('enter user id: ')
                if not user_id_input.isdigit():
                    print('user id must be a number')
                    continue
                user_id = int(user_id_input)

                if not Users.select().where(Users.id == user_id).exists():
                    print('No user with this id')
                    continue

                rating_input = input('enter rating (1-5): ')
                if rating_input == '':
                    print('Rating cannot be empty')
                    continue
                try:
                    rating = float(rating_input)
                    if 1 > rating or rating > 5:
                        print('Rating must be between 1 and 5')
                        continue
                except ValueError:
                    print('Invalid number for rating')
                    continue

                status = input('enter status (active/inactive/busy): ')
                if status not in ('active', 'busy', 'inactive'):
                    status = 'inactive'

                d = Drivers(rating=rating, status=status, user_id=user_id)
                d.save()
                print('Driver saved successfully')
                logging.info(
                    f'Driver added for user_id {user_id} with rating {rating}')

            except IntegrityError:
                print(f'Error!')
                logging.error(f'Error in insert driver!')
        elif option == 3:
            try:
                user_id_input = input('enter user id: ')
                if not user_id_input.isdigit():
                    print('user id must be a number')
                    continue
                user_id = int(user_id_input)

                if not Users.select().where(Users.id == user_id).exists():
                    print('No user with this id')
                    continue

                credit_input = input('enter credit: ')
                if credit_input == '':
                    credit_input = 0.0
                try:
                    credit = float(credit_input)
                    if credit < 0:
                        print('credit must be upper than zero!')
                        continue
                except ValueError:
                    print('Invalid number for credit')
                    continue

                current_lat = input('enter current latitude:')
                if current_lat == '':
                    print('current latitude cannot be empty')
                    continue
                current_long = input('enter current longitude:')
                if current_long == '':
                    print('current longitude cannot be empty')
                    continue

                p = Passengers(credit=credit, current_lat=float(current_lat),
                               current_long=float(current_long), user_id=user_id)
                p.save()
                print('Passenger saved successfully')
                logging.info(
                    f'Passenger added for user_id {user_id} with credit {credit}')

            except IntegrityError:
                print(f'Error!')
                logging.error(f'Error in insert passenger!')
        elif option == 4:
            try:
                driver_id_input = input('enter driver id:')
                if not driver_id_input.isdigit():
                    print('driver id must be a number')
                    continue
                driver_id = int(driver_id_input)

                if not Drivers.select().where(Drivers.id == driver_id).exists():
                    print('No driver with this id')
                    continue

                model = input('enter vehicle model:')
                if model == '':
                    print('model cannot be empty')
                color = input('enter vehicle color:')
                if color == '':
                    print('color cannot be empty')
                plate = input('enter vehicle plate number:')
                if plate == '':
                    print('plate cannot be empty')

                v = Vehicles(driver_id=driver_id, model=model,
                             color=color, plate=plate)
                v.save()
                print('vehicle saved successfully')
                logging.info(
                    f'vehicle added for driver_id {driver_id} with plate {plate}')

            except IntegrityError:
                print(f'Error!')
                logging.error(f'Error in insert vehicle!')
        elif option == 5:
            try:
                driver_id_input = input('enter driver id:')
                if not driver_id_input.isdigit():
                    print('driver id must be a number')
                    continue
                driver_id = int(driver_id_input)

                if not Drivers.select().where(Drivers.id == driver_id).exists():
                    print('No driver with this id')
                    continue

                latitude = input('enter latitude:')
                if latitude == '':
                    print('latitude cannot be empty')
                longitude = input('enter longitude:')
                if longitude == '':
                    print('longitude cannot be empty')

                dl = Driver_location(driver_id=driver_id,
                                     latitude=float(latitude), longitude=float(longitude))
                dl.save()
                print('driver location saved successfully')
                logging.info(
                    f'driver location added for driver_id {driver_id}')

            except IntegrityError:
                print(f'Error!')
                logging.error(f'Error in insert driver location!')
        elif option == 6:
            try:
                driver_id_input = input('enter driver id:')
                if not driver_id_input.isdigit():
                    print('driver id must be a number')
                    continue
                driver_id = int(driver_id_input)

                if not Drivers.select().where(Drivers.id == driver_id).exists():
                    print('No driver with this id')
                    continue

                passenger_id_input = input('enter passenger id:')
                if not passenger_id_input.isdigit():
                    print('driver id must be a number')
                    continue
                passenger_id = int(passenger_id_input)

                if not Passengers.select().where(Passengers.id == passenger_id).exists():
                    print('No passenger with this id')
                    continue

                start_lat = input('enter start latitude:')
                if start_lat == '':
                    print('start latitude cannot be empty')
                start_long = input('enter start longitude:')
                if start_long == '':
                    print('start longitude cannot be empty')

                end_lat = input('enter end latitude:')
                if end_lat == '':
                    print('end latitude cannot be empty')
                end_long = input('enter end longitude:')
                if end_long == '':
                    print('end longitude cannot be empty')

                t = Trips(driver_id=driver_id, passenger_id=passenger_id, start_lat=float(start_lat),
                          start_long=float(start_long), end_lat=float(end_lat), end_long=float(end_long))
                t.save()
                print('trip saved successfully')
                logging.info(
                    f'trip added for driver_id {driver_id} and passenger_id{passenger_id}')

            except IntegrityError:
                print(f'Error!')
                logging.error(f'Error in insert trip!')
        elif option == 7:
            try:
                trip_id_input = input('enter trip id:')
                if not trip_id_input.isdigit():
                    print('trip id must be a number')
                    continue
                trip_id = int(trip_id_input)
                if not Trips.select().where(Trips.id == trip_id).exists():
                    print('No trip with this id')
                    continue

                amount_input = input('enter amount: ')
                if amount_input == '':
                    amount_input = 0.0
                try:
                    amount = float(amount_input)
                    if amount < 0:
                        print('amount must be upper than zero!')
                        continue
                except ValueError:
                    print('Invalid number for amount')
                    continue

                method = input('enter method(cash,card):')
                if method == '':
                    method = 'cash'
                status = input(
                    'enter status (pending/completed/failed) enter for pending:')
                if status == '':
                    status = 'pending'

                pa = Payments(trip_id=trip_id, amount=amount,
                              method=method, status=status)
                pa.save()
                print('payment saved successfully')
                logging.info(
                    f'payment added for trip_id {trip_id}')

            except IntegrityError:
                print(f'Error!')
                logging.error(f'Error in insert payment!')

        elif option == 8:
            try:
                trip_id_input = input('enter trip id:')
                if not trip_id_input.isdigit():
                    print('trip id must be a number')
                    continue
                trip_id = int(trip_id_input)
                if not Trips.select().where(Trips.id == trip_id).exists():
                    print('No trip with this id')
                    continue
                user_id_input = input('enter user id: ')
                if not user_id_input.isdigit():
                    print('user id must be a number')
                    continue
                user_id = int(user_id_input)

                if not Users.select().where(Users.id == user_id).exists():
                    print('No user with this id')
                    continue
                rating_input = input('enter rating (1-5): ')
                if rating_input == '':
                    print('Rating cannot be empty')
                    continue
                try:
                    rating = float(rating_input)
                    if rating < 1 or rating > 5:
                        print('Rating must be between 1 and 5')
                        continue
                except ValueError:
                    print('Invalid number for rating')
                    continue
                comment = input('enter comment:')
                r = Reviews(trip_id=trip_id, user_id=user_id,
                            rating=rating, comment=comment)
                r.save()
                print('reviews saved successfully')
                logging.info(
                    f'reviews added for trip_id {trip_id} and user_id{user_id}')

            except IntegrityError:
                print(f'Error!')
                logging.error(f'Error in insert reviews!')
        elif option == 9:
            break
        else:
            print('error!')


def delete_menu():
    while True:
        print('--------delete menu--------')
        print('1- delete_user')
        print('2- delete_driver')
        print('3- delete_passenger')
        print('4- delete_vehicle')
        print('5- delete_trip')
        print('6- delete_payment')
        print('7-back to main menu')
        try:
            option = int(input('enter 1...7:'))
        except ValueError:
            print('error! please enter a number.')
            continue
        if option == 1:
            uid = int(input('enter user Id:'))
            user = Users.get_or_none(Users.id == uid)
            if user:
                user.delete_instance(recursive=True)
                print(f'user with id{uid} was deleted')
            else:
                print(f'user with id{uid} not found')
        elif option == 2:
            did = int(input('enter driver Id:'))
            driver = Drivers.get_or_none(Drivers.id == did)
            if driver:
                driver.delete_instance(recursive=True)
                print(f'driver with id{did} was deleted')
            else:
                print(f'driver with id{did} not found')
        elif option == 3:
            pid = int(input('enter passenger Id:'))
            passenger = Passengers.get_or_none(Passengers.id == pid)
            if passenger:
                passenger.delete_instance(recursive=True)
                print(f'passenger with id{pid} was deleted')
            else:
                print(f'passenger with id{pid} not found')
        elif option == 4:
            vid = int(input('enter vehicle Id:'))
            vehicle = Vehicles.get_or_none(Vehicles.id == vid)
            if vehicle:
                vehicle.delete_instance(recursive=True)
                print(f'vehicle with id{vid} was deleted')
            else:
                print(f'vehicle with id{vid} not found')
        elif option == 5:
            tid = int(input('enter trip Id:'))
            trip = Trips.get_or_none(Trips.id == tid)
            if trip:
                trip.delete_instance(recursive=True)
                print(f'trip with id{tid} was deleted')
            else:
                print(f'trip with id{tid} not found')
        elif option == 6:
            paid = int(input('enter payment Id:'))
            payment = Payments.get_or_none(Payments.id == paid)
            if payment:
                payment.delete_instance(recursive=True)
                print(f'payment with id{paid} was deleted')
            else:
                print(f'payment with id{paid} not found')
        elif option == 7:
            break
        else:
            print('error!')


def show_menu():
    while True:
        print('--------show menu--------')
        print('1- show_user')
        print('2- show_driver')
        print('3- show_passenger')
        print('4- show_vehicle')
        print('5- show_trip')
        print('6- show_payment')
        print('7- show_review')
        print('8- show_available_drivers')
        print('9- show_trips_by_passenger')
        print('10- show_trips_by_driver')
        print('11- back to main menu')
        try:
            option = int(input('enter 1...11:'))
        except ValueError:
            print('error! please enter a number.')
            continue
        if option == 1:
            for u in Users.select():
                print(u.id, u.fullname, u.phone, u.created_date)
        elif option == 2:
            for d in Drivers.select().join(Users):
                print(d.id, d.user.fullname, d.user.phone, d.rating, d.status)
        elif option == 3:
            for p in Passengers.select().join(Users):
                print(p.id, p.user.fullname, p.user.phone,
                      p.credit, p.current_lat, p.current_long)
        elif option == 4:
            for v in Vehicles.select().join(Drivers).join(Users):
                print(v.id, v.driver.user.fullname, v.model, v.color, v.plate)
        elif option == 5:
            for t in Trips.select():
                print(t.id, t.driver.id, t.passenger.id, t.start_lat, t.start_long,
                      t.end_lat, t.end_long, t.status, t.price, t.created_date)
        elif option == 6:
            for p in Payments.select().join(Trips):
                print(p.id, p.trip.id, p.amount, p.method, p.status)
        elif option == 7:
            for r in Reviews.select():
                print(r.id, r.trip.id, r.user.id, r.rating, r.comment)
        elif option == 8:
            driver = Drivers.select().where(Drivers.status == 'active')
            for d in driver:
                last_loc = Driver_location.select().where(Driver_location.driver == d).order_by(
                    Driver_location.last_update.desc()).first()
                print(d.id, d.user.fullname, d.rating,
                      last_loc.latitude if last_loc else None,
                      last_loc.longitude if last_loc else None)
        elif option == 9:
            pid = int(input('enter passenger id:'))
            for t in Trips.select().where(Trips.passenger == pid):
                print(t.id, t.driver.id, t.start_lat, t.start_long,
                      t.end_lat, t.end_long, t.status, t.price, t.created_date)
        elif option == 10:
            did = int(input('enter driver id:'))
            for t in Trips.select().where(Trips.driver == did):
                print(t.id, t.passenger.id, t.start_lat, t.start_long,
                      t.end_lat, t.end_long, t.status, t.price, t.created_date)
        elif option == 11:
            break
        else:
            print('error!')


def update_menu():
    while True:
        print('--------update menu--------')
        print('1- update_user')
        print('2- update_driver_status')
        print('3- update_driver_rating')
        print('4- update_passenger_credit')
        print('5- update_passenger_location')
        print('6- update_vehicle')
        print('7- update_review')
        print('8- update_trip_end_location')
        print('9- update_trip_status')
        print('10- update_payment_status')
        print('11-back to main menu')
        try:
            option = int(input('enter 1...11:'))
        except ValueError:
            print('error! please enter a number.')
        if option == 1:
            uid = int(input('enter user id:'))
            user = Users.get_or_none(Users.id == uid)
            if user:
                try:
                    newfullname = input('enter new full name:')
                    if newfullname:
                        user.fullname = newfullname
                    newphone = input('enter new phone:')
                    if newphone:
                        if not newphone.isdigit():
                            print('phone must be number!')
                            continue
                        user.phone = newphone
                    user.save()
                    print('user updated successfully.')
                    logging.info(
                        f'user record with new full name:{newfullname} and new phone number:{newphone} updated.')
                except IntegrityError:
                    print('youre phone number already exists!')
            else:
                print('user not found')
        elif option == 2:
            did = int(input('enter driver id:'))
            driver = Drivers.get_or_none(Drivers.id == did)
            if driver:
                try:
                    new_status = input(
                        'enter new status (active/inactive/busy): ')
                    if new_status:
                        if new_status not in ('active', 'inactive', 'busy'):
                            new_status = 'inactive'
                        driver.status = new_status
                        driver.save()
                    print('Driver updated successfully')
                    logging.info(
                        f'Driver updated with new status {new_status}')

                except IntegrityError:
                    print(f'Error!')
                    logging.error(f'Error in updated driver!')
            else:
                print('no driver found')
        elif option == 3:
            did = int(input('enter driver id:'))
            driver = Drivers.get_or_none(Drivers.id == did)
            if driver:
                try:
                    new_rating_input = input('enter rating (1-5): ')
                    if new_rating_input:
                        if new_rating_input == '':
                            print('Rating cannot be empty')
                            continue
                        try:
                            rating = float(new_rating_input)
                            if rating < 1 or rating > 5:
                                print('Rating must be between 1 and 5')
                                continue
                        except ValueError:
                            print('Invalid number for rating')
                            continue
                        driver.rating = float(new_rating_input)
                        driver.save()
                    print('Driver updated successfully')
                    logging.info(
                        f'Driver updated with new rating {new_rating_input}')

                except IntegrityError:
                    print(f'Error!')
                    logging.error(f'Error in updated driver!')
            else:
                print('no driver found')
        elif option == 4:
            pid = int(input('enter passenger id:'))
            passenger = Passengers.get_or_none(Passengers.id == pid)
            if passenger:
                try:
                    credit_input = input('enter new credit: ')
                    if credit_input:
                        if credit_input == '':
                            credit_input = 0.0
                            continue
                        try:
                            credit = float(credit_input)
                            if credit < 0:
                                print('credit must be upper than zero!')
                                continue
                        except ValueError:
                            print('Invalid number for credit')
                            continue
                        passenger.credit = float(credit_input)
                        passenger.save()
                    print('Passenger updated successfully')
                    logging.info(
                        f'Passenger updated with new credit {credit_input}')

                except IntegrityError:
                    print(f'Error!')
                    logging.error(f'Error in update passenger!')
            else:
                print('no passenger found')
        elif option == 5:
            pid = int(input('enter passenger id:'))
            passenger = Passengers.get_or_none(Passengers.id == pid)
            if passenger:
                try:
                    current_lat = input('enter new current latitude:')
                    if current_lat:
                        if current_lat == '':
                            print('current latitude cannot be empty')
                            continue
                        passenger.current_lat = float(current_lat)
                    current_long = input('enter new current longitude:')
                    if current_long:
                        if current_long == '':
                            print('current longitude cannot be empty')
                            continue
                        passenger.current_long = float(current_long)
                    passenger.save()

                    print('Passenger updated successfully')
                    logging.info(
                        f'Passenger updated with new locatin {current_lat},{current_long}')

                except IntegrityError:
                    print(f'Error!')
                    logging.error(f'Error in update passenger!')
            else:
                print('no passenger found')
        elif option == 6:
            vid = int(input('enter vehicle code:'))
            veh = Vehicles.get_or_none(Vehicles.id == vid)
            if veh:
                model = input('enter new vehicle model:')
                if model:
                    if model == '':
                        print('model cannot be empty')
                    veh.model = model
                veh.save()
                color = input('enter new vehicle color:')
                if color:
                    if color == '':
                        print('color cannot be empty')
                    veh.color = color
                veh.save()
                plate = input('enter new vehicle plate number:')
                if plate:
                    if plate == '':
                        print('plate cannot be empty')
                    veh.plate = plate
                try:
                    veh.save()
                except IntegrityError:
                    print('this plate already exists.')
                    logging.error(f'Error in update vehicle!')
                print('vehicle updated successfully')
                logging.info(
                    f'vehicle updated with new plate {plate},new model{model},new color{color}')
            else:
                print('no vehicle found')
        elif option == 7:
            rid = int(input('enter review code:'))
            rev = Reviews.get_or_none(Reviews.id == rid)
            if rev:
                rating_input = input('enter new rating (1-5): ')
                if rating_input:
                    if rating_input == '':
                        print('Rating cannot be empty')
                        continue
                    rating = float(rating_input)
                    if rating < 1 or rating > 5:
                        print('Rating must be between 1 and 5')
                        continue
                    rev.rating = float(rating_input)
                    rev.save()

                comment = input('enter new comment:')
                if comment:
                    rev.comment = comment
                    rev.save()

                print('reviews updated successfully')
                logging.info(
                    f'reviews updated for new rating {rating_input} and new comment{comment}')
            else:
                print('no review found')
        elif option == 8:
            tid = int(input('enter trip code:'))
            trip = Trips.get_or_none(Trips.id == tid)
            if trip:
                end_lat_str = input(
                    'enter new end latitude:')
                if end_lat_str != '':
                    trip.end_lat = float(end_lat_str)

                end_long_str = input(
                    'enter new end longitude:')
                if end_long_str != '':
                    trip.end_long = float(end_long_str)

                trip.save()
                print('trip end location updated successfully')
                logging.info(
                    f'trips updated for new end_lat{end_lat_str} and new end_long{end_long_str}')
            else:
                print('no trip found')

        elif option == 9:
            tid = int(input('enter trip code:'))
            trip = Trips.get_or_none(Trips.id == tid)
            if trip:
                new_status = input(
                    'enter new staus(requested,accepted,started,completed,cancelled):')
                if new_status:
                    if new_status not in ('requested', 'accepted', 'started', 'completed', 'cancelled'):
                        new_status = 'requested'
                    trip.status = new_status
                    trip.save()

                print('trips updated successfully')
                logging.info(
                    f'trips updated for new staus{new_status}')
            else:
                print('no trip found')
        elif option == 10:
            paid = int(input('enter payment code:'))
            pay = Payments.get_or_none(Payments.id == paid)
            if pay:
                new_status = input(
                    'enter new status(pending,completed,failed):')
                if new_status:
                    if new_status not in ('pending', 'completed', 'failed'):
                        new_status = 'pending'
                    pay.status = new_status
                    pay.save()

                print('payments updated successfully')
                logging.info(
                    f'payments updated for new staus{new_status}')
            else:
                print('no payments found')
        elif option == 11:
            break
        else:
            print('error!')


def search_menu():
    while True:
        print('--------search menu--------')
        print('1- search_user')
        print('2- search_driver')
        print('3- search_user_by_phone')
        print('4- search_passenger')
        print('5- search_vehicle')
        print('6- search_vehicle_by_plate')
        print('7- search_trip')
        print('8- search_payment')
        print('9- search_review')
        print('10- search_driver_last_location')
        print('11- back to main menu')
        try:
            option = int(input('enter 1...11:'))
        except ValueError:
            print('error! please enter a number.')
            continue
        if option == 1:
            uid = int(input('enter user id:'))
            u = Users.get_or_none(Users.id == uid)
            if u:
                print(u.id, u.fullname, u.phone, u.created_date)
            else:
                print('no user found!')
        elif option == 2:
            did = int(input('enter driver id:'))
            d = Drivers.get_or_none(Drivers.id == did)
            if d:
                print(d.id, d.user.fullname, d.user.phone, d.rating, d.status)
            else:
                print('no driver found!')
        elif option == 3:
            uid = input('enter user phone:')
            u = Users.get_or_none(Users.phone == uid)
            if u:
                print(u.id, u.fullname, u.phone, u.created_date)
        elif option == 4:
            pid = int(input('enter Passenger id:'))
            p = Passengers.get_or_none(Passengers.id == pid)
            if p:
                print(p.id, p.user.fullname, p.user.phone,
                      p.credit, p.current_lat, p.current_long)
            else:
                print('no passenger found!')
        elif option == 5:
            vid = int(input('enter Vehicle id:'))
            v = Vehicles.get_or_none(Vehicles.id == vid)
            if v:
                print(v.id, v.driver.user.fullname, v.model, v.color, v.plate)
            else:
                print('no vehicle found!')
        elif option == 6:
            vid = input('enter Vehicle plate:')
            v = Vehicles.get_or_none(Vehicles.plate == vid)
            if v:
                print(v.id, v.driver.user.fullname, v.model, v.color, v.plate)
            else:
                print('no vehicle found!')
        elif option == 7:
            tid = int(input('enter Trip id:'))
            t = Trips.get_or_none(Trips.id == tid)
            if t:
                print(t.id, t.driver.id, t.passenger.id, t.start_lat, t.start_long,
                      t.end_lat, t.end_long, t.status, t.price, t.created_date)
            else:
                print('no Trip found!')
        elif option == 8:
            paid = int(input('enter Payment id:'))
            p = Payments.get_or_none(Payments.id == paid)
            if p:
                print(p.id, p.trip.id, p.amount, p.method, p.status)
            else:
                print('no payment found!')
        elif option == 9:
            rid = int(input('enter Review id:'))
            r = Reviews.get_or_none(Reviews.id == rid)
            if r:
                print(r.id, r.trip.id, r.user.id, r.rating, r.comment)
            else:
                print('no review found!')
        elif option == 10:
            did = int(input('enter driver id:'))
            last_loc = Driver_location.select().where(Driver_location.driver == did).order_by(
                Driver_location.last_update.desc()).first()
            if last_loc:
                print(last_loc.id, last_loc.driver.id, last_loc.last_update,
                      last_loc.latitude,
                      last_loc.longitude)
            else:
                print('no location found!')
        elif option == 11:
            break
        else:
            print('error!')


def extra_menu():
    while True:
        print('--------extra menu--------')
        print('1- find_nearby_drivers')
        print('2- request_trip(select driver by system)')
        print('3- completed_trip(give end location to system)')
        print('4- calculate_distance between two points(driver and passenger)')
        print('5- back to main menu')
        try:
            option = int(input('enter 1...5:'))
        except ValueError:
            print('error! please enter a number.')
        if option == 1:
            lat = float(input('enter your latitude:'))
            long = float(input('enter your longitude:'))
            radius = input('enter radius in km(enter for 5):')
            radius = float(radius) if radius else 5.0
            active_drivers = Drivers.select().where(Drivers.status == 'active')
            nearby = []
            for d in active_drivers:
                last_loc = Driver_location.select().where(Driver_location.driver == d).order_by(
                    Driver_location.last_update.desc()).first()
                if last_loc:
                    dist = calculate_distance(
                        lat, long, last_loc.latitude, last_loc.longitude)
                    if dist <= radius:
                        nearby.append((d.id, d.rating, dist))
            if nearby:
                print(f'found{len(nearby)} nearby drivers.')
                for dr in nearby:
                    print(
                        f'driver id:{dr[0]},rating:{dr[1]},distance:{dr[2]}km')
            else:
                print('no driver found!')
        elif option == 2:
            passenger_id = int(input('enter passenger id:'))
            passenger = Passengers.get_or_none(Passengers.id == passenger_id)
            if not passenger:
                print('passenger not found!')
                continue

            start_lat = float(input('enter start latitude:'))
            start_long = float(input('enter start longitude:'))
            # به روز کردن لوکیشن مسافر
            passenger.current_lat = start_lat
            passenger.current_long = start_long
            passenger.save()
            # پیدا کردن راننده نزدیک
            active_driver = Drivers.select().where(Drivers.status == 'active')
            best_driver = None
            best_dist = float('inf')
            for d in active_driver:
                last_loc = Driver_location.select().where(Driver_location.driver == d).order_by(
                    Driver_location.last_update.desc()).first()
                if last_loc:
                    dist = calculate_distance(
                        start_lat, start_long, last_loc.latitude, last_loc.longitude)
                    if dist < best_dist:
                        best_dist = dist
                        best_driver = d
            if not best_driver:
                print('no active driver!')
                continue
            # ثبت سفر
            trip = Trips.create(driver=best_driver, passenger=passenger,
                                start_lat=start_lat, start_long=start_long, status='requested')
            # مشغول کردن راننده
            best_driver.status = 'busy'
            best_driver.save()
            print(f'trip:{trip.id}created with driver:{best_driver.id}')
        elif option == 3:
            trip_id = int(input('enter trip id:'))
            trip = Trips.get_or_none(Trips.id == trip_id)
            if not trip:
                print('no trip found.')
                continue
            end_lat = float(input('enter end latitude:'))
            end_long = float(input('enter end longitude:'))
            # محاسبه قیمت و مسافت
            dist = calculate_distance(
                trip.start_lat, trip.start_long, end_lat, end_long)
            price = calculate_price(dist)
            trip.end_lat = end_lat
            trip.end_long = end_long
            trip.status = 'completed'
            trip.price = price
            trip.save()
            # اکتیو کردن راننده
            driver = trip.driver
            driver.status = 'active'
            driver.save()
            print(
                f'trip:{trip.id}completed, with distance:{dist}km , price:{price}T')
        elif option == 4:
            lat1 = float(input('enter first latitude:'))
            long1 = float(input('enter first longitude:'))
            lat2 = float(input('enter second latitude:'))
            long2 = float(input('enter second longitude:'))
            dist = calculate_distance(lat1, long1, lat2, long2)
            print(f'distance:{dist}km')
        elif option == 5:
            break
        else:
            print('error!')


def show_money():
    while True:
        print('----------show money--------------')
        print('1- totall money from all trip')
        print('2- totall money for one driver')
        print('3- back to main menu')
        try:
            option = int(input('enter 1...3:'))
        except ValueError:
            print('error! please enter a number.')
            continue
        if option == 1:
            total = (Trips.select(fn.SUM(Trips.price).alias('total')
                                  ).where(Trips.status == 'completed').scalar())
            if total:
                print(f'total money:{total}')
            else:
                print('no money!')
        elif option == 2:
            driver_id = int(input('enter driver id:'))
            total = (Trips.select(fn.SUM(Trips.price).alias('total')).where((Trips.driver == driver_id) &
                                                                            (Trips.status == "completed")).scalar())
            if total:
                print(f'total money:{total} for driver:{driver_id}')
            else:
                print('no money!')
        elif option == 3:
            break
        else:
            print('error!')


if __name__ == "__main__":
    main()

from fastapi import FastAPI, HTTPException, Depends
from typing import List
from app.database import get_connection
from app.schemas import UserCreate, UserResponse, DestinationCreate, DestinationResponse, TourCreate, TourResponse, BookingCreate, BookingResponse
import psycopg2.extras

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Simple Travel API"}

# --- USER ROUTES ---

@app.post("/users/", response_model=UserResponse)
def create_user(user: UserCreate):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    try:
        cur.execute(
            "INSERT INTO users (email, password, name) VALUES (%s, %s, %s) RETURNING id, email, name",
            (user.email, user.password, user.name)
        )
        new_user = cur.fetchone()
        conn.commit()
        return new_user
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=400, detail=str(e))
    finally:
        cur.close()
        conn.close()

@app.get("/users/", response_model=List[UserResponse])
def get_users():
    conn = get_connection()
    cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    try:
        cur.execute("SELECT id, email, name FROM users")
        users = cur.fetchall()
        return users
    finally:
        cur.close()
        conn.close()

# --- DESTINATION ROUTES ---

@app.post("/destinations/", response_model=DestinationResponse)
def create_destination(dest: DestinationCreate):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    try:
        cur.execute(
            "INSERT INTO destinations (name, location) VALUES (%s, %s) RETURNING id, name, location",
            (dest.name, dest.location)
        )
        new_dest = cur.fetchone()
        conn.commit()
        return new_dest
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=400, detail=str(e))
    finally:
        cur.close()
        conn.close()

@app.get("/destinations/", response_model=List[DestinationResponse])
def get_destinations():
    conn = get_connection()
    cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    try:
        cur.execute("SELECT id, name, location FROM destinations")
        destinations = cur.fetchall()
        return destinations
    finally:
        cur.close()
        conn.close()

# --- TOUR ROUTES ---

@app.post("/tours/", response_model=TourResponse)
def create_tour(tour: TourCreate):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    try:
        cur.execute(
            "INSERT INTO tours (title, price, destination_id) VALUES (%s, %s, %s) RETURNING id, title, price, destination_id",
            (tour.title, tour.price, tour.destination_id)
        )
        new_tour = cur.fetchone()
        conn.commit()
        return new_tour
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=400, detail=str(e))
    finally:
        cur.close()
        conn.close()

@app.get("/tours/", response_model=List[TourResponse])
def get_tours():
    conn = get_connection()
    cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    try:
        cur.execute("SELECT id, title, price, destination_id FROM tours")
        tours = cur.fetchall()
        return tours
    finally:
        cur.close()
        conn.close()

# --- BOOKING ROUTES ---

@app.post("/bookings/", response_model=BookingResponse)
def create_booking(booking: BookingCreate):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    try:
        cur.execute(
            "INSERT INTO bookings (user_id, tour_id) VALUES (%s, %s) RETURNING id, user_id, tour_id, booking_date",
            (booking.user_id, booking.tour_id)
        )
        new_booking = cur.fetchone()
        conn.commit()
        return new_booking
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=400, detail=str(e))
    finally:
        cur.close()
        conn.close()

@app.get("/bookings/", response_model=List[BookingResponse])
def get_bookings():
    conn = get_connection()
    cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    try:
        cur.execute("SELECT id, user_id, tour_id, booking_date FROM bookings")
        bookings = cur.fetchall()
        return bookings
    finally:
        cur.close()
        conn.close()

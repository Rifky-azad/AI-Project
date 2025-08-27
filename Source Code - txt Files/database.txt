import sqlite3

def create_connection():
    """
    Create a database connection.
    Returns:
    sqlite3.Connection: The connection object.
    """
    connection = sqlite3.connect('travelmate.db')
    return connection


def create_tables():
    """
    Create necessary tables for TravelMate.
    """
    connection = create_connection()
    cursor = connection.cursor()

    # Create Destinations Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS destinations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            destination_name TEXT NOT NULL,
            country TEXT NOT NULL,
            description TEXT NOT NULL,
            popular_attractions TEXT NOT NULL,
            UNIQUE(destination_name, country)
        )
    ''')

    # Create Flights Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS flights (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            origin TEXT NOT NULL,
            destination TEXT NOT NULL,
            date TEXT NOT NULL,
            price TEXT NOT NULL,
            airline TEXT NOT NULL,
            status TEXT NOT NULL,
            UNIQUE(origin, destination, date, airline)
        )
    ''')

    # Create Hotels Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS hotels (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hotel_name TEXT NOT NULL,
            city TEXT NOT NULL,
            rating TEXT NOT NULL,
            price_per_night TEXT NOT NULL,
            amenities TEXT NOT NULL,
            UNIQUE(hotel_name, city)
        )
    ''')

    # Create Weather Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS weather (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT NOT NULL,
            date TEXT NOT NULL,
            temperature TEXT NOT NULL,
            condition TEXT NOT NULL,
            wind_speed TEXT NOT NULL,
            humidity TEXT NOT NULL,
            UNIQUE(city, date)
        )
    ''')

    connection.commit()
    connection.close()


def populate_tables():
    connection = create_connection()
    cursor = connection.cursor()

    # Populate Destinations Table
    destinations = [
        ('London', 'United Kingdom', 'Known for history and culture.', 'Big Ben, Tower of London, London Eye'),
        ('Tokyo', 'Japan', 'A blend of modern technology and tradition.', 'Tokyo Tower, Shibuya Crossing, Meiji Shrine'),
        ('Bali', 'Indonesia', 'Famous for beaches and temples.', 'Seminyak Beach, Uluwatu Temple, Mount Batur'),
        ('Paris', 'France', 'Known for art, fashion, and history.', 'Eiffel Tower, Louvre, Notre-Dame')
    ]
    cursor.executemany('''
        INSERT OR IGNORE INTO destinations (destination_name, country, description, popular_attractions)
        VALUES (?, ?, ?, ?)
    ''', destinations)

    # Populate other tables in a similar way
    flights = [
        ('New York', 'London', '2024-12-15', '500 USD', 'Delta', 'On time'),
        ('Paris', 'Tokyo', '2024-12-20', '600 USD', 'Air France', 'Delayed'),
        ('Bali', 'Tokyo', '2024-12-22', '400 USD', 'Garuda', 'On time')
    ]
    cursor.executemany('''
        INSERT OR IGNORE INTO flights (origin, destination, date, price, airline, status)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', flights)

    hotels = [
        ('The Ritz', 'London', '5 stars', '250 USD', 'Free WiFi, Breakfast included'),
        ('Shibuya Hotel', 'Tokyo', '4 stars', '150 USD', 'Free WiFi, Breakfast included'),
        ('Seminyak Suites', 'Bali', '5 stars', '200 USD', 'Pool, Free Breakfast, Beachfront')
    ]
    cursor.executemany('''
        INSERT OR IGNORE INTO hotels (hotel_name, city, rating, price_per_night, amenities)
        VALUES (?, ?, ?, ?, ?)
    ''', hotels)

    weather = [
        ('London', '2024-12-01', '10°C', 'Rainy', '15 km/h', '85%'),
        ('Tokyo', '2024-12-01', '20°C', 'Clear', '5 km/h', '60%'),
        ('Bali', '2024-12-01', '28°C', 'Sunny', '10 km/h', '70%')
    ]
    cursor.executemany('''
        INSERT OR IGNORE INTO weather (city, date, temperature, condition, wind_speed, humidity)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', weather)

    connection.commit()
    connection.close()

# Initialize database
create_tables()
populate_tables()

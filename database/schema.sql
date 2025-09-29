CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    surname TEXT NOT NULL,
    name TEXT NOT NULL,
    patronymic TEXT DEFAULT '',
    gender TEXT CHECK(gender IN ('Male', 'Female')) NOT NULL,
    birthday DATE NOT NULL,
    citizenship TEXT NOT NULL,
    document_series TEXT NOT NULL,
    document_number TEXT NOT NULL,
    email TEXT DEFAULT NULL UNIQUE,
    UNIQUE(document_series, document_number)
);

CREATE TABLE IF NOT EXISTS trains (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    departure_station TEXT NOT NULL,
    arrival_station TEXT NOT NULL,
    departure_time DATETIME NOT NULL,
    arrival_time DATETIME NOT NULL,
    duration INT GENERATED ALWAYS AS ((julianday(arrival_time) - julianday(departure_time)) * 24 * 60) VIRTUAL,
    price_per_km REAL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS carriages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT CHECK(type IN ('СВ', 'Купе', 'Плацкарт')) NOT NULL,
    number INTEGER NOT NULL,
    train_id INTEGER REFERENCES trains(id) ON DELETE CASCADE,
    UNIQUE(number, train_id)
);

CREATE TABLE IF NOT EXISTS places (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    number INTEGER NOT NULL,
    carriage_id INTEGER REFERENCES carriages(id) ON DELETE CASCADE,
    UNIQUE(number, carriage_id)
);

CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
    passenger_surname TEXT NOT NULL,
    passenger_name TEXT NOT NULL,
    passenger_gender TEXT NOT NULL,
    passenger_birthday TEXT NOT NULL,
    document_series TEXT NOT NULL,
    document_number TEXT NOT NULL,
    train_id INTEGER REFERENCES trains(id) ON DELETE SET NULL,
    carriage_id INTEGER REFERENCES carriages(id) ON DELETE SET NULL,
    place_id INTEGER REFERENCES places(id) ON DELETE SET NULL,
    privilege TEXT NOT NULL,
    insurance BOOLEAN NOT NULL,
    base_fare REAL NOT NULL,
    vat_rate REAL NOT NULL,
    final_price REAL NOT NULL
);

CREATE INDEX idx_trains_departure ON trains(departure_time);
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_tickets_train ON tickets(train_id);
CREATE INDEX idx_tickets_user ON tickets(user_id);
CREATE INDEX idx_places_carriage ON places(carriage_id);
CREATE DATABASE IF NOT EXISTS tourism CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE tourism;
CREATE TABLE clients (client_id INT AUTO_INCREMENT PRIMARY KEY, full_name VARCHAR(150) NOT NULL, phone VARCHAR(30));
CREATE TABLE destinations (destination_id INT AUTO_INCREMENT PRIMARY KEY, country VARCHAR(100) NOT NULL, city VARCHAR(100) NOT NULL);
CREATE TABLE services (service_id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(150) NOT NULL, price DECIMAL(10,2) NOT NULL CHECK (price >= 0));
CREATE TABLE tours (tour_id INT AUTO_INCREMENT PRIMARY KEY, title VARCHAR(150) NOT NULL, destination_id INT NOT NULL, price DECIMAL(10,2) NOT NULL CHECK (price >= 0), FOREIGN KEY (destination_id) REFERENCES destinations(destination_id));
CREATE TABLE bookings (booking_id INT AUTO_INCREMENT PRIMARY KEY, client_id INT NOT NULL, tour_id INT NOT NULL, service_id INT NOT NULL, departure_date DATE NOT NULL, persons INT NOT NULL CHECK (persons > 0), FOREIGN KEY (client_id) REFERENCES clients(client_id), FOREIGN KEY (tour_id) REFERENCES tours(tour_id), FOREIGN KEY (service_id) REFERENCES services(service_id));

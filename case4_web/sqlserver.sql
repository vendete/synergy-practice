CREATE TABLE dbo.tours (
    id INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
    title NVARCHAR(150) NOT NULL,
    destination NVARCHAR(100) NOT NULL,
    price INT NOT NULL CHECK (price >= 0)
);

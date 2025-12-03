# PotBot

Folders:
- `/backend`, Go backend server that handles HTTPS requests and communicates with a mysql database.
- `/frontend`, React app that is the webpage.
- `/firmware`, Python firmware that runs on the raspberry pi and communicates with the backend. 

## Running the app

### backend

```bash
cd backend
go mod tidy
go run .
```

The backend folder also requires a `.env` file that has contents in the format of `.env.template`.
This file contains some information about database credentials, and email credentials/config.

By default the server listens on `:8080`.

### frontend

For development:

```bash
cd frontend
npm install
npm start
```

The frontend runs on `http://localhost:3000` and expects the backend to be at `http://localhost:8080`. The frontend uses cookies to maintain session.

For deployment, I actually run `npm run build`, and the build the backend.
The backend will look at the build output of the frontend, and then serve those files.
The backend itself runs under the URL path `/api/...`.
See '`run_build.sh` to see what is done for deployment.

### firmware

```bash
cd firmware
python main.py
```

The firmware requires a `.env` file in the format of `.env.template`, 
which contains information about the plant's ID and secret, and the API URL.

I am running this with python 3.9 on the raspberry pi.

## Database

The backend will try to connect to a mysql database with a database named `potbot`.

The current schema is below (updated 2025 November 22), which is subject to change:

```
mysql> show tables;
+------------------+
| Tables_in_potbot |
+------------------+
| plant_logs       |
| plants           |
| users            |
+------------------+
3 rows in set (0.00 sec)

mysql> desc plant_logs;
+--------------+--------------+------+-----+---------+----------------+
| Field        | Type         | Null | Key | Default | Extra          |
+--------------+--------------+------+-----+---------+----------------+
| log_entry_id | int(11)      | NO   | PRI | NULL    | auto_increment |
| plant_id     | varchar(100) | NO   | MUL | NULL    |                |
| log_type     | varchar(100) | NO   |     | NULL    |                |
| log_time     | datetime     | NO   | MUL | NULL    |                |
| log_value    | double       | NO   |     | NULL    |                |
+--------------+--------------+------+-----+---------+----------------+
5 rows in set (0.03 sec)

mysql> desc plants;
+-------------------+--------------+------+-----+---------+----------------+
| Field             | Type         | Null | Key | Default | Extra          |
+-------------------+--------------+------+-----+---------+----------------+
| id                | int(11)      | NO   | PRI | NULL    | auto_increment |
| user_id           | int(11)      | YES  |     | NULL    |                |
| plant_id          | varchar(100) | NO   | UNI | NULL    |                |
| plant_type        | varchar(100) | YES  |     | NULL    |                |
| plant_secret_hash | varchar(255) | NO   |     | NULL    |                |
| plant_name        | varchar(100) | YES  |     | NULL    |                |
+-------------------+--------------+------+-----+---------+----------------+
6 rows in set (0.00 sec)

mysql> desc users;
+---------------+--------------+------+-----+---------+----------------+
| Field         | Type         | Null | Key | Default | Extra          |
+---------------+--------------+------+-----+---------+----------------+
| user_id       | int(11)      | NO   | PRI | NULL    | auto_increment |
| email         | varchar(255) | NO   | UNI | NULL    |                |
| password_hash | varchar(255) | NO   |     | NULL    |                |
| username      | varchar(50)  | YES  | UNI | NULL    |                |
+---------------+--------------+------+-----+---------+----------------+
4 rows in set (0.00 sec)

```

To back up the database:

```bash
mysqldump -u [uname] -p [db_name] > db_backup.sql
```

To recover from a sql dump file:

```bash
mysql -u [uname] -p [db_name] < db_backup.sql
```

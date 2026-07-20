import sqlite3
import os

DB_FILE = 'bhagsons.db'

def get_connection():
    return sqlite3.connect(DB_FILE)

def initialize_db():
    conn = get_connection()
    c = conn.cursor()

    # Create employee table
    c.execute("""
    CREATE TABLE IF NOT EXISTS employee(
        eCode VARCHAR(6) PRIMARY KEY,
        name VARCHAR(30) NOT NULL,
        fname VARCHAR(30) NOT NULL,
        DOA DATE NOT NULL,
        DOJPF DATE NOT NULL,
        DOJESI DATE,
        designation VARCHAR(20),
        UAN BIGINT,
        pfNo VARCHAR(12) NOT NULL,
        esicNo INT,
        gender CHAR(1) NOT NULL,
        DOB DATE NOT NULL,
        MOBno BIGINT NOT NULL,
        PANno VARCHAR(11),
        Aadharno BIGINT NOT NULL
    )
    """)

    # Create normalized attendance table
    c.execute("""
    CREATE TABLE IF NOT EXISTS attendance(
        attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,
        eCode VARCHAR(6) NOT NULL,
        date DATE NOT NULL,
        status VARCHAR(2) NOT NULL,
        FOREIGN KEY (eCode) REFERENCES employee(eCode),
        UNIQUE(eCode, date)
    )
    """)

    # Check if employee table is empty
    c.execute("SELECT COUNT(*) FROM employee")
    if c.fetchone()[0] == 0:
        # Insert seed data
        seed_data = [
            ('B001', 'Vinod Lakhani', 'L SH Moolchand Lakhani', '1987-10-01', '1994-10-01', None, 'Director', 100408378950, 'DL/16274/001', None, 'M', '1967-01-21', 9350043139, 'AAFPL3717J', 823878488972),
            ('B002', 'Sanjay Lakhani', 'L SH Moolchand Lakhani', '1987-10-01', '1994-10-01', None, 'Director', 100333613580, 'DL/16274/002', None, 'M', '1968-04-22', 9352200404, 'AABPL5677K', 918323207787),
            ('B003', 'Pramod Lakhani', 'L SH Moolchand Lakhani', '1994-10-01', '1994-10-01', None, 'Accountant', 100276845140, 'DL/16274/003', None, 'M', '1969-10-01', 9310043139, 'AAMPL4071A', 652669447203),
            ('B038', 'Ramjeet', 'SH Tribhuvan', '2008-04-24', '2008-04-24', '2008-04-24', 'Fitter', 100305914277, 'DL/16274/038', 1504798153, 'M', '1966-10-08', 7742513648, 'ANOPY2051N', 310189897295),
            ('B040', 'Jalaludeen', 'SH Rahimullah', '2009-12-18', '2009-12-18', '1975-09-15', 'Argon Welder', 100171869348, 'DL/16274/040', 1505063006, 'M', '1975-09-15', 8502813470, 'BBUPJ4810K', 394853663757),
            ('BECF46', 'Dalip Kumar', 'SH Jagdish', '2012-07-01', '2012-07-01', '2012-07-01', 'Helper', 100129422953, 'DL/16274/046', 1503961441, 'M', '1985-06-15', 8808950224, 'GBSPK4840M', 890703961835),
            ('BECF47', 'Kunwar Mohd', 'SH Mamura', '2012-07-12', '2012-07-12', '2012-07-12', 'Latheman', 100198956086, 'DL/16274/047', 1506853088, 'M', '1987-08-20', 7688921510, None, 439322144672),
            ('BECF48', 'Triloki', 'SH Ram Dhani', '2014-02-01', '2014-02-01', '2019-05-02', 'Polishman', 100012756447, 'DL/16274/048', 1507362793, 'M', '1968-11-15', 9950910875, 'AUUMPT5766E', 245399705079),
            ('BECF53', 'Ravindra', 'SH Jagdish', '2016-12-01', '2016-12-01', '2016-12-01', 'Argon Welder', 100311148946, 'DL/16274/053', 1505063007, 'M', '1990-07-10', 9784435850, 'DACPR7455B', 800011630639),
            ('BECF54', 'Pappu', 'SH Ram Chandra', '2017-04-01', '2017-04-01', '2017-04-01', 'Fitter', 100267097172, 'DL/16274/054', 1503961443, 'M', '1980-04-26', 8003926090, 'DXAPP7262P', 954001875463),
            ('BECF55', 'Ranjeet Singh', 'SH Nemi Chand', '2018-03-01', '2018-03-01', '2018-03-01', 'Lath Operator', 101267926696, 'DL/16274/055', 1509430446, 'M', '1988-12-21', 9785551990, None, 676264320115),
            ('BECF56', 'Ram Ketar', 'SH Shiv Lal', '2018-03-01', '2018-03-01', '2018-03-01', 'Welder', 101267926704, 'DL/16274/056', 1509430425, 'M', '1976-01-01', 8400274321, 'CTGPR3762R', 896782752841),
            ('BECF57', 'Vishram Prajapat', 'SH Lala Ram Prajapat', '2018-05-01', '2018-05-01', '2018-05-01', 'Welder', 101301832160, 'DL/16274/057', 1507491628, 'M', '1979-07-15', 9660475313, None, 401130554256),
            ('BECF59', 'Harendra Kumar', 'SH Jagdeesh', '2018-08-01', '2018-08-01', '2018-08-01', 'Welder', 101347434979, 'DL/16274/059', 1509773095, 'M', '1998-07-07', 9116525113, 'HHVPK3248D', 832240845176),
            ('BECF60', 'Bindresh', 'L SH Khubani', '2018-08-01', '2018-08-01', '2018-08-01', 'Polishman', 100115028350, 'DL/16274/060', 1503968921, 'M', '1977-01-20', 7891988136, 'EEMPB7085C', 435566013892)
        ]

        c.executemany('''
            INSERT INTO employee
            (eCode, name, fname, DOA, DOJPF, DOJESI, designation, UAN, pfNo, esicNo, gender, DOB, MOBno, PANno, Aadharno)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', seed_data)

    conn.commit()
    conn.close()

if __name__ == '__main__':
    initialize_db()
    print("Database initialized successfully.")

import sqlite3




class DatabaseHandler:
    def __init__(self, database_name = "appData.db"):
        self.database_name = database_name

    def create_tables(self):


        cx = sqlite3.connect(self.database_name)

        cu = cx.cursor()

        cu.execute("""
        CREATE TABLE IF NOT EXISTS user (
            u_id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL, 
            last_name TEXT NOT NULL,
            email TEXT NOT NULL           
        
        )           
        """)

        cu.execute("""
        CREATE TABLE IF NOT EXISTS ticket (
                
                t_id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL, 
                device TEXT NOT NULL,
                notes TEXT NOT NULL,
                u_id INTEGER NOT NULL,
                FOREIGN KEY (u_id) REFERENCES user(u_id)   

                ON DELETE CASCADE
                ON UPDATE CASCADE        
        
        )           
        """)



        cu.execute(""" 
        CREATE TABLE IF NOT EXISTS stock (
            s_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT NOT NULL,
            type TEXT NOT NULL,
            device TEXT NOT NULL
                )
        """
        )

        cu.execute("""
        CREATE TABLE IF NOT EXISTS ticket_stock (
            t_id INTEGER NOT NULL,
            s_id INTEGER NOT NULL,
                
            FOREIGN KEY (t_id) REFERENCES ticket(t_id)
            ON DELETE CASCADE
            ON UPDATE CASCADE
                    
            FOREIGN KEY (s_id) REFERENCES stock(s_id)
            ON DELETE CASCADE
            ON UPDATE CASCADE,
                
            PRIMARY KEY(t_id , s_id)
                )                                 
                
        """)

        cu.execute("""
        CREATE TABLE IF NOT EXISTS services (
            service_id INTEGER NOT NULL,
            name TEXT NOT NULL
                )                                 
                
        """)

        cu.execute("""
        CREATE TABLE IF NOT EXISTS service_stock (
            service_id INTEGER NOT NULL,
            s_id INTEGER NOT NULL,
                
            FOREIGN KEY (service_id) REFERENCES service(service_id)
            ON DELETE CASCADE
            ON UPDATE CASCADE
                    
            FOREIGN KEY (s_id) REFERENCES stock(s_id)
            ON DELETE CASCADE
            ON UPDATE CASCADE,
                
            PRIMARY KEY(service_id , s_id)
                )                                 
                
        """)


        cu.execute("PRAGMA foreign_keys = ON")

        cx.close()
import sqlite3

#########################################################

with sqlite3.connect('study_db.sqlite') as conn:
    
    conn.row_factory = sqlite3.Row # ! IMPORTANT: set it before calling cursor()

    cursor = conn.cursor()
    
    ####
    
    if(0):
    
        cursor.execute("SELECT * FROM quotation")
    
        rows = cursor.fetchall()
        
        rows_count = len(rows)
        
        print(f'FIND {rows_count} rows:\n')
    
        for row in rows:
            
            print(f"\"{row['quote']}\" - {row['author']}")
            
        print('\n\n')    
    
    ####
    
    if(1):

        Q_NUM = 8
        
        cursor.execute("SELECT * FROM quotation WHERE ID = ?", (Q_NUM,))\
        
        row = cursor.fetchone()
        
        if row:
        
            print(f'Quote with ID = {Q_NUM}:')
            
            print(f'"{row['quote']}" - {row['author']}')
        
        else:
        
            print(f"No quote found with ID {Q_NUM}!")
    
    ####
    
    if(0):
        
        cursor.execute(
            'SELECT * FROM quotation WHERE author = :author',
            {'author': 'Oscar Wilde'}
        )        
        
        rows = cursor.fetchall()
        
        for row in rows:
            
            print(f"\"{row['quote']}\" - {row['author']}")
    
    
#########################################################

print('Job finished')    
    

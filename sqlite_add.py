import sqlite3

data = [
    {"author": "Oscar Wilde", "text": "Beauty is in the eyes of the beholder."},
    {"author": "Marcel Proust", "text": "Beauty is not in the colors, but in their harmony."},
    {"author": "Philippe Claudel", "text": "Each letter has a scent, each verb, a perfume. Each word diffuses in the memory a place and its fragrances. And the text that gradually weaves itself, with the combined hazards of the alphabet and remembrance, then becomes the wonderful river, a thousand times branched and fragrant, of our dreamed life, our lived life, our life to come, which in turn carries us away and reveals us."},
    {"author": "Tintin", "text": "That’s one small step for man, on giant leap for mankind."},
    {"author": "Francois Weyergans", "text": "A dream that is not interpreted is like a letter that is not read."},
    {"author": "Vincent Van Gogh", "text": "I dream my painting, then I paint my dream."},
    {"author": "Hugues de Saint-Victor", "text": "An idle young man is like a young bull without the yoke."},
    {"author": "George Bernard Shaw", "text": "Marriage is the story of a young man and a young girl who pick a flower and receive an avalanche on their heads."},
    {"author": "Alain Tastet", "text": "I never dream at night, my only dream is to be awake beside you..."},
    {"author": "Oscar Wilde", "text": "Be yourself; everyone else is already taken."},
    {"author": "Alain Tastet", "text": "This is a false quote..."}
]

with sqlite3.connect('study_db.sqlite') as conn:
    
    cursor = conn.cursor()
    
    cursor.executemany(
        """
        INSERT INTO quotation (author, quote)
        VALUES (?, ?)
        """,
        [(item["author"], item["text"]) for item in data]
    )
    # The commit will be executed automatically when exiting the block.

print('Job finished')    
    

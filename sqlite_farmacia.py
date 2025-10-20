import sqlite3
 
farmacia1 = sqlite3.connect('farmacia.db')

cursor = farmacia1.cursor()

#cursor.execute("CREATE TABLE farmacia (cliente text, produto text, preço integer, vendedor text, validade date)")

cursor.execute("INSERT INTO farmacia VALUES('Isa','gloss',10,'Rebeca',21/10)")
cursor.execute("INSERT INTO farmacia VALUES('Mika','creme de corpo',20,'Ana',2/12)")
cursor.execute("INSERT INTO farmacia VALUES('Manu','shamppoo',30,'Rebeca',25/11)")
cursor.execute("INSERT INTO farmacia VALUES('Analy','pomada',35,'João',23/12)")
cursor.execute("INSERT INTO farmacia VALUES('Leticia','remédio',100,'Ana',25/12)")

farmacia1.commit()

cursor.execute("SELECT * FROM farmacia")
print(cursor.fetchall())





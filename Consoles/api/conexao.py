import pymysql

conexao = pymysql.connect(
    host = 'localhost',
    user='root',
    password='admin',
    database='games',
    port=3306,
    cursorclass=pymysql.cursors.DictCursor
)

#cursor = conexao.cursor()

#sql = 'select * from consoles'
#cursor.execute(sql)

#resultado = cursor.fetchall()
#for linha in resultado:
#    print(linha)

#sql = 'INSERT INTO consoles(nomeConsole, fabricante, anoLancamento) values (%s, %s, %s)'
#valores = ('Polystation', 'Xingling', '2000')
#cursor.execute(sql, valores)
#conexao.commit()
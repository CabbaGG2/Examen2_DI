import sqlite3

from reportlab.graphics.charts.barcharts import  VerticalBarChart
from reportlab.graphics.charts.textlabels import Label
from reportlab.graphics.shapes import Drawing
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Table, Spacer, Paragraph
from reportlab.lib.pagesizes import A4

guion = []



def obter_productos_mais_vendidos(self, limite = 10):
    conn =sqlite3.connect('bdTendaOrdeadoresBig.bd')
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            p.nome,
            SUM(if.cantidade) as total_vendido,
            SUM(if.cantidade * if.prezo_unitario * (1 - if.desconto/100)) as facturacion
        FROM linhas_factura if
        JOIN produtos p ON if.id_produto = p.id_produto
        GROUP BY p.id_produto, p.nome
        ORDER BY total_vendido DESC
        LIMIT ?    
        """, (limite,))

    resultados = cursor.fetchall()
    conn.close()

    return resultados

db = obter_productos_mais_vendidos(5)

#------CABECERA---------

follaEstilo = getSampleStyleSheet() # obtén a folla de estilos predeterminada
cabeceira = follaEstilo["Heading2"] # copia da cabeceira

cabeceira.pageBreakBefore = 0 # non facer salto de páxina antes
cabeceira.backColor = colors.lightblue # cor de fondo

paragrafo = Paragraph("TITULO DEL INFORME", cabeceira) # crea un parágrafo coa cabeceira
guion.append(paragrafo)

#-------SUBTITULO------------

follaEstilo = getSampleStyleSheet() # obtén a folla de estilos predeterminada
cabeceira = follaEstilo["Heading4"] # copia da cabeceira

cabeceira.pageBreakBefore = 0 # non facer salto de páxina antes

paragrafo = Paragraph("Gŕafico Barras", cabeceira) # crea un parágrafo coa cabeceira
guion.append(paragrafo)

d = Drawing(400, 200)

titulo = Label()

titulo.setOrigin(200,180)

titulo.setText("Tienda de Electrodomesticos")

d.add(titulo)

datos = [(db[0][1],db[1][1],db[2][1],db[3][1],db[4][1])]

lendaDatos = [db[0][0],db[1][0],db[2][0],db[3][0],db[4][0]]

print(datos)

print(db)

print(lendaDatos)

#-------GRAFICO------------

graficoBarras = VerticalBarChart()

graficoBarras.x = 50
graficoBarras.y = 50
graficoBarras.height = 125
graficoBarras.width = 300
graficoBarras.data = datos
graficoBarras.valueAxis.valueMin = 0
graficoBarras.valueAxis.valueMax = 90
graficoBarras.valueAxis.valueStep = 16
graficoBarras.categoryAxis.labels.boxAnchor = 'ne'
graficoBarras.categoryAxis.labels.dx = 8
graficoBarras.categoryAxis.labels.dy = -10
graficoBarras.categoryAxis.labels.angle = 30
graficoBarras.categoryAxis.categoryNames = lendaDatos
graficoBarras.groupSpacing = 10
graficoBarras.barSpacing = 3

d.add(graficoBarras)

guion.append(d)

guion.append(Spacer(0,50))

#-------SUBTITULO------------

follaEstilo = getSampleStyleSheet() # obtén a folla de estilos predeterminada
cabeceira = follaEstilo["Heading4"] # copia da cabeceira

cabeceira.pageBreakBefore = 0 # non facer salto de páxina antes

paragrafo = Paragraph("Tabla de Datos", cabeceira) # crea un parágrafo coa cabeceira
guion.append(paragrafo)

#-----------TABLA-----------

fila2_0 = ['Pos.','Producto', 'Unidades Vendidas', 'Facturación']
fila2_1 = ['1',db[0][0],db[0][1],db[0][2]]
fila2_2 = ['2',db[1][0],db[1][1],db[1][2]]
fila2_3 = ['3',db[2][0],db[2][1],db[2][2]]
fila2_4 = ['4',db[3][0],db[3][1],db[3][2]]
fila2_5 = ['5',db[4][0],db[4][1],db[4][2]]



tabla2 = Table([fila2_0,fila2_1,fila2_2,fila2_3,fila2_4,fila2_5],[35,136],[30,20,20,20,20,20],hAlign='LEFT')

tabla2.setStyle([
    ('INNERGRID',(0,0),(-1,-1),0.7,colors.black),
    ('BOX',(0,0),(-1,-1),1,colors.black),
    ('BACKGROUND',(0,0),(-1,0),colors.lightgrey),
    ('VALIGN',(0,0),(-1,0),'TOP'),
    ('ALIGN',(0,0),(-1,-1),'CENTRE'),
    ('ALIGN',(1,1),(1,5),'LEFT')
])


guion.append(Spacer(0,50))

guion.append(tabla2)

guion.append(Spacer(0,50))

#-------SUBTITULO------------

follaEstilo = getSampleStyleSheet() # obtén a folla de estilos predeterminada
cabeceira = follaEstilo["Heading4"] # copia da cabeceira

cabeceira.pageBreakBefore = 0 # non facer salto de páxina antes

paragrafo = Paragraph("Analisis de Datos", cabeceira) # crea un parágrafo coa cabeceira
guion.append(paragrafo)

#---------ANALISIS-----------

suma_unidades = db[0][1] + db[1][1] + db[2][1] + db[3][1] + db[4][1]

suma_facturacion = db[0][2] + db[1][2] + db[2][2] + db[3][2] + db[4][2]

texto = "El producto más vendido es: " + str(db[0][0]) + " con " + str(db[0][1]) + " unidades. Los 5 productos más vendidos representan " + str(suma_unidades) + " con una facturación de: " + str(suma_facturacion) + " euros." # texto longo

corpoTexto = follaEstilo['BodyText'] # copia do estilo de corpo de texto
corpoTexto.fontSize = 12 # tamaño da fonte
paragrafo2 = Paragraph(texto,corpoTexto) # crea un parágrafo co texto e o estilo de corpo de texto
guion.append(paragrafo2)

doc = SimpleDocTemplate("Examen.pdf", pagesize = A4)
doc.build(guion)
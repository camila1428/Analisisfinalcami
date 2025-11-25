#COMO USAR PANDAS PARA CREAR FILTROS

#1. importarlo
import pandas as pd

#2. traer los datos
from data.simulador import generar_ventas

#3. convertir los datos en un DATAFRAME
dataFrame=pd.DataFrame(generar_ventas())

#4. aplicar los filtros (5)
#print(dataFrame)

#Yo como administrador de la tienda quiero obtener las ventas de Eliana restrepo
filtroUno=dataFrame.query("vendedor=='Eliana Restrepo'")
#print(filtroUno)

#Yo como administrador de la tienda quiero ver ventas con mas de tres productos
filtroDos=dataFrame.query("cantidad >= 3")
#print(filtroDos) 

#Yo como administrador de la tienda quiero ver ventas por valores de mas de 900 mil pesos 
filtroTres=dataFrame.query("total>900000")
#print(filtroTres)

#Yo como administrador de la tienda quiero ver las ventas de las camisetas polos 
filtroCuatro=dataFrame.query("producto=='Camiseta POLO'")
#print(filtroCuatro)

#Yo como administrador de la tienda quiero ver las ventas de los productos que menos se venden 
filtroCinco=dataFrame.query("cantidad <= 1")
#print(filtroCinco)
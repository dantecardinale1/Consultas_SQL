# -*- coding: utf-8 -*-
"""
Created on Sat Apr 19 11:02:03 2025

@author: Dante
"""
import pandas as pd
import duckdb as dd

carpeta = "C:/Users/Dante/Desktop/LaboDatos/Labo-De-Datos/Guía Práctica - SQL/"

casos = pd.read_csv(carpeta+"casos.csv")
departamento = pd.read_csv(carpeta+"departamento.csv")
grupoetario = pd.read_csv(carpeta+"grupoetario.csv")
provincia = pd.read_csv(carpeta+"provincia.csv")
tipoevento = pd.read_csv(carpeta+"tipoevento.csv")

#%% Consultas sobre Tabla
#%%
# Listar sólo los nombres de todos los departamentos que hay en la tabla
#departamento (dejando los registros repetidos)
consultaSQL = """
                SELECT descripcion
                FROM departamento;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Listar sólo los nombres de todos los departamentos que hay en la tabla
#departamento (eliminando los registros repetidos).
consultaSQL = """
                SELECT DISTINCT descripcion
                FROM departamento;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Listar sólo los códigos de departamento y sus nombres, de todos los
#departamentos que hay en la tabla departamento.
consultaSQL = """
                SELECT DISTINCT id,descripcion
                FROM departamento;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Listar todas las columnas de la tabla departamento.
consultaSQL = """
                SELECT *
                FROM departamento;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Listar los códigos de departamento y nombres de todos los departamentos
#que hay en la tabla departamento. Utilizar los siguientes alias para las
#columnas: codigo_depto y nombre_depto, respectivamente.
consultaSQL = """
                SELECT id_provincia AS codigo_depto, descripcion AS nombre_depto
                FROM departamento;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Listar los registros de la tabla departamento cuyo código de provincia es
#igual a 54
consultaSQL = """
                SELECT *
                FROM departamento
                WHERE id_provincia = 54;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Listar los registros de la tabla departamento cuyo código de provincia es
#igual a 22, 78 u 86.
consultaSQL = """
                SELECT *
                FROM departamento
                WHERE id_provincia IN (22,78,86);
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Listar los registros de la tabla departamento cuyos códigos de provincia se
#encuentren entre el 50 y el 59 (ambos valores inclusive).
consultaSQL = """
                SELECT *
                FROM departamento
                WHERE id_provincia >= 50 AND id_provincia <= 59 ;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Consultas INNER JOIN
#%%
#Devolver una lista con los código y nombres de departamentos, asociados al
#nombre de la provincia al que pertenecen
consultaSQL = """
                SELECT departamento.id, departamento.descripcion, provincia.descripcion AS nombre_provincia
                FROM departamento, provincia
                WHERE departamento.id_provincia = provincia.id;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Devolver los casos registrados en la provincia de “Chaco”
consultaSQL = """
                SELECT casos.*
                FROM casos,departamento,provincia
                WHERE casos.id_depto = departamento.id
                AND departamento.id_provincia = provincia.id
                AND provincia.descripcion = 'Chaco';
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Devolver aquellos casos de la provincia de “Buenos Aires” cuyo campo
#cantidad supere los 10 casos.
consultaSQL = """
                SELECT casos.*
                FROM casos,departamento,provincia
                WHERE casos.id_depto = departamento.id
                AND departamento.id_provincia = provincia.id
                AND provincia.descripcion = 'Buenos Aires'
                AND casos.cantidad > 10;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Consultas OUTER JOIN
#Devolver un listado con los nombres de los departamentos que no tienen
#ningún caso asociado
consultaSQL = """
                SELECT departamento.descripcion
                FROM departamento
                LEFT OUTER JOIN casos ON casos.id_depto = departamento.id
                WHERE casos.id_depto IS NULL;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Devolver un listado con los tipos de evento que no tienen ningún caso
#asociado
consultaSQL = """
                SELECT tipoevento.descripcion
                FROM tipoevento
                LEFT OUTER JOIN casos ON casos.id_tipoevento = tipoevento.id
                WHERE casos.id_tipoevento IS NULL;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#RESUMEN
#%%
consultaSQL = """
                SELECT SUM (cantidad) AS total_casos
                FROM casos
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Calcular la cantidad total de casos que hay en la tabla casos para cada año y
#cada tipo de caso. Presentar la información de la siguiente manera:
#descripción del tipo de caso, año y cantidad. Ordenarlo por tipo de caso
#(ascendente) y año (ascendente).
consultaSQL = """
                SELECT tipoevento.descripcion AS tipo_de_caso, casos.anio, SUM (casos.cantidad) AS cantidad_por_caso
                FROM casos
                JOIN tipoevento ON casos.id_tipoevento = tipoevento.id
                GROUP BY tipoevento.descripcion, casos.anio
                ORDER BY tipoevento.descripcion ASC, casos.anio ASC;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Misma consulta que el ítem anterior, pero sólo para el año 2019.
consultaSQL = """
                SELECT tipoevento.descripcion AS tipo_de_caso, casos.anio, SUM (casos.cantidad) AS cantidad_por_caso
                FROM casos
                JOIN tipoevento ON casos.id_tipoevento = tipoevento.id
                WHERE casos.anio = 2019
                GROUP BY tipoevento.descripcion, casos.anio
                ORDER BY tipoevento.descripcion ASC, casos.anio ASC;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Calcular la cantidad total de departamentos que hay por provincia. Presentar
#la información ordenada por código de provincia.
consultaSQL = """
                SELECT departamento.id_provincia, COUNT(*) AS cantidad_deptos
                FROM departamento
                JOIN provincia ON departamento.id_provincia = provincia.id
                GROUP BY departamento.id_provincia
                ORDER BY departamento.id_provincia ASC;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Listar los departamentos con menos cantidad de casos en el año 2019.
consultaSQL = """
                SELECT departamento.descripcion, SUM(casos.cantidad) AS total_casos
                FROM departamento
                JOIN casos ON departamento.id = casos.id_depto
                WHERE casos.anio = 2019
                GROUP BY departamento.descripcion
                ORDER BY total_casos ASC;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Listar los departamentos con más cantidad de casos en el año 2020
consultaSQL = """
                SELECT departamento.descripcion, SUM(casos.cantidad) AS total_casos
                FROM departamento
                JOIN casos ON departamento.id = casos.id_depto
                WHERE casos.anio = 2020
                GROUP BY departamento.descripcion
                ORDER BY total_casos DESC;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Listar el promedio de cantidad de casos por provincia y año
consultaSQL = """
                SELECT provincia.descripcion, casos.anio, AVG(casos.cantidad) AS promedio
                FROM casos, departamento, provincia
                WHERE casos.id_depto = departamento.id
                AND departamento.id_provincia = provincia.id
                GROUP BY provincia.descripcion,casos.anio ;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Listar, para cada provincia y año, cuáles fueron los departamentos que más
#cantidad de casos tuvieron.
        
consultaSQL = """
                WITH resumen AS ( 
                SELECT provincia.descripcion AS provincia, casos.anio, departamento.descripcion AS departamento, SUM(casos.cantidad) AS total_casos
                FROM casos, departamento, provincia
                WHERE casos.id_depto = departamento.id
                AND departamento.id_provincia = provincia.id
                GROUP BY provincia.descripcion,casos.anio, departamento.descripcion
                )
                SELECT *
                FROM resumen
                WHERE (provincia, anio, total_casos) IN (
                    SELECT provincia, anio, MAX(total_casos)
                    FROM resumen
                    GROUP BY provincia, anio
                    )
                ORDER BY provincia, anio;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Mostrar la cantidad de casos total, máxima, mínima y promedio que tuvo la
#provincia de Buenos Aires en el año 2019.
consultaSQL = """
                SELECT 
                provincia.descripcion AS provincia,
                casos.anio,
                SUM(casos.cantidad) AS total_casos,
                MAX(casos.cantidad) AS max_casos,
                MIN(casos.cantidad) AS min_casos,
                AVG(casos.cantidad) AS promedio_casos
                FROM casos, departamento, provincia
                WHERE casos.id_depto = departamento.id
                AND departamento.id_provincia = provincia.id
                AND provincia.descripcion = 'Buenos Aires'
                AND casos.anio = 2019
                GROUP BY provincia.descripcion,casos.anio
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Misma consulta que el ítem anterior, pero sólo para aquellos casos en que la
#cantidad total es mayor a 1000 casos
consultaSQL = """
                SELECT 
                provincia.descripcion AS provincia,
                casos.anio,
                SUM(casos.cantidad) AS total_casos,
                MAX(casos.cantidad) AS max_casos,
                MIN(casos.cantidad) AS min_casos,
                AVG(casos.cantidad) AS promedio_casos
                FROM casos, departamento, provincia
                WHERE casos.id_depto = departamento.id
                AND departamento.id_provincia = provincia.id
                AND provincia.descripcion = 'Buenos Aires'
                AND casos.anio = 2019
                GROUP BY provincia.descripcion,casos.anio
                HAVING SUM(casos.cantidad) > 1000;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Listar los nombres de departamento (y nombre de provincia) que tienen
#mediciones tanto para el año 2019 como para el año 2020. Para cada uno de
#ellos devolver la cantidad de casos promedio. Ordenar por nombre de
#provincia (ascendente) y luego por nombre de departamento (ascendente).
consultaSQL = """
                SELECT 
                departamento.descripcion AS departamento,
                provincia.descripcion AS provincia,
                AVG(casos.cantidad) AS promedio_casos
                FROM casos, departamento, provincia
                WHERE casos.id_depto = departamento.id
                AND departamento.id_provincia = provincia.id
                AND departamento.id IN (
                    SELECT id_depto
                    FROM casos
                    WHERE anio IN (2019, 2020)
                    GROUP BY id_depto
                    HAVING COUNT(DISTINCT anio) = 2
                    )
                GROUP BY departamento.descripcion, provincia.descripcion
                ORDER BY provincia ASC, departamento ASC;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Ídem anterior, pero devolver sólo aquellas tuplas que tienen el máximo en el
#campo cantidad.
consultaSQL = """
                WITH promedios_filtrados AS (
                    SELECT 
                        departamento.descripcion AS departamento,
                        provincia.descripcion AS provincia,
                        AVG(casos.cantidad) AS promedio_casos
                    FROM casos, departamento, provincia
                    WHERE casos.id_depto = departamento.id
                    AND departamento.id_provincia = provincia.id
                    AND departamento.id IN (
                        SELECT id_depto
                        FROM casos
                        WHERE anio IN (2019, 2020)
                        GROUP BY id_depto
                        HAVING COUNT(DISTINCT anio) = 2 
                        )
                    GROUP BY departamento.descripcion, provincia.descripcion
                    )
                SELECT *
                FROM promedios_filtrados
                WHERE promedio_casos = (
                    SELECT MAX(promedio_casos)
                    FROM promedios_filtrados
                )
                ORDER BY provincia ASC, departamento ASC
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Devolver una tabla que tenga los siguientes campos: descripción de tipo de
#evento, id_depto, nombre de departamento, id_provincia, nombre de
#provincia, total de casos 2019, total de casos 2020.
consultaSQL = """
                WITH casos_2019 AS (
                    SELECT * 
                    FROM casos
                    WHERE anio = 2019
                    ),
                    casos_2020 AS (
                        SELECT *
                        FROM casos
                        WHERE anio = 2020
                        )
                SELECT 
                t.descripcion AS evento_descripcion,
                d.id AS id_depto,
                d.descripcion AS depto_nombre,
                d.id_provincia,
                p.descripcion AS nombre_provincia,
                c19.cantidad,
                c20.cantidad
            FROM casos_2019 c19
            JOIN casos_2020 c20 
                ON c19.id_depto = c20.id_depto 
                AND c19.id_tipoevento = c20.id_tipoevento
            JOIN departamento d ON c19.id_depto = d.id
            JOIN provincia p ON d.id_provincia = p.id
            JOIN tipoevento t ON c19.id_tipoevento = t.id
            ORDER BY p.descripcion, d.descripcion, t.descripcion;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Subconsultas ALL,ANY
#%%
#Devolver el departamento que tuvo la mayor cantidad de casos sin hacer uso
#de MAX, ORDER BY ni LIMIT
consultaSQL = """
                SELECT departamento.descripcion
                FROM departamento
                JOIN casos c ON departamento.id = c.id_depto
                WHERE c.cantidad > ALL (
                    SELECT c2.cantidad
                    FROM casos c2
                    WHERE c2.id != c.id
                )
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%
#Devolver los tipo de evento que tienen casos asociados. (Utilizando ALL o
#ANY).
consultaSQL = """
                    SELECT t.descripcion
                    FROM tipoevento t
                    WHERE t.id = ANY (
                        SELECT c.id_tipoevento
                        FROM casos c
                    );
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%%












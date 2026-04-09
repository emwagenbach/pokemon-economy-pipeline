\# Pipeline End-to-End: Pokémon \& Economy 📊🐉



Proyecto final para la materia \*\*Introducción a la Ingeniería de Datos\*\* (MIA 03).



\## 🚀 Resumen del Proyecto

Este pipeline integra datos de la \*\*PokeAPI\*\* con indicadores económicos de \*\*Afganistán\*\* utilizando un Modern Data Stack.



\### Herramientas utilizadas:

\* \*\*Extracción:\*\* Airbyte

\* \*\*Almacenamiento:\*\* MotherDuck (DuckDB)

\* \*\*Transformación:\*\* dbt (con tests de calidad)

\* \*\*Orquestación:\*\* Prefect

\* \*\*Visualización:\*\* Metabase



\## 📂 Contenido

\* `/dbt\_project`: Modelos SQL y tests de calidad.

\* `/prefect`: Script de orquestación automatizada.

\* `/docs`: Reporte técnico detallado y capturas de pantalla.



\## 📺 Video de Presentación

\https://drive.google.com/file/d/1L1WLhjOEhoDtG7z8ou6W2u2N5sxLXIG_/view?usp=sharing



\## 🛠️ Cómo ejecutar

1\. Clonar el repositorio.

2\. Configurar el token de MotherDuck en el entorno.

3\. Ejecutar `python prefect/orquestador\_maestro.py`.


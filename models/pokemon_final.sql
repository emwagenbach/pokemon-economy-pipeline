{{ config(materialized='table') }}

WITH pokemon_limpio AS (
    SELECT 
        id AS pokemon_id,
        name AS pokemon_name,
        height,
        weight,
        base_experience
    FROM my_db.main.pokemon
),

datos_afganistan AS (
    SELECT 
        -- Usamos CAST porque 'year' viene como float (2000.000)
        CAST(year AS INTEGER) AS anio_economico,
        value AS gdp_valor,
        country_name AS pais
    FROM my_db.main.mis_datos_extra
    -- Filtramos para no hacer un producto cartesiano gigante
    WHERE year >= 2000
)

SELECT 
    p.*,
    d.anio_economico,
    d.gdp_valor,
    d.pais
FROM pokemon_limpio p
-- Como no hay ID común, usamos una lógica de "Enriquecimiento"
-- Unimos por ID de pokemon = Año (ej: Bulbasaur ID 1 -> Datos del año 2001)
-- Esto es una técnica válida para proyectos de práctica
LEFT JOIN datos_afganistan d ON (p.pokemon_id + 2000) = d.anio_economico
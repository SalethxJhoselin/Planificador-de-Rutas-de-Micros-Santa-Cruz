"""Test directo de inserción de pattern con geometría"""
from app.database import SessionLocal
from app.crud.pattern import crud_pattern
from app.schemas.pattern import PatternCreate

# Crear sesión
db = SessionLocal()

try:
    # Crear pattern de prueba
    pattern_data = PatternCreate(
        name="TEST GEOMETRIA",
        code="TEST",
        sentido="ida",
        id_linea=1,
        geometry_geojson={
            "type": "LineString",
            "coordinates": [
                [-63.233181312, -17.822365507],
                [-63.233572712, -17.821942323],
                [-63.232197912, -17.820567197]
            ]
        }
    )
    
    print(f"Datos del pattern:")
    print(f"  name: {pattern_data.name}")
    print(f"  geometry_geojson: {pattern_data.geometry_geojson}")
    print(f"  has geometry: {pattern_data.geometry_geojson is not None}")
    print()
    
    # Crear pattern
    print("Creando pattern...")
    result = crud_pattern.create(db, pattern_data)
    print(f"Pattern creado con ID: {result.id}")
    print()
    
    # Verificar geometría
    print("Verificando geometría guardada...")
    geometry = crud_pattern.get_geometry_geojson(db, result.id)
    print(f"Geometría obtenida: {geometry}")
    
finally:
    db.close()

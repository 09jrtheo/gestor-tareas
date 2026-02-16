import json
import os
from datetime import datetime

# Archivo donde se guardan las tareas
ARCHIVO = "tareas.json"

# ============================================
# FUNCIONES DE ARCHIVO (Modelo)
# ============================================

def cargar_tareas():
    """Carga las tareas desde el archivo JSON"""
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def guardar_tareas(tareas):
    """Guarda las tareas en el archivo JSON"""
    with open(ARCHIVO, 'w', encoding='utf-8') as f:
        json.dump(tareas, f, indent=4, ensure_ascii=False)

# ============================================
# FUNCIONES DE NEGOCIO (Controlador)
# ============================================

def crear_tarea(titulo, descripcion, fecha_vencimiento):
    """Crea una nueva tarea"""
    tareas = cargar_tareas()
    
    # Validar que no haya tarea con el mismo título
    for t in tareas:
        if t['titulo'].lower() == titulo.lower():
            return False, "Ya existe una tarea con ese título"
    
    nueva_tarea = {
        'id': len(tareas) + 1,
        'titulo': titulo,
        'descripcion': descripcion,
        'fecha_vencimiento': fecha_vencimiento,
        'completada': False,
        'fecha_creacion': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    tareas.append(nueva_tarea)
    guardar_tareas(tareas)
    return True, "Tarea creada exitosamente"

def listar_tareas(mostrar_solo_pendientes=False):
    """Muestra todas las tareas"""
    tareas = cargar_tareas()
    
    if not tareas:
        print("\n📭 No hay tareas registradas")
        return
    
    print("\n" + "="*60)
    print("📋 LISTA DE TAREAS")
    print("="*60)
    
    for t in tareas:
        # Filtrar si solo quiere pendientes
        if mostrar_solo_pendientes and t['completada']:
            continue
            
        estado = "✅ COMPLETADA" if t['completada'] else "⏳ PENDIENTE"
        print(f"\nID: {t['id']} | {estado}")
        print(f"📌 Título: {t['titulo']}")
        print(f"📝 Descripción: {t['descripcion']}")
        print(f"📅 Vence: {t['fecha_vencimiento']}")
        print(f"🕒 Creada: {t['fecha_creacion']}")
        print("-"*40)

def marcar_completada(id_tarea):
    """Marca una tarea como completada"""
    tareas = cargar_tareas()
    
    for t in tareas:
        if t['id'] == id_tarea:
            if t['completada']:
                return False, "La tarea ya estaba completada"
            t['completada'] = True
            guardar_tareas(tareas)
            return True, "¡Tarea marcada como completada!"
    
    return False, "No se encontró la tarea"

def eliminar_tarea(id_tarea):
    """Elimina una tarea"""
    tareas = cargar_tareas()
    tareas_originales = len(tareas)
    
    tareas = [t for t in tareas if t['id'] != id_tarea]
    
    if len(tareas) < tareas_originales:
        # Reasignar IDs
        for i, t in enumerate(tareas, 1):
            t['id'] = i
        guardar_tareas(tareas)
        return True, "Tarea eliminada correctamente"
    
    return False, "No se encontró la tarea"

def buscar_tareas(palabra_clave):
    """Busca tareas por palabra clave"""
    tareas = cargar_tareas()
    resultados = []
    
    palabra_clave = palabra_clave.lower()
    for t in tareas:
        if (palabra_clave in t['titulo'].lower() or 
            palabra_clave in t['descripcion'].lower()):
            resultados.append(t)
    
    return resultados

# ============================================
# INTERFAZ DE USUARIO (Vista)
# ============================================

def mostrar_menu():
    """Muestra el menú principal"""
    print("\n" + "="*60)
    print("📚 GESTOR DE TAREAS v1.0")
    print("="*60)
    print("1. ➕ Crear nueva tarea")
    print("2. 📋 Ver todas las tareas")
    print("3. ⏳ Ver solo tareas pendientes")
    print("4. ✅ Marcar tarea como completada")
    print("5. 🗑️ Eliminar tarea")
    print("6. 🔍 Buscar tareas")
    print("7. 🚪 Salir")
    print("="*60)

def crear_tarea_interfaz():
    """Interfaz para crear tarea"""
    print("\n--- CREAR NUEVA TAREA ---")
    titulo = input("Título de la tarea: ").strip()
    
    if not titulo:
        print("❌ El título no puede estar vacío")
        return
    
    descripcion = input("Descripción: ").strip()
    fecha = input("Fecha de vencimiento (DD/MM/AAAA): ").strip()
    
    if not fecha:
        fecha = "Sin fecha"
    
    exito, mensaje = crear_tarea(titulo, descripcion, fecha)
    print(f"✅ {mensaje}" if exito else f"❌ {mensaje}")

def marcar_completada_interfaz():
    """Interfaz para marcar tarea como completada"""
    print("\n--- MARCAR TAREA COMPLETADA ---")
    try:
        id_tarea = int(input("ID de la tarea a completar: "))
        exito, mensaje = marcar_completada(id_tarea)
        print(f"✅ {mensaje}" if exito else f"❌ {mensaje}")
    except ValueError:
        print("❌ Debes ingresar un número válido")

def eliminar_tarea_interfaz():
    """Interfaz para eliminar tarea"""
    print("\n--- ELIMINAR TAREA ---")
    try:
        id_tarea = int(input("ID de la tarea a eliminar: "))
        exito, mensaje = eliminar_tarea(id_tarea)
        print(f"✅ {mensaje}" if exito else f"❌ {mensaje}")
    except ValueError:
        print("❌ Debes ingresar un número válido")

def buscar_tareas_interfaz():
    """Interfaz para buscar tareas"""
    print("\n--- BUSCAR TAREAS ---")
    palabra = input("Palabra a buscar: ").strip()
    
    if not palabra:
        print("❌ Debes ingresar una palabra")
        return
    
    resultados = buscar_tareas(palabra)
    
    if not resultados:
        print(f"\n📭 No se encontraron tareas con '{palabra}'")
        return
    
    print(f"\n🔍 Resultados para '{palabra}':")
    print("-"*40)
    for t in resultados:
        estado = "✅" if t['completada'] else "⏳"
        print(f"{estado} [{t['id']}] {t['titulo']}")
        print(f"   📝 {t['descripcion'][:50]}...")
        print(f"   📅 {t['fecha_vencimiento']}")

# ============================================
# PROGRAMA PRINCIPAL
# ============================================

def main():
    """Función principal del programa"""
    
    # Crear archivo si no existe
    if not os.path.exists(ARCHIVO):
        guardar_tareas([])
        print("📁 Archivo de tareas creado")
    
    while True:
        mostrar_menu()
        
        try:
            opcion = input("\n👉 Selecciona una opción (1-7): ").strip()
            
            if opcion == '1':
                crear_tarea_interfaz()
            
            elif opcion == '2':
                listar_tareas(mostrar_solo_pendientes=False)
            
            elif opcion == '3':
                listar_tareas(mostrar_solo_pendientes=True)
            
            elif opcion == '4':
                marcar_completada_interfaz()
            
            elif opcion == '5':
                eliminar_tarea_interfaz()
            
            elif opcion == '6':
                buscar_tareas_interfaz()
            
            elif opcion == '7':
                print("\n👋 ¡Gracias por usar el Gestor de Tareas!")
                break
            
            else:
                print("❌ Opción no válida. Intenta del 1 al 7")
        
        except KeyboardInterrupt:
            print("\n\n👋 Saliendo del programa...")
            break
        except Exception as e:
            print(f"❌ Error inesperado: {e}")
    
    input("\nPresiona ENTER para continuar...")

# Punto de entrada
if __name__ == "__main__":
    main()
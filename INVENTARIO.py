import os
import csv

# ------------------------------------------------------------
# CLASE PRODUCTO (Programación Orientada a Objetos)
# ------------------------------------------------------------
class Producto:
    def __init__(self, codigo, nombre, categoria, cantidad, precio):
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.cantidad = int(cantidad)
        self.precio = float(precio)

    def __str__(self):
        return f"{self.codigo} | {self.nombre} | {self.categoria} | {self.cantidad} | ${self.precio:.2f}"

    def to_csv_row(self):
        return [self.codigo, self.nombre, self.categoria, str(self.cantidad), str(self.precio)]

# ------------------------------------------------------------
# FUNCIONES CRUD (Create, Read, Update, Delete)
# ------------------------------------------------------------
def registrar_producto(inventario):
    """Create: Agrega un nuevo producto al inventario."""
    print("\n--- REGISTRAR NUEVO PRODUCTO ---")
    codigo = input("Código del producto: ")
    # Verificar que no exista ya un producto con ese código
    for p in inventario:
        if p.codigo == codigo:
            print("⚠️ Ya existe un producto con ese código. No se puede duplicar.")
            return
    nombre = input("Nombre: ")
    categoria = input("Categoría: ")
    cantidad = int(input("Cantidad disponible: "))
    precio = float(input("Precio unitario: "))
    nuevo = Producto(codigo, nombre, categoria, cantidad, precio)
    inventario.append(nuevo)
    print("✅ Producto registrado exitosamente.")

def mostrar_productos(inventario):
    """Read: Muestra todos los productos registrados."""
    print("\n--- LISTA DE PRODUCTOS EN INVENTARIO ---")
    if not inventario:
        print("No hay productos registrados.")
        return
    print("Código | Nombre | Categoría | Cantidad | Precio")
    print("-" * 60)
    for p in inventario:
        print(p)

def buscar_producto(inventario):
    """Read específico: Busca un producto por su código."""
    codigo = input("\nIngrese el código del producto a buscar: ")
    for p in inventario:
        if p.codigo == codigo:
            print("\n✅ Producto encontrado:")
            print(p)
            return
    print("❌ Producto no encontrado.")

def actualizar_producto(inventario):
    """Update: Modifica los datos de un producto existente."""
    codigo = input("\nCódigo del producto a actualizar: ")
    for p in inventario:
        if p.codigo == codigo:
            print("Deje en blanco si no desea modificar el campo.")
            nuevo_nombre = input(f"Nuevo nombre ({p.nombre}): ")
            if nuevo_nombre:
                p.nombre = nuevo_nombre
            nueva_categoria = input(f"Nueva categoría ({p.categoria}): ")
            if nueva_categoria:
                p.categoria = nueva_categoria
            nueva_cantidad = input(f"Nueva cantidad ({p.cantidad}): ")
            if nueva_cantidad:
                p.cantidad = int(nueva_cantidad)
            nuevo_precio = input(f"Nuevo precio ({p.precio}): ")
            if nuevo_precio:
                p.precio = float(nuevo_precio)
            print("✅ Producto actualizado correctamente.")
            return
    print("❌ Producto no encontrado.")

def eliminar_producto(inventario):
    """Delete: Elimina un producto del inventario."""
    codigo = input("\nCódigo del producto a eliminar: ")
    for i, p in enumerate(inventario):
        if p.codigo == codigo:
            inventario.pop(i)
            print("✅ Producto eliminado del inventario.")
            return
    print("❌ Producto no encontrado.")

# ------------------------------------------------------------
# FUNCIONES DE PERSISTENCIA (Guardar y Cargar archivo CSV)
# ------------------------------------------------------------
def guardar_en_archivo(inventario, archivo="inventario.csv"):
    try:
        with open(archivo, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["codigo", "nombre", "categoria", "cantidad", "precio"])
            for p in inventario:
                writer.writerow(p.to_csv_row())
        print(f"✅ Datos guardados en {archivo}")
    except Exception as e:
        print(f"Error al guardar: {e}")

def cargar_desde_archivo(archivo="inventario.csv"):
    inventario = []
    if not os.path.exists(archivo):
        print("⚠️ El archivo no existe. Se inicia inventario vacío.")
        return inventario
    try:
        with open(archivo, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            next(reader)  # saltar cabecera
            for row in reader:
                if len(row) == 5:
                    codigo, nombre, categoria, cantidad, precio = row
                    inventario.append(Producto(codigo, nombre, categoria, int(cantidad), float(precio)))
        print(f"✅ Datos cargados desde {archivo}")
    except Exception as e:
        print(f"Error al cargar: {e}")
    return inventario

# ------------------------------------------------------------
# PROGRAMA PRINCIPAL (Menú interactivo con bucle while)
# ------------------------------------------------------------
def main():
    inventario = cargar_desde_archivo()   # Carga automática al iniciar

    while True:
        print("\n" + "="*45)
        print("   SISTEMA DE GESTIÓN DE INVENTARIO - BODEGA")
        print("="*45)
        print("1. Registrar un nuevo producto")
        print("2. Mostrar todos los productos")
        print("3. Buscar un producto por código")
        print("4. Actualizar información de un producto")
        print("5. Eliminar un producto")
        print("6. Guardar información en archivo")
        print("7. Cargar información desde archivo")
        print("8. Salir del sistema")
        print("-"*45)
        opcion = input("Seleccione una opción (1-8): ")

        # Estructura condicional if-elif-else
        if opcion == "1":
            registrar_producto(inventario)
        elif opcion == "2":
            mostrar_productos(inventario)
        elif opcion == "3":
            buscar_producto(inventario)
        elif opcion == "4":
            actualizar_producto(inventario)
        elif opcion == "5":
            eliminar_producto(inventario)
        elif opcion == "6":
            guardar_en_archivo(inventario)
        elif opcion == "7":
            inventario = cargar_desde_archivo()
        elif opcion == "8":
            # Preguntar si desea guardar antes de salir
            guardar = input("¿Guardar los cambios antes de salir? (s/n): ").lower()
            if guardar == "s":
                guardar_en_archivo(inventario)
            print("👋 Saliendo del sistema. ¡Hasta luego!")
            break
        else:
            print("❌ Opción inválida. Por favor, ingrese un número del 1 al 8.")

# Punto de entrada del programa
if __name__ == "__main__":
    main()
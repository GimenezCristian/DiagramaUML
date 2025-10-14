import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import numpy as np

# Configurar la figura
fig, ax = plt.subplots(1, 1, figsize=(16, 12))
ax.set_xlim(0, 16)
ax.set_ylim(0, 12)
ax.axis('off')

# Función para crear una clase UML
def crear_clase(ax, x, y, width, height, nombre, atributos, metodos, color='lightblue'):
    # Caja principal
    rect = FancyBboxPatch((x, y), width, height, 
                         boxstyle="round,pad=0.1", 
                         facecolor=color, 
                         edgecolor='black', 
                         linewidth=1.5)
    ax.add_patch(rect)
    
    # Título de la clase
    ax.text(x + width/2, y + height - 0.3, nombre, 
            ha='center', va='center', fontsize=12, fontweight='bold')
    
    # Línea separadora después del título
    ax.plot([x + 0.2, x + width - 0.2], [y + height - 0.6, y + height - 0.6], 
            'k-', linewidth=1)
    
    # Atributos
    attr_y = y + height - 1.0
    for attr in atributos:
        ax.text(x + 0.3, attr_y, attr, ha='left', va='center', fontsize=9)
        attr_y -= 0.3
    
    # Línea separadora entre atributos y métodos
    sep_y = attr_y + 0.1
    ax.plot([x + 0.2, x + width - 0.2], [sep_y, sep_y], 'k-', linewidth=1)
    
    # Métodos
    method_y = sep_y - 0.2
    for method in metodos:
        ax.text(x + 0.3, method_y, method, ha='left', va='center', fontsize=9)
        method_y -= 0.3

# Función para crear enum
def crear_enum(ax, x, y, width, height, nombre, valores, color='lightyellow'):
    # Caja principal
    rect = FancyBboxPatch((x, y), width, height, 
                         boxstyle="round,pad=0.1", 
                         facecolor=color, 
                         edgecolor='black', 
                         linewidth=1.5)
    ax.add_patch(rect)
    
    # Título del enum
    ax.text(x + width/2, y + height - 0.3, f"<<enum>>", 
            ha='center', va='center', fontsize=9, style='italic')
    ax.text(x + width/2, y + height - 0.6, nombre, 
            ha='center', va='center', fontsize=12, fontweight='bold')
    
    # Línea separadora
    ax.plot([x + 0.2, x + width - 0.2], [y + height - 0.9, y + height - 0.9], 
            'k-', linewidth=1)
    
    # Valores del enum
    valor_y = y + height - 1.2
    for valor in valores:
        ax.text(x + 0.3, valor_y, valor, ha='left', va='center', fontsize=9)
        valor_y -= 0.3

# Función para crear relaciones
def crear_relacion(ax, x1, y1, x2, y2, tipo="simple", etiqueta=""):
    # Dibujar línea
    ax.plot([x1, x2], [y1, y2], 'k-', linewidth=1.5)
    
    # Agregar etiqueta si existe
    if etiqueta:
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2
        ax.text(mid_x, mid_y + 0.2, etiqueta, ha='center', va='center', 
                fontsize=8, bbox=dict(boxstyle="round,pad=0.2", facecolor='white'))

# Crear las clases

# 1. Usuario
crear_clase(ax, 1, 8, 3.5, 3.5, "Usuario",
           ["- dni: String",
            "- nombre: String", 
            "- correoElectronico: String",
            "- estaBloqueado: boolean",
            "- montoMulta: double"],
           ["+ Usuario(dni, nombre, correo)",
            "+ bloquear(monto): void",
            "+ pagarMulta(): void",
            "+ realizarPrestamo(): Prestamo",
            "+ realizarReserva(): Reserva"],
           'lightblue')

# 2. Libro
crear_clase(ax, 6, 8, 3.5, 3.5, "Libro",
           ["- isbn: String",
            "- titulo: String",
            "- autor: String", 
            "- categoria: String",
            "- estado: EstadoLibro"],
           ["+ Libro(isbn, titulo, autor)",
            "+ prestar(): void",
            "+ devolver(): void",
            "+ estaDisponible(): boolean"],
           'lightgreen')

# 3. Prestamo
crear_clase(ax, 11, 8, 4, 3.5, "Prestamo",
           ["- idPrestamo: int",
            "- fechaPrestamo: LocalDate",
            "- fechaDevolucionEsperada: LocalDate",
            "- fechaDevolucionReal: LocalDate"],
           ["+ Prestamo(usuario, libro)",
            "+ calcularMulta(): double",
            "+ marcarComoDevuelto(): void",
            "+ estaVencido(): boolean"],
           'lightyellow')

# 4. Reserva
crear_clase(ax, 1, 3.5, 3.5, 3.5, "Reserva",
           ["- idReserva: int",
            "- fechaReserva: LocalDate",
            "- fechaExpiracion: LocalDate"],
           ["+ Reserva(usuario, libro)",
            "+ convertirAPrestamo(): Prestamo",
            "+ estaVigente(): boolean",
            "+ cancelar(): void"],
           'lightcoral')

# 5. Bibliotecario
crear_clase(ax, 6, 3.5, 3.5, 2.5, "Bibliotecario",
           ["- idBibliotecario: int",
            "- nombre: String"],
           ["+ Bibliotecario(id, nombre)"],
           'lightgray')

# 6. EstadoLibro (Enum)
crear_enum(ax, 11, 3.5, 3, 2.5, "EstadoLibro",
          ["DISPONIBLE",
           "PRESTADO", 
           "EN_RESERVA"],
          'lightyellow')

# Crear relaciones
# Usuario -> Prestamo
crear_relacion(ax, 4.5, 9.5, 11, 9.5, etiqueta="1..* realiza")

# Usuario -> Reserva  
crear_relacion(ax, 2.75, 8, 2.75, 7, etiqueta="1..* hace")

# Libro -> Prestamo
crear_relacion(ax, 9.5, 9.5, 11, 9.5, etiqueta="1..* es prestado")

# Libro -> Reserva
crear_relacion(ax, 7.75, 8, 2.75, 7, etiqueta="1..* es reservado")

# Libro -> EstadoLibro
crear_relacion(ax, 9.5, 8, 11, 6, etiqueta="tiene")

# Título del diagrama
ax.text(8, 11.5, "Sistema de Gestión de Biblioteca - Diagrama de Clases UML", 
        ha='center', va='center', fontsize=16, fontweight='bold')

# Guardar el diagrama
plt.tight_layout()
plt.savefig('/home/cristian-gimenez/Escritorio/Diagrama UML/DiagramaUML/diagrama_biblioteca_uml.png', 
            dpi=300, bbox_inches='tight')
plt.show()

print("¡Diagrama UML generado exitosamente!")
print("El archivo se guardó como: diagrama_biblioteca_uml.png")
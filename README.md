# Asados El Macanón - App Desarrollada en Kivy

Esta aplicación es un sistema de gestión de pedidos digital diseñado para modernizar la experiencia en restaurantes. 

## ¿Qué hace la app?
La aplicación simula el flujo completo de un cliente en un restaurante:
1. **Pantalla de Bienvenida:** Identidad visual con el logo del restaurante.
2. **Navegación por Categorías:** Clasificación dinámica (Comidas, Bebidas, Postres) cargada desde una base de datos local JSON.
3. **Gestión de Carrito:** Permite añadir múltiples productos y visualizar el subtotal de forma instantánea.
4. **Procesamiento de Pago:** Simula la conexión con una pasarela bancaria mediante un sistema de retraso (Clock) y ventanas emergentes (Popups).
5. **Facturación Digital:** Genera automáticamente un archivo de texto (`Factura_Asados_Macanon.txt`) con el detalle de la compra, cálculo de IVA (15%) y total final.

## Cómo ejecutarla

### Opción A: Usuario Final (Ejecutable)
1. Ubique la carpeta `dist`.
2. Ejecute el archivo **`Asados El Macanon.exe`**.

### Opción B: Desarrollador (Código Fuente)
Si gusta ejecutar el código desde VS Code o Terminal:
1. **Entorno:** Asegúrese de tener activo su entorno virtual: `kivy_venv\Scripts\activate`.
2. **Dependencias:** Tener instalado Kivy y PyInstaller.
3. **Ejecución:** Ejecutar el comando:
   $bash
   python main.py

###   Requisitos del Sistema ###
Archivos necesarios en la raíz: menu.kv, menu_data.json, FondoLogo.jpg, README.md.
El sistema genera facturas automáticamente en la misma ubicación del ejecutable.

1. **Guardar el archivo:** Copiar el texto de arriba y guárdalo como `README.md` en la misma carpeta donde esta el `main.py`.
2. **Verificar el `.spec`:** Verificarque PyInstaller lo incluya

3. **Ejecutar el comando final:**
   $bash
pyinstaller --clean "Asados El Macanon.spec"
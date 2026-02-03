import json
import os
import sys
from datetime import datetime

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty, ListProperty, NumericProperty
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.resources import resource_add_path
from kivy.config import Config

Config.set('graphics', 'width', '360')
Config.set('graphics', 'height', '640')
Config.set('graphics', 'resizable', 'False')

resource_add_path(resource_path('.'))

class WelcomeScreen(Screen):
    pass
class AcercaScreen(Screen):
    def on_pre_enter(self):
        ruta = resource_path('README.md')
        try:
            if os.path.exists(ruta):
                with open(ruta, 'r', encoding='utf-8') as f:
                    self.ids.contenido_readme.text = f.read()
            else:
                self.ids.contenido_readme.text = "Error: El archivo README.md no se encuentra en el paquete."
        except Exception as e:
            self.ids.contenido_readme.text = f"Error al leer el archivo: {e}"
    pass
class CategoryScreen(Screen):
    pass
class ProductScreen(Screen):
    category_name = StringProperty("")

class CarritoScreen(Screen):
    total_pagar = NumericProperty(0)
    
    def on_pre_enter(self):
        app = App.get_running_app()
        
        self.total_pagar = sum(float(item.get('precio', 0)) for item in app.carrito)
        
        container = self.ids.container_carrito
        container.clear_widgets()
        
        for p in app.carrito:
            item = ItemCarrito()
            item.p_nombre = p['nombre']
            item.p_precio = f"{float(p['precio']):.2f}"
            container.add_widget(item)
            
    def vaciar_carrito(self):
        app = App.get_running_app()
        app.carrito = []
        self.on_pre_enter() 

class ProductoItem(BoxLayout):
    p_nombre = StringProperty("")
    p_precio = StringProperty("")
    
    def comprar(self):
        app = App.get_running_app()
        app.carrito.append({"nombre": self.p_nombre, "precio": self.p_precio})
        print(f"Agregado: {self.p_nombre}") 

class ItemCarrito(BoxLayout):
    p_nombre = StringProperty("")
    p_precio = StringProperty("")

class MenuApp(App):
    carrito = ListProperty([])

    def build(self):
        try:
            with open(resource_path('menu_data.json'), 'r', encoding='utf-8') as f:
                self.menu_completo = json.load(f)
        except Exception as e:
            print(f"Error cargando JSON: {e}")
            self.menu_completo = []

        sm = ScreenManager()
        sm.add_widget(WelcomeScreen(name='welcome'))
        sm.add_widget(CategoryScreen(name='categories'))
        sm.add_widget(ProductScreen(name='products'))
        sm.add_widget(CarritoScreen(name='carrito_ver'))
        sm.add_widget(AcercaScreen(name='acerca_de'))
        return sm
    
    def mostrar_acerca_de(self):
        import subprocess
        import os

        ruta = resource_path('README.md')

        try:
            os.startfile(ruta)
        except Exception as e:
            print(f"Error abriendo archivo: {e}")

    def mostrar_categoria(self, nombre_cat):
        pantalla_prods = self.root.get_screen('products')
        pantalla_prods.category_name = nombre_cat
        container = pantalla_prods.ids.container_prods
        container.clear_widgets()

        for p in self.menu_completo:
            if p['categoria'] == nombre_cat:
                item = ProductoItem()
                item.p_nombre = p['nombre']
                item.p_precio = str(p['precio'])
                container.add_widget(item)
        
        self.root.current = 'products'
        pantalla_prods = self.root.get_screen('products')
        pantalla_prods.category_name = nombre_cat
        container = pantalla_prods.ids.container_prods
        container.clear_widgets()
        
        for p in self.menu_completo:
            if p['categoria'] == nombre_cat:
                item = ProductoItem(p_nombre=p['nombre'], p_precio=str(p['precio']))
                container.add_widget(item)
        
        self.root.current = 'products'

    def procesar_pago(self):
        if len(self.carrito) > 0:

            
            self.popup_espera = Popup(
                title="Procesando Pago",
                content=Label(text="Comunicándose con el banco...\nPor favor espere."),
                size_hint=(0.8, 0.3),
                auto_dismiss=False
            )
            self.popup_espera.open()

            Clock.schedule_once(self.confirmar_y_generar_factura, 2)
        else:
            Popup(title="Error", content=Label(text="El carrito está vacío"), size_hint=(0.7, 0.3)).open()
    
    def mostrar_popup_factura(self, texto):
        from kivy.uix.textinput import TextInput
        from kivy.uix.button import Button
        
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        visor = TextInput(
            text=texto,
            readonly=True,
            font_name='Courier', 
            background_color=(0, 0, 0, 1),
            foreground_color=(1, 1, 1, 1),
            font_size='14sp'
        )
        
        btn_cerrar = Button(text="CERRAR Y FINALIZAR", size_hint_y=0.2)
        
        layout.add_widget(visor)
        layout.add_widget(btn_cerrar)
        
        popup = Popup(
            title="Recibo de Compra Digital",
            content=layout,
            size_hint=(0.9, 0.9)
        )
    
    def confirmar_y_generar_factura(self, dt):
        self.popup_espera.dismiss()
        
        nombre_archivo = "Factura_Asados_Macanon.txt"
        fecha_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        total = sum(float(item['precio']) for item in self.carrito)
        
        try:
            subtotal = total
            iva = subtotal * 0.15
            total_final = subtotal + iva

            with open(nombre_archivo, "w", encoding="utf-8") as f:
                f.write("========== LOS ASADOS DEL MACANÓN ==========\n")
                f.write("                FACTURA DE VENTA             \n")
                f.write(f"  Fecha: {fecha_hora}\n")
                f.write("-" * 44 + "\n")
                for item in self.carrito:
                    f.write(f"{item['nombre']:<28} L. {float(item['precio']):>10.2f}\n")
                f.write("-" * 44 + "\n")
                f.write(f"{'SUBTOTAL:':<28} L. {subtotal:>10.2f}\n")
                f.write(f"{'IVA 15%:':<28} L. {iva:>10.2f}\n")
                f.write(f"{'TOTAL A PAGAR:':<28} L. {total_final:>10.2f}\n")
                f.write("============================================\n")
                f.write("         ¡Gracias por su compra!            \n")
            
            with open(nombre_archivo, "r", encoding="utf-8") as f:
                contenido_leido = f.read()
            
            self.mostrar_popup_factura(contenido_leido)
            
        except Exception as e:
            from kivy.uix.label import Label
            from kivy.uix.popup import Popup
            Popup(title="Error Factura", content=Label(text=f"No se pudo crear: {e}"), size_hint=(0.8, 0.4)).open()

    def mostrar_popup_factura(self, texto):
        from kivy.uix.textinput import TextInput
        from kivy.uix.button import Button
        from kivy.uix.boxlayout import BoxLayout
        from kivy.uix.popup import Popup

        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        visor = TextInput(
            text=texto, 
            readonly=True, 
            font_name='RobotoMono-Regular',
            font_size='13sp',
            background_color=(0, 0, 0, 1), 
            foreground_color=(1, 1, 1, 1),
            padding=[10, 10]
        )
        
        btn_cerrar = Button(
            text="FINALIZAR Y VOLVER AL MENÚ", 
            size_hint_y=0.2, 
            background_color=(0.8, 0, 0, 1)
        )
        
        layout.add_widget(visor)
        layout.add_widget(btn_cerrar)
        
        popup = Popup(title="Recibo de Compra Digital", content=layout, size_hint=(0.9, 0.9))
        
        btn_cerrar.bind(on_release=lambda x: self.limpiar_todo(popup))
        popup.open()

    def limpiar_todo(self, popup):
        popup.dismiss()
        self.carrito = []
        self.root.current = 'welcome'
            
if __name__ == '__main__':
    MenuApp().run()
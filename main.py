import flet as ft
import hashlib
import os
import sys
from pantallas.inicio import pantalla_inicio
from pantallas.informacion import pantalla_informacion
from pantallas.comparador import pantalla_excel_suma

def pageone():
    partes = ["c5920626", "6d9f0902", "e21b9d39", "7e663337",
              "675c3bbb", "d507046c", "2550fcad", "039270d2"]
    return "".join(partes) 

def estilo_textfield(textfield):
    textfield.border_radius = 12
    textfield.border_color = ft.Colors.BLUE_GREY_100
    textfield.content_padding = 15
    return textfield

def generar_h(texto: str) -> str:
    return hashlib.sha256(texto.encode()).hexdigest()

def get_icon_path(filename: str):
    """
    Devuelve la ruta absoluta del archivo, compatible con Nuitka (--onefile).
    """
    if hasattr(sys, "_MEIPASS"):  # Para ejecutables empaquetados
        return os.path.join(sys._MEIPASS, filename)
    return os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), filename)

def main(page: ft.Page):
    page.title = "CDEX"
    page.window.icon = get_icon_path("icono.ico")

    # Tamaños iniciales y mínimos
    page.window.maximized = True
    page.window.min_width = 1200
    page.window.min_height = 600
    page.window.resizable = True
    page.bgcolor = ft.Colors.BLUE_GREY_50

    def verificacionDura(e):
        clave_ingresada = input_clave.value.strip()
        if generar_h(clave_ingresada) == pageone():
            page.clean()
            page.on_route_change = route_change
            page.go("/")
        else:
            lbl_error.value = "Clave incorrecta"
            page.update()

    input_clave = estilo_textfield(
        ft.TextField(password=True, hint_text="Ingrese la clave", width=200, on_submit=verificacionDura)
    )
    btn_login = ft.ElevatedButton("Ingresar", on_click=verificacionDura, bgcolor=ft.Colors.BLUE, color=ft.Colors.WHITE)
    lbl_error = ft.Text(value="", color="red")

    login_view = ft.Container(
        content=ft.Column(
            [
                ft.Text("Acceso protegido", size=20, weight="bold", color=ft.Colors.BLUE_GREY_700),
                input_clave,
                btn_login,
                lbl_error,
            ],
            alignment="center",
            horizontal_alignment="center",
        ),
        alignment=ft.alignment.center,
        expand=True,
    )

    page.add(login_view)

    def route_change(e):
        page.views.clear()
        if page.route == "/":
            page.views.append(pantalla_inicio(page))
        elif page.route == "/informacion":
            page.views.append(pantalla_informacion(page))
        elif page.route == "/comparador":
            page.views.append(pantalla_excel_suma(page))
        page.update()

ft.app(target=main)

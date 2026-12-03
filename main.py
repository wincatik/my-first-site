
import flet as ft


def main(page: ft.Page):
    page.title = "Nexus"
    page.theme_mode = ft.ThemeMode.DARK
    page.theme = ft.Theme(
        color_scheme_seed=ft.Colors.BLUE,
        use_material3=True
    )
    page.bgcolor = "#10131A"
    page.padding = 20

    counter = 0

    def update_counter(e):
        nonlocal counter
        counter += 1
        counter_text.value = f"Нажатий: {counter}"
        page.update()

    counter_text = ft.Text("Нажатий: 0", size=18)

    def home():
        page.controls.clear()
        page.add(
            ft.Column(
                [
                    ft.Row(
                        [
                            ft.Icon(ft.Icons.CIRCLE, color=ft.Colors.BLUE, size=32),
                            ft.Text("NEXUS", size=30, weight=ft.FontWeight.BOLD),
                        ]
                    ),
                    ft.Text("Твоё пространство", color="#AAB4C5"),
                    ft.Container(height=10),
                    ft.Card(
                        content=ft.Container(
                            padding=20,
                            content=ft.Column(
                                [
                                    ft.Text("Добро пожаловать!", size=23),
                                    ft.Text("Твоё первое приложение на Flet."),
                                    ft.FilledButton(
                                        "Нажми меня",
                                        icon=ft.Icons.TOUCH_APP,
                                        on_click=update_counter
                                    ),
                                    counter_text
                                ],
                                spacing=15
                            )
                        )
                    ),
                    ft.Text("Разделы", size=22, weight=ft.FontWeight.BOLD),
                    ft.Card(
                        content=ft.ListTile(
                            leading=ft.Icon(ft.Icons.CODE),
                            title=ft.Text("Python"),
                            subtitle=ft.Text("Работает на Flet")
                        )
                    ),
                    ft.Card(
                        content=ft.ListTile(
                            leading=ft.Icon(ft.Icons.PHONE_ANDROID),
                            title=ft.Text("Android"),
                            subtitle=ft.Text("Готов к дальнейшей сборке")
                        )
                    ),
                    ft.FilledButton(
                        "О приложении",
                        icon=ft.Icons.INFO,
                        on_click=about
                    )
                ],
                scroll=ft.ScrollMode.AUTO,
                expand=True
            )
        )
        page.update()

    def about(e):
        page.controls.clear()
        page.add(
            ft.Column(
                [
                    ft.Text("О Nexus", size=30, weight=ft.FontWeight.BOLD),
                    ft.Text("Версия 1.0.0"),
                    ft.Text("Создано на Python + Flet."),
                    ft.OutlinedButton("Назад", on_click=lambda e: home())
                ],
                spacing=20
            )
        )
        page.update()

    home()


ft.run(
    main,
    view=ft.AppView.WEB_BROWSER,
    host="127.0.0.1",
    port=8550
)

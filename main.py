import flet as ft
import translate


class NumberOfLangMenu(ft.Dropdown):
    def __init__(self, on_change):
        super().__init__(
            width=60,
            # height=40,
            dense=True,
            border=ft.border.all(0),
            padding=0,
            alignment=ft.alignment.top_center,
            border_width=0,
            fill_color="transparent",
            # hint_text="Choose",
            hint_style=ft.TextStyle(
                weight=ft.FontWeight.NORMAL,                
                size=14,
                color=ft.Colors.SECONDARY,
                ),
            text_style=ft.TextStyle(
                weight=ft.FontWeight.NORMAL,
                size=15,
                color=ft.Colors.SECONDARY,
                ),
            options=[
                ft.dropdown.Option("1"),
                ft.dropdown.Option("2"),
                ft.dropdown.Option("3"),
                ft.dropdown.Option("4"),
            ],
            on_change=on_change,
        )            

class LangDropDown(ft.Dropdown):
    def __init__(self, lang_list, on_change, hint_text):
        super().__init__(
            padding=0,
            options=[
                ft.dropdown.Option(list(lang_list.keys())[x]) for x in range(len(lang_list))
            ],
            height=40,
            width=140,
            max_menu_height=300,
            border_width=0,
            dense=True,
            hint_style=ft.TextStyle(size=14, color=ft.Colors.PRIMARY),
            text_style=ft.TextStyle(size=14, color=ft.Colors.PRIMARY),
        )
        self.on_change = on_change
        self.hint_text = hint_text

class AppTextField(ft.TextField):
    def __init__(self, label=None):
        super().__init__(
            label=label,
            multiline=True,
            min_lines=3,
            max_lines=8,
            autofocus=True,
            content_padding=ft.padding.symmetric(horizontal=0),
            border=ft.InputBorder.NONE,
            text_style=ft.TextStyle(
                height=1.1,
            ),            
        )    

class SourceText(ft.Container):
    def __init__(self, translate_clicked):
        super().__init__(
            expand=True,
            border_radius=6,
            bgcolor="white",
            padding=ft.padding.only(top=0, left=8, right=8, bottom=3),
        )

        # Choose target language (currently not set -> auto-detection)
        self.choose_lang = LangDropDown(
            lang_list=translate.source_languages,
            on_change=self.source_lang_chosen,
            hint_text="Transte from..",
        )

        self.text = AppTextField("Enter or paste text")
        
        self.translate_clicked = translate_clicked

        self.content = ft.Column(
            spacing=2,
            controls=[
                self.text,
                ft.Row(
                    controls=[
                        ft.IconButton(icon=ft.Icons.CLEAR, tooltip="Clear text", on_click=self.clear_on_click, icon_size=20),
                        ft.OutlinedButton(
                            height=35,
                            text="Paste", 
                            on_click=self.paste_on_click, 
                            icon=ft.Icons.CONTENT_PASTE,
                        ),
                        ft.FilledButton(
                            height=35,
                            text="Translate", 
                            tooltip="Translate into all selected languages", 
                            on_click=self.translate_clicked,
                            icon=ft.Icons.TRANSLATE,
                            ),
                        ft.Container(width=5),
                    ],
                    alignment=ft.MainAxisAlignment.END,
                ),
            ]
        )

    def source_lang_chosen(self, e):
        source_lang = self.choose_lang.value
        print(f"{source_lang} ({lang_list.lang_code[source_lang]}) is chosen as source language")

    def paste_on_click(self, e):
        try:
            get_paste = self.page.get_clipboard()
            print(f"Text pasted: {get_paste}")
            self.text.value += get_paste
            self.update()
        except:
            print(f"No text in clipboard")
        

    def clear_on_click(self, e):
        print(f"Textfield cleared")
        self.text.value = ""
        self.update()


class TranslatedText(ft.Container):
    def __init__(self, lang_num, target_lang, results):
        super().__init__(
            # height=150,
            border=ft.border.all(1),
            border_radius=6,
            padding=ft.padding.only(top=0, left=0, right=0, bottom=5),
            bgcolor="white",
        )

        self.lang_num = lang_num
        self.target_lang = target_lang
        self.results = results

        self.choose_lang = LangDropDown(
            lang_list=translate.target_languages,
            on_change=self.target_lang_chosen,
            hint_text="Translate into..",
        )

        self.copy_button = ft.IconButton(
                icon=ft.Icons.CONTENT_COPY,
                # icon_size=35, 
                icon_color=ft.Colors.PRIMARY,
                tooltip="Copy", 
                on_click=self.copy_on_click)
        
        self.text = AppTextField()

        self.content = ft.Column(
            spacing=0,
            controls=[
                ft.Row(
                    controls=[
                        self.choose_lang, 
                        # self.copy_button
                        ], 
                    spacing=20),
                ft.Container(content=self.text, padding=ft.padding.symmetric(horizontal=5)),
            ]
        )

    def target_lang_chosen(self, e):
        self.target_lang = self.choose_lang.value
        print(f"{self.choose_lang.value} is chosen as target language {self.lang_num + 1}")


    # Not working properly
    def copy_on_click(self, e):
        get_text = self.text.value
        print(f"Copied text: {get_text}")
        
        print(f"self.page: {self.page}")
        print(f"self.parent: {self.parent}")
        
        self.page.set_clipboard(get_text)
        print(f"get_clipboard() -> {self.page.get_clipboard()}\n")
        self.page.show_snack_bar(
            ft.SnackBar(
                content=ft.Text(f"Text copied!"),
                behavior=ft.SnackBarBehavior.FLOATING,
                width=120,
                open=True)
            )
        # self.page.update()


class Landing(ft.Container):  # DEPLOYED
    def __init__(self):
        super().__init__(
            theme=ft.Theme(color_scheme_seed="lime"),
        )

        self.title = ft.Text(
            value="Poly",
            size=30
        )

        self.subtitle = ft.Text(
            value="Multi-lingual translation",
            size=15
        )

        self.content = ft.Column(
            controls=[
                self.title, 
                self.subtitle
            ],
            expand=True
        )


### APP CLASS ###
class Polygloo(ft.Container):
    def __init__(self):
        super().__init__(
            expand=True,
            padding=ft.padding.only(left=2, right=2),
            border_radius=5,            
        )

        self.number_of_target_lang = 3
        self.source_lang = None
        self.target_lang = [[] for i in range(self.number_of_target_lang)]
        self.source_text = ""
        self.results = ["" for i in range(self.number_of_target_lang)]

        self.source_panel = ft.Container(
                                content=SourceText(translate_clicked=self.translate_all_on_click),
                            )
                  
        self.target_panel = ft.Column(
            controls=[TranslatedText(x, self.target_lang[x], self.results[x]) for x in range(self.number_of_target_lang)],
        )
        
        self.num_lang_menu = ft.Container(
            content=NumberOfLangMenu(self.num_lang_selected),
            alignment=ft.alignment.bottom_right,
        )

        self.content=ft.Column(
            expand=True,
            controls=[

                # Source text
                self.source_panel,

                # Choose Number of Target Languages -> moved to appbar on top
                # self.num_lang_menu,

                # Scrollable Part
                ft.Column(
                    expand=True,
                    scroll=ft.ScrollMode.AUTO,
                    controls=[
                        # Translation texts
                        ft.Container(
                            content=self.target_panel,
                            margin=ft.margin.only(top=10, left=10, right=0, bottom=20),
                        ),  
                                                        
                        # Bottom
                        ft.Container(
                            expand=True,
                            alignment=ft.alignment.bottom_center,
                            content= ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=5,
                                controls=[
                                    ft.Container(height=50),
                                    ft.Image(
                                        src=f"icon_cropped.png",
                                        width=30,
                                        height=30,
                                    ),
                                    ft.Text(
                                        size=11,
                                        color=ft.Colors.SECONDARY,
                                        spans=[
                                            ft.TextSpan(
                                                "Icon created by Icongeek26", 
                                                url="https://www.flaticon.com/authors/icongeek26",
                                            )
                                        ]
                                    )
                                ]
                            )
                        ),                        
                    ]
                ),
            

            ]
        )

            
    def update_target_panel(self):
        self.target_panel.controls = [TranslatedText(x, self.target_lang[x], self.results[x]) for x in range(self.number_of_target_lang)]

    def num_lang_selected(self, e):
        match e.control.value:                        
            case "1": self.number_of_target_lang = 1
            case "2": self.number_of_target_lang = 2
            case "3": self.number_of_target_lang = 3
            case "4": self.number_of_target_lang = 4

        self.target_panel.controls.clear()
        self.target_lang = [[] for i in range(self.number_of_target_lang)]
        self.results = ["" for i in range(self.number_of_target_lang)]
        self.update_target_panel()

        self.update()

    def translate_all_on_click(self, e):
        source_text = self.source_panel.content.text.value
        results = self.results
        target_lang = self.target_lang
        target_panel = self.target_panel
        print(f"source text: {source_text}")
        print(f"Current API: {translate.auth_key}")

        # translate texts
        if source_text:
            for i, panel in enumerate(target_panel.controls):
                if panel.target_lang:
                    results[i] = translate.translator.translate_text(source_text, target_lang=translate.target_languages[panel.target_lang])
                    panel.text.value = results[i]
                    print(f"translation: {panel.target_lang} {translate.target_languages[panel.target_lang]} - {results[i].text}")

        self.update()


### SETTINGS CLASS ###

class APIKey(ft.Container):
    def __init__(self, service, page):
        super().__init__(
            margin=ft.margin.only(top=5, left=0, right=0, bottom=5),
            blur=(0, 10),
        )

        self.service = ft.Text(service)
        self.page = page

        self.key = ft.TextField(
            width=400,
            label=self.service.value,
            content_padding=ft.padding.only(top=0, left=10, right=10, bottom=0),
            border=ft.InputBorder.NONE,
            bgcolor="white",
            value=translate.auth_key,
            on_submit=self.set_key,
        )
        
        self.submit_button = ft.ElevatedButton(text="OK", on_click=self.set_key)

        self.content = ft.Column(
            controls=[
                ft.Row(
                    wrap=True,
                    controls=[
                        self.key, 
                        self.submit_button
                        ]
                    ),
                ft.Text(
                    size=13,
                    color=ft.Colors.SECONDARY,
                    spans=[
                        ft.TextSpan(
                            "   You don't have an API key?", 
                            url="https://www.deepl.com/pro#developer",                        
                        )
                    ]
                ),
              ]
            )
        
    def set_key(self, e):
        new_key = self.key.value
        translate.save_config(new_key)
        translate.auth_key = new_key
        print(f"API Key for {self.service.value} has been set to: {new_key}")
                    
        if translate.is_valid_key(new_key):
            translate.update_translator()
            
            show_snack_bar(self.page, "API Key successfully registered! Redirecting to Home...")
            self.page.update()
            self.page.go("/")
            
        else:
            show_snack_bar(self.page, "Enter a valid API Key")            
            self.page.update()
            

class APIKeyNotAvailable(APIKey):
    def __init__(self, service):
        super().__init__(service)
        
        self.key.bgcolor="grey"
        self.key.read_only=True
        
class Settings(ft.Container):
    def __init__(self, page):
        super().__init__(
            padding=10,
        )
        self.page = page

        self.content = ft.Column(
            controls=[
                ft.Text("Enter your API keys"),
                APIKey("DeepL", self.page),
                # APIKeyNotAvailable("Google Translate (Currently Unavailable)"),
                # APIKeyNotAvailable("Chat GPT (Currently Unavailable)"),
            ]
        )

def show_snack_bar(page, message, duration=1500):
    snack_bar = ft.SnackBar(content=ft.Text(message))
    page.overlay.append(snack_bar)
    snack_bar.open = True
    page.update()


### MAIN ###

def main(page: ft.Page):
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.update()

    app = Polygloo()

    appbar = ft.AppBar(
        actions=[
            ft.Text("Target panels  ", color=ft.Colors.SECONDARY),
            NumberOfLangMenu(app.num_lang_selected),
            ft.Container(width=20),
            ft.IconButton(
                icon=ft.Icons.VPN_KEY,
                tooltip="Change API Key",
                icon_color=ft.Colors.PRIMARY,
                on_click=lambda _: page.go("/settings")
            ),
            ft.Container(width=20),
        ]    
    )
    
    def check_api_key():
        return translate.is_valid_key(translate.auth_key)

    def route_change(route):
        page.views.clear()
        troute = ft.TemplateRoute(page.route)

        if troute.match("/"):
            if not check_api_key():
                page.go("/settings")
            else:
                app.update_target_panel()
                page.views.append(
                    ft.View(
                        "/",
                        controls=[
                            appbar,
                            app,
                        ],
                    )
                )
        elif troute.match("/settings"):
            page.views.append(
                ft.View(
                    "/settings",
                    [
                        ft.Container(height=5),
                        ft.IconButton(
                            icon=ft.Icons.ARROW_BACK,
                            tooltip="Back",
                            on_click=back_to_main_page,
                        ),
                        ft.SafeArea(Settings(page)),
                    ],
                )
            )
        page.update()

    def back_to_main_page(e):
        if not translate.is_valid_key(translate.auth_key):
            show_snack_bar(page, "Enter a valid API key to go to Home", duration=2500)
            page.snack_bar.open = True
            page.update()
        else:
            page.go("/")

            
    def view_pop(view):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)

    translate.update_translator()
    
    page.on_route_change = route_change
    page.on_view_pop = view_pop
    page.go(page.route)

ft.app(main)

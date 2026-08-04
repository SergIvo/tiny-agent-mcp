import customtkinter as ctk


ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


class MCPConfigApp(ctk.CTk):
    def __init__(self, mcp_server):
        super().__init__()
        self.title("MCP Server Configurator")
        self.geometry("400x250")
        self.resizable(False, False)

        self.label = ctk.CTkLabel(
            self,
            text="Настройка MCP Сервера",
            font=("Arial", 16, "bold")
        )
        self.label.pack(pady=20)

        self.port_entry = ctk.CTkEntry(
            self,
            placeholder_text="Введите порт (например, 8008)"
        )
        self.port_entry.insert(0, "8008")
        self.port_entry.pack(pady=10)

        self.start_btn = ctk.CTkButton(
            self,
            text="Запустить сервер",
            command=self.start_server,
            fg_color="green"
        )
        self.start_btn.pack(pady=10)

        self.status_label = ctk.CTkLabel(
            self,
            text="Статус: Остановлен",
            text_color="gray"
        )
        self.status_label.pack(pady=10)

        self.mcp_server = mcp_server
        self.server_loop = None
        self.server_thread = None
        self.port = 8008

    def start_server(self):
        self.port = int(self.port_entry.get())
        self.status_label.configure(
            text=f"Статус: Запуск на порту {self.port}...",
            text_color="orange"
        )
        self.start_btn.configure(state="disabled")

        self.mcp_server.start(
            self.port,
            self.notifiy_on_server_start,
            self.notify_on_server_failure
        )

    def show_server_is_running(self):
        self.start_btn.configure(
            state="normal",
            text="Остановить сервер",
            command=self.stop_server,
            fg_color="red"
        )
        self.status_label.configure(
            text=f"Статус: Работает на порту {self.port}",
            text_color="green"
        )

    def notifiy_on_server_start(self):
        self.after(10, self.show_server_is_running)

    def notify_on_server_failure(self, error_msg):
        self.after(
            0,
            lambda: self.status_label.configure(
                text="Статус: Ошибка при запуске сервера",
                text_color="red"
            )
        )
        self.after(
            0,
            lambda: self.start_btn.configure(
                text="Запустить сервер",
                command=self.start_server,
                fg_color="green"
            )
        )

    def stop_server(self):
        if self.mcp_server.is_alive():
            self.status_label.configure(
                text="Статус: Остановка...",
                text_color="orange"
            )
            self.start_btn.configure(state="disabled")

            self.mcp_server.stop()
            self.monitor_shutdown()

    def monitor_shutdown(self):
        if self.server_thread and self.server_thread.is_alive():
            self.after(200, self.monitor_shutdown)
        else:
            self.start_btn.configure(
                state="normal",
                text="Запустить сервер",
                command=self.start_server,
                fg_color="green"
            )
            self.status_label.configure(
                text="Статус: Остановлен",
                text_color="grey"
            )
            self.server_thread = None
            self.server_loop = None

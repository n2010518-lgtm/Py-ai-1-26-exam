import json
import os
from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Header, Footer, Button, Input, DataTable, TabbedContent, TabPane, Static

DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")


class CinemaTUI(App):
    TITLE = "🎬 Cinema Management System"
    SUB_TITLE = "Управление кинотеатром"

    CSS = """
    Screen { background: $surface; }
    .form-panel { width: 38; padding: 1 2; border-right: heavy $primary; height: 100%; }
    .table-panel { width: 1fr; padding: 1 2; height: 100%; }
    .section-title { text-style: bold; color: $accent; margin-bottom: 1; }
    Input { margin-bottom: 1; }
    Button { width: 100%; margin-bottom: 1; }
    DataTable { height: 1fr; border: round $primary; }
    #status_bar { dock: bottom; height: 3; padding: 1 2; background: $panel; text-style: bold; }
    """

    BINDINGS = [("q", "quit", "Выход"), ("s", "save_manual", "Сохранить")]

    def __init__(self):
        super().__init__()
        self.movies, self.halls, self.sessions, self.bookings = [], [], [], []
        self.load_data()

    def load_data(self) -> None:
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    d = json.load(f)
                    self.movies = d.get("movies", [])
                    self.halls = d.get("halls", [])
                    self.sessions = d.get("sessions", [])
                    self.bookings = d.get("bookings", [])
            except Exception:
                pass

    def save_data(self) -> None:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump({"movies": self.movies, "halls": self.halls, "sessions": self.sessions, "bookings": self.bookings}, f, ensure_ascii=False, indent=4)

    def action_save_manual(self) -> None:
        self.save_data()
        self.notify("Данные сохранены в data.json")

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        with TabbedContent():
            with TabPane("🎬 Фильмы"):
                with Horizontal():
                    with Vertical(classes="form-panel"):
                        yield Static("➕ Добавить фильм", classes="section-title")
                        yield Input(placeholder="Название фильма", id="m_title")
                        yield Input(placeholder="Жанр", id="m_genre")
                        yield Input(placeholder="Длительность (мин)", id="m_dur")
                        yield Button("Добавить фильм", id="btn_add_movie", variant="success")
                        yield Static("🗑️ Удалить фильм", classes="section-title")
                        yield Input(placeholder="ID фильма", id="m_del_id")
                        yield Button("Удалить фильм", id="btn_del_movie", variant="error")
                    with Vertical(classes="table-panel"):
                        yield DataTable(id="tbl_movies")

            with TabPane("🏛️ Кинозалы"):
                with Horizontal():
                    with Vertical(classes="form-panel"):
                        yield Static("➕ Добавить кинозал", classes="section-title")
                        yield Input(placeholder="Название зала", id="h_name")
                        yield Input(placeholder="Количество рядов", id="h_rows")
                        yield Input(placeholder="Мест в ряду", id="h_seats")
                        yield Button("Добавить зал", id="btn_add_hall", variant="success")
                    with Vertical(classes="table-panel"):
                        yield DataTable(id="tbl_halls")

            with TabPane("🕒 Сеансы"):
                with Horizontal():
                    with Vertical(classes="form-panel"):
                        yield Static("➕ Создать сеанс", classes="section-title")
                        yield Input(placeholder="ID фильма", id="s_movie_id")
                        yield Input(placeholder="ID зала", id="s_hall_id")
                        yield Input(placeholder="Дата (10.12.2026)", id="s_date")
                        yield Input(placeholder="Время (19:00)", id="s_time")
                        yield Button("Создать сеанс", id="btn_add_session", variant="success")
                    with Vertical(classes="table-panel"):
                        yield DataTable(id="tbl_sessions")

            with TabPane("🎟️ Бронирования"):
                with Horizontal():
                    with Vertical(classes="form-panel"):
                        yield Static("➕ Забронировать билет", classes="section-title")
                        yield Input(placeholder="ID сеанса", id="b_session_id")
                        yield Input(placeholder="Имя клиента", id="b_name")
                        yield Input(placeholder="Ряд", id="b_row")
                        yield Input(placeholder="Место", id="b_seat")
                        yield Button("Забронировать", id="btn_add_booking", variant="success")
                        yield Static("🗑️ Отменить бронь", classes="section-title")
                        yield Input(placeholder="ID бронирования", id="b_del_id")
                        yield Button("Отменить бронь", id="btn_del_booking", variant="error")
                    with Vertical(classes="table-panel"):
                        yield DataTable(id="tbl_bookings")

        yield Static("Система готова. Автосохранение в data.json включено.", id="status_bar")
        yield Footer()

    def on_mount(self) -> None:
        self.query_one("#tbl_movies", DataTable).add_columns("ID", "Название", "Жанр", "Длительность")
        self.query_one("#tbl_halls", DataTable).add_columns("ID", "Название", "Рядов", "Мест в ряду", "Всего мест")
        self.query_one("#tbl_sessions", DataTable).add_columns("ID", "Фильм", "Зал", "Дата", "Время")
        self.query_one("#tbl_bookings", DataTable).add_columns("ID", "Сеанс ID", "Клиент", "Ряд", "Место")
        self.refresh_tables()

    def set_status(self, msg: str, error: bool = False) -> None:
        self.query_one("#status_bar", Static).update(msg)
        self.notify(msg, severity="error" if error else "information")

    def refresh_tables(self) -> None:
        t_m = self.query_one("#tbl_movies", DataTable)
        t_m.clear()
        for m in self.movies:
            t_m.add_row(str(m["id"]), m["title"], m["genre"], f"{m['duration']} мин")

        t_h = self.query_one("#tbl_halls", DataTable)
        t_h.clear()
        for h in self.halls:
            t_h.add_row(str(h["id"]), h["name"], str(h["rows"]), str(h["seats_per_row"]), str(h["rows"] * h["seats_per_row"]))

        t_s = self.query_one("#tbl_sessions", DataTable)
        t_s.clear()
        for s in self.sessions:
            m_t = next((m["title"] for m in self.movies if m["id"] == s["movie_id"]), f"ID {s['movie_id']}")
            h_n = next((h["name"] for h in self.halls if h["id"] == s["hall_id"]), f"ID {s['hall_id']}")
            t_s.add_row(str(s["id"]), f"{m_t} (#{s['movie_id']})", f"{h_n} (#{s['hall_id']})", s["date"], s["time"])

        t_b = self.query_one("#tbl_bookings", DataTable)
        t_b.clear()
        for b in self.bookings:
            t_b.add_row(str(b["id"]), str(b["session_id"]), b["customer_name"], str(b["row"]), str(b["seat"]))

    def on_button_pressed(self, event: Button.Pressed) -> None:
        btn = event.button.id

        if btn == "btn_add_movie":
            title = self.query_one("#m_title", Input).value.strip()
            genre = self.query_one("#m_genre", Input).value.strip() or "Без жанра"
            dur = self.query_one("#m_dur", Input).value.strip()
            if not title or not dur.isdigit() or int(dur) <= 0:
                self.set_status("❌ Введите название и длительность (> 0)!", error=True)
                return
            new_id = 1 if not self.movies else self.movies[-1]["id"] + 1
            self.movies.append({"id": new_id, "title": title, "genre": genre, "duration": int(dur)})
            for f in ("#m_title", "#m_genre", "#m_dur"):
                self.query_one(f, Input).value = ""
            self.save_data()
            self.refresh_tables()
            self.set_status(f"✅ Фильм «{title}» добавлен (ID: {new_id})")

        elif btn == "btn_del_movie":
            del_id = self.query_one("#m_del_id", Input).value.strip()
            if not del_id.isdigit():
                self.set_status("❌ ID фильма должен быть числом!", error=True)
                return
            for m in self.movies:
                if m["id"] == int(del_id):
                    self.movies.remove(m)
                    self.query_one("#m_del_id", Input).value = ""
                    self.save_data()
                    self.refresh_tables()
                    self.set_status(f"✅ Фильм ID {del_id} удалён")
                    return
            self.set_status("❌ Фильм с таким ID не найден!", error=True)

        elif btn == "btn_add_hall":
            name = self.query_one("#h_name", Input).value.strip()
            rows = self.query_one("#h_rows", Input).value.strip()
            seats = self.query_one("#h_seats", Input).value.strip()
            if not name or not rows.isdigit() or not seats.isdigit() or int(rows) <= 0 or int(seats) <= 0:
                self.set_status("❌ Проверьте название зала, ряды и места (> 0)!", error=True)
                return
            new_id = 1 if not self.halls else self.halls[-1]["id"] + 1
            self.halls.append({"id": new_id, "name": name, "rows": int(rows), "seats_per_row": int(seats)})
            for f in ("#h_name", "#h_rows", "#h_seats"):
                self.query_one(f, Input).value = ""
            self.save_data()
            self.refresh_tables()
            self.set_status(f"✅ Зал «{name}» добавлен (ID: {new_id})")

        elif btn == "btn_add_session":
            m_id = self.query_one("#s_movie_id", Input).value.strip()
            h_id = self.query_one("#s_hall_id", Input).value.strip()
            date = self.query_one("#s_date", Input).value.strip()
            time = self.query_one("#s_time", Input).value.strip()
            if not m_id.isdigit() or not h_id.isdigit() or not date or not time:
                self.set_status("❌ Заполните все поля сеанса!", error=True)
                return
            if not any(m["id"] == int(m_id) for m in self.movies):
                self.set_status("❌ Фильм с таким ID не найден!", error=True)
                return
            if not any(h["id"] == int(h_id) for h in self.halls):
                self.set_status("❌ Зал с таким ID не найден!", error=True)
                return
            new_id = 1 if not self.sessions else self.sessions[-1]["id"] + 1
            self.sessions.append({"id": new_id, "movie_id": int(m_id), "hall_id": int(h_id), "date": date, "time": time})
            for f in ("#s_movie_id", "#s_hall_id", "#s_date", "#s_time"):
                self.query_one(f, Input).value = ""
            self.save_data()
            self.refresh_tables()
            self.set_status(f"✅ Сеанс создан (ID: {new_id})")

        elif btn == "btn_add_booking":
            s_id = self.query_one("#b_session_id", Input).value.strip()
            name = self.query_one("#b_name", Input).value.strip()
            row_s = self.query_one("#b_row", Input).value.strip()
            seat_s = self.query_one("#b_seat", Input).value.strip()
            if not s_id.isdigit() or not name or not row_s.isdigit() or not seat_s.isdigit():
                self.set_status("❌ Заполните все поля брони корректно!", error=True)
                return
            session = next((s for s in self.sessions if s["id"] == int(s_id)), None)
            if not session:
                self.set_status("❌ Сеанс не найден!", error=True)
                return
            hall = next((h for h in self.halls if h["id"] == session["hall_id"]), None)
            row, seat = int(row_s), int(seat_s)
            if not hall or row < 1 or row > hall["rows"] or seat < 1 or seat > hall["seats_per_row"]:
                self.set_status(f"❌ Нет такого места (доступно: {hall['rows']}x{hall['seats_per_row']})!", error=True)
                return
            if any(b["session_id"] == int(s_id) and b["row"] == row and b["seat"] == seat for b in self.bookings):
                self.set_status("❌ Это место уже занято!", error=True)
                return
            new_id = 1 if not self.bookings else self.bookings[-1]["id"] + 1
            self.bookings.append({"id": new_id, "session_id": int(s_id), "customer_name": name, "row": row, "seat": seat})
            for f in ("#b_session_id", "#b_name", "#b_row", "#b_seat"):
                self.query_one(f, Input).value = ""
            self.save_data()
            self.refresh_tables()
            self.set_status(f"✅ Бронь оформлена на {name} (ID: {new_id})")

        elif btn == "btn_del_booking":
            del_id = self.query_one("#b_del_id", Input).value.strip()
            if not del_id.isdigit():
                self.set_status("❌ ID брони должен быть числом!", error=True)
                return
            for b in self.bookings:
                if b["id"] == int(del_id):
                    self.bookings.remove(b)
                    self.query_one("#b_del_id", Input).value = ""
                    self.save_data()
                    self.refresh_tables()
                    self.set_status(f"✅ Бронь ID {del_id} отменена")
                    return
            self.set_status("❌ Бронирование не найдено!", error=True)


if __name__ == "__main__":
    CinemaTUI().run()

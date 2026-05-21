import flet as ft
import asyncio
from core.engine import MarioEngine


def main(page: ft.Page):
    page.title = "Super Flet Bros"
    page.window.width = 600
    page.window.height = 550
    page.padding = 0
    page.bgcolor = "#5c94fc"

    engine = MarioEngine()

    score_text = ft.Text(f"SCORE: {engine.score}", size=20, weight=ft.FontWeight.BOLD, color="white")
    score_board = ft.Container(content=score_text, top=10, left=10)

    mario_ui = ft.Container(
        width=engine.player["w"], height=engine.player["h"],
        bgcolor="#e52521", border_radius=4,
        left=engine.player["x"], top=engine.player["y"]
    )

    platforms_ui = []
    for p in engine.platforms:
        color = "#00a800" if p["h"] > p["w"] else "#c84c0c"
        platforms_ui.append(
            ft.Container(width=p["w"], height=p["h"], bgcolor=color, border=ft.Border.all(2, "black"))
        )

    coins_ui = [
        ft.Container(width=c["w"], height=c["h"], bgcolor="#f8d820", border_radius=10, border=ft.Border.all(1, "black"))
        for c in engine.coins
    ]

    game_canvas = ft.Stack(
        controls=platforms_ui + coins_ui + [mario_ui, score_board],
        width=600, height=500
    )

    # --- THE FIX: Direct Input Triggers ---
    def on_keyboard(e: ft.KeyboardEvent):
        key = e.key.upper()
        if key in ["A", "ARROW LEFT"]:
            engine.move_left()
        elif key in ["D", "ARROW RIGHT"]:
            engine.move_right()
        elif key in ["W", "ARROW UP", " "]:
            engine.jump()

    page.on_keyboard_event = on_keyboard
    page.add(game_canvas)


    # --- 60 FPS Game Loop ---
    async def game_loop():
        while True:
            # Physics calculates friction natively now!
            engine.update()

            mario_ui.left = engine.player["x"] - engine.camera_x
            mario_ui.top = engine.player["y"]

            for i, p in enumerate(engine.platforms):
                platforms_ui[i].left = p["x"] - engine.camera_x
                platforms_ui[i].top = p["y"]

            for i, c in enumerate(engine.coins):
                coins_ui[i].left = c["x"] - engine.camera_x
                coins_ui[i].top = c["y"]
                coins_ui[i].visible = not c["collected"]

            score_text.value = f"SCORE: {engine.score}"

            # --- THE FIX: Catch the window close event ---
            try:
                page.update()
            except RuntimeError:
                # The user closed the window, break out of the infinite loop!
                break

            await asyncio.sleep(1 / 60)

    page.run_task(game_loop)


if __name__ == "__main__":
    (ft.run
















































































     (main))
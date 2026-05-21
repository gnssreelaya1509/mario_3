import random


class MarioEngine:
    def __init__(self):
        self.player = {"x": 50, "y": 100, "w": 30, "h": 30, "vx": 0, "vy": 0}
        self.speed = 8
        self.jump_power = -16
        self.gravity = 0.6
        self.is_jumping = True

        self.score = 0
        self.camera_x = 0
        self.screen_width = 600

        # 1. The Continuous Ground
        # We start the ground a bit behind Mario (-500) and make it 50,000 pixels long!
        self.platforms = [
            {"x": -500, "y": 400, "w": 50000, "h": 50},
        ]

        self.coins = []

        # 2. Level Generator Loop
        # This automatically builds 60 random obstacles stretched across the map
        current_x = 400
        for _ in range(60):
            # Leave a random gap between 200 and 400 pixels before the next obstacle
            current_x += random.randint(200, 400)

            # Flip a coin: 50% chance for a pipe, 50% chance for a floating brick
            if random.random() > 0.5:
                # Generate a Green Pipe of random height
                pipe_height = random.randint(50, 120)
                self.platforms.append({
                    "x": current_x,
                    "y": 400 - pipe_height,
                    "w": 50,
                    "h": pipe_height
                })
            else:
                # Generate a Floating Brick at a random height
                brick_y = random.randint(180, 280)
                self.platforms.append({
                    "x": current_x,
                    "y": brick_y,
                    "w": random.randint(80, 150),
                    "h": 30
                })

                # Automatically spawn a coin hovering right above the brick!
                self.coins.append({
                    "x": current_x + 20,
                    "y": brick_y - 40,
                    "w": 20,
                    "h": 20,
                    "collected": False
                })

    def move_left(self):
        self.player["vx"] = -self.speed

    def move_right(self):
        self.player["vx"] = self.speed

    def jump(self):
        if not self.is_jumping:
            self.player["vy"] = self.jump_power
            self.is_jumping = True

    def update(self):
        # 1. Apply Movement & Friction
        self.player["x"] += self.player["vx"]

        self.player["vx"] *= 0.85
        if abs(self.player["vx"]) < 0.5:
            self.player["vx"] = 0

        if self.player["x"] < 0: self.player["x"] = 0

        # Horizontal Collisions
        for p in self.platforms:
            if self._is_colliding(self.player, p):
                if self.player["vx"] > 0:
                    self.player["x"] = p["x"] - self.player["w"]
                elif self.player["vx"] < 0:
                    self.player["x"] = p["x"] + p["w"]
                self.player["vx"] = 0

                # 2. Gravity & Vertical Collisions
        self.player["vy"] += self.gravity
        self.player["y"] += self.player["vy"]
        self.is_jumping = True

        for p in self.platforms:
            if self._is_colliding(self.player, p):
                if self.player["vy"] > 0:
                    self.player["y"] = p["y"] - self.player["h"]
                    self.player["vy"] = 0
                    self.is_jumping = False
                elif self.player["vy"] < 0:
                    self.player["y"] = p["y"] + p["h"]
                    self.player["vy"] = 0

        # 3. Coins & Camera
        for c in self.coins:
            if not c["collected"] and self._is_colliding(self.player, c):
                c["collected"] = True
                self.score += 10

        if self.player["x"] > self.camera_x + (self.screen_width / 2):
            self.camera_x = self.player["x"] - (self.screen_width / 2)

    def _is_colliding(self, rect1, rect2):
        return (rect1["x"] < rect2["x"] + rect2["w"] and
                rect1["x"] + rect1["w"] > rect2["x"] and
                rect1["y"] < rect2["y"] + rect2["h"] and
                rect1["y"] + rect1["h"] > rect2["y"])
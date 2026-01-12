class Settings:
    def __init__(self):
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)

        # 飞船速度设置
        self.ship_speed = 10
        
        # 子弹设置
        self.bullet_speed = 15
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 300  # 限制同时发射的子弹数量
        
        # 外星人设置
        self.alien_speed = 5
        self.fleet_drop_speed = 10
        self.fleet_direction = 1  # 1表示向右移动，-1表示向左移动

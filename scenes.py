# -*- coding: utf-8 -*-
"""场景系统"""

import pygame
import os
from config import *

class Scene:
    """场景类"""
    
    def __init__(self, name, background_color, exits, npc_positions, evidence_positions):
        self.name = name
        self.background_color = background_color
        self.exits = exits  # 格式: [(rect, target_scene), ...]
        self.npc_positions = npc_positions  # 格式: {npc_id: (x, y)}
        self.evidence_positions = evidence_positions  # 格式: {evidence_id: (x, y)}
        self.background_image = None
    
    def load_image(self, image_path):
        """加载背景图片"""
        if os.path.exists(image_path):
            try:
                self.background_image = pygame.image.load(image_path).convert()
                self.background_image = pygame.transform.scale(
                    self.background_image, 
                    (SCREEN_WIDTH, SCREEN_HEIGHT - 100)
                )
            except:
                self.background_image = None
    
    def draw(self, screen, font_medium):
        """绘制场景"""
        # 绘制背景
        if self.background_image:
            screen.blit(self.background_image, (0, 0))
        else:
            pygame.draw.rect(screen, self.background_color, (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT - 100))
        
        # 绘制场景名称
        name_text = font_medium.render(self.get_display_name(), True, WHITE)
        name_rect = name_text.get_rect(center=(SCREEN_WIDTH // 2, 30))
        
        # 绘制标题背景
        title_bg = pygame.Rect(name_rect.x - 20, name_rect.y - 10, 
                               name_rect.width + 40, name_rect.height + 20)
        pygame.draw.rect(screen, DARK_GRAY, title_bg)
        pygame.draw.rect(screen, GOLD, title_bg, 2)
        
        screen.blit(name_text, name_rect)
        
        # 绘制出口指示
        for rect, target in self.exits:
            pygame.draw.rect(screen, DARK_BLUE, rect, 3)
            exit_text = font_medium.render(f"→ {self.get_scene_name(target)}", True, WHITE)
            text_rect = exit_text.get_rect(center=(rect.centerx, rect.centery))
            screen.blit(exit_text, text_rect)
    
    def get_display_name(self):
        """获取场景显示名称"""
        names = {
            SCENE_ENTRANCE: "庄园入口",
            SCENE_LIVING_ROOM: "客厅",
            SCENE_STUDY: "书房",
            SCENE_BEDROOM: "卧室",
            SCENE_KITCHEN: "厨房"
        }
        return names.get(self.name, self.name)
    
    def get_scene_name(self, scene_name):
        """获取场景名称"""
        names = {
            SCENE_ENTRANCE: "庄园入口",
            SCENE_LIVING_ROOM: "客厅",
            SCENE_STUDY: "书房",
            SCENE_BEDROOM: "卧室",
            SCENE_KITCHEN: "厨房"
        }
        return names.get(scene_name, scene_name)
    
    def check_exit_click(self, pos):
        """检查是否点击了出口"""
        for rect, target in self.exits:
            if rect.collidepoint(pos):
                return target
        return None


class Scenes:
    """场景管理器"""
    
    def __init__(self, game):
        self.game = game
        self.scenes = {}
    
    def load_scenes(self):
        """加载所有场景"""
        # 庄园入口
        self.scenes[SCENE_ENTRANCE] = Scene(
            name=SCENE_ENTRANCE,
            background_color=(50, 80, 50),
            exits=[
                (pygame.Rect(450, 400, 300, 80), SCENE_LIVING_ROOM)
            ],
            npc_positions={
                "butler": (200, 300)
            },
            evidence_positions={}
        )
        
        # 客厅
        self.scenes[SCENE_LIVING_ROOM] = Scene(
            name=SCENE_LIVING_ROOM,
            background_color=(80, 60, 40),
            exits=[
                (pygame.Rect(0, 300, 80, 200), SCENE_ENTRANCE),
                (pygame.Rect(1120, 300, 80, 200), SCENE_STUDY),
                (pygame.Rect(500, 600, 200, 80), SCENE_KITCHEN),
                (pygame.Rect(500, 0, 200, 80), SCENE_BEDROOM)
            ],
            npc_positions={
                "wife": (800, 400),
                "son": (300, 350)
            },
            evidence_positions={
                "wine_glass": (600, 450)
            }
        )
        
        # 书房
        self.scenes[SCENE_STUDY] = Scene(
            name=SCENE_STUDY,
            background_color=(60, 40, 30),
            exits=[
                (pygame.Rect(0, 300, 80, 200), SCENE_LIVING_ROOM)
            ],
            npc_positions={
                "secretary": (700, 350)
            },
            evidence_positions={
                "secret_diary": (300, 300),
                "insurance_policy": (500, 250)
            }
        )
        
        # 卧室
        self.scenes[SCENE_BEDROOM] = Scene(
            name=SCENE_BEDROOM,
            background_color=(70, 50, 60),
            exits=[
                (pygame.Rect(500, 600, 200, 80), SCENE_LIVING_ROOM)
            ],
            npc_positions={},
            evidence_positions={
                "broken_watch": (400, 400),
                "love_letter": (600, 300)
            }
        )
        
        # 厨房
        self.scenes[SCENE_KITCHEN] = Scene(
            name=SCENE_KITCHEN,
            background_color=(90, 90, 70),
            exits=[
                (pygame.Rect(500, 0, 200, 80), SCENE_LIVING_ROOM)
            ],
            npc_positions={
                "cook": (300, 350)
            },
            evidence_positions={
                "blood_knife": (700, 450)
            }
        )
        
        # 尝试加载图片
        image_paths = {
            SCENE_ENTRANCE: "assets/rooms/entrance.png",
            SCENE_LIVING_ROOM: "assets/rooms/living_room.png",
            SCENE_STUDY: "assets/rooms/study.png",
            SCENE_BEDROOM: "assets/rooms/bedroom.png",
            SCENE_KITCHEN: "assets/rooms/kitchen.png"
        }
        
        for scene_name, image_path in image_paths.items():
            if scene_name in self.scenes:
                self.scenes[scene_name].load_image(image_path)
    
    def get_scene(self, scene_name):
        """获取场景"""
        return self.scenes.get(scene_name)
    
    def draw(self, scene_name):
        """绘制场景"""
        scene = self.get_scene(scene_name)
        if scene:
            scene.draw(self.game.screen, self.game.font_medium)
    
    def handle_click(self, pos):
        """处理点击事件"""
        scene = self.get_scene(self.game.current_scene)
        if scene:
            target = scene.check_exit_click(pos)
            if target:
                self.game.change_scene(target)

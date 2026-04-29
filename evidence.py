# -*- coding: utf-8 -*-
"""证据系统"""

import pygame
import os
from config import *

class Evidence:
    """证据类"""
    
    def __init__(self, evidence_id, name, description, scene, evidence_type, color):
        self.evidence_id = evidence_id
        self.name = name
        self.description = description
        self.scene = scene
        self.evidence_type = evidence_type
        self.color = color
        self.image = None
        self.rect = pygame.Rect(0, 0, 60, 60)
        self.collected = False
    
    def load_image(self, image_path):
        """加载证据图片"""
        if os.path.exists(image_path):
            try:
                self.image = pygame.image.load(image_path).convert_alpha()
                self.image = pygame.transform.scale(self.image, (60, 60))
                self.rect = self.image.get_rect()
            except:
                self.image = None
    
    def set_position(self, x, y):
        """设置位置"""
        self.rect.centerx = x
        self.rect.centery = y
    
    def draw(self, screen, font_medium, show_name=True):
        """绘制证据"""
        if self.collected:
            return
        
        if self.image:
            screen.blit(self.image, self.rect)
        else:
            pygame.draw.rect(screen, self.color, self.rect)
            pygame.draw.rect(screen, GOLD, self.rect, 2)
        
        if show_name:
            name_text = font_medium.render(self.name, True, WHITE)
            name_rect = name_text.get_rect(centerx=self.rect.centerx, top=self.rect.bottom + 5)
            
            label_bg = pygame.Rect(name_rect.x - 5, name_rect.y - 3, 
                                   name_rect.width + 10, name_rect.height + 6)
            pygame.draw.rect(screen, DARK_GRAY, label_bg)
            pygame.draw.rect(screen, GOLD, label_bg, 1)
            
            screen.blit(name_text, name_rect)
    
    def draw_inventory(self, screen, font_small, x, y):
        """在背包中绘制"""
        if self.image:
            image_rect = self.image.get_rect(topleft=(x, y))
            screen.blit(self.image, image_rect)
        else:
            item_rect = pygame.Rect(x, y, 60, 60)
            pygame.draw.rect(screen, self.color, item_rect)
            pygame.draw.rect(screen, GOLD, item_rect, 2)
        
        # 绘制名称
        name_text = font_small.render(self.name, True, WHITE)
        name_rect = name_text.get_rect(centerx=x + 30, top=y + 65)
        screen.blit(name_text, name_rect)
    
    def is_clicked(self, pos):
        """检查是否被点击"""
        if self.collected:
            return False
        return self.rect.collidepoint(pos)
    
    def get_type_name(self):
        """获取类型名称"""
        type_names = {
            TYPE_PHYSICAL: "物证",
            TYPE_DOCUMENT: "书证",
            TYPE_TESTIMONY: "证词"
        }
        return type_names.get(self.evidence_type, "未知")


class EvidenceManager:
    """证据管理器"""
    
    def __init__(self, game):
        self.game = game
        self.evidence = {}
    
    def load_evidence(self):
        """加载所有证据"""
        # 带血的刀
        self.evidence["blood_knife"] = Evidence(
            evidence_id="blood_knife",
            name="带血的刀",
            description="厨房中发现的一把沾有血迹的水果刀。刀柄上有部分模糊的指纹。",
            scene=SCENE_KITCHEN,
            evidence_type=TYPE_PHYSICAL,
            color=RED
        )
        
        # 情书
        self.evidence["love_letter"] = Evidence(
            evidence_id="love_letter",
            name="匿名情书",
            description="在卧室发现的一封匿名情书，收信人是张美丽。内容热情洋溢，表达了对她的爱慕之情。",
            scene=SCENE_BEDROOM,
            evidence_type=TYPE_DOCUMENT,
            color=PINK
        )
        
        # 保险单
        self.evidence["insurance_policy"] = Evidence(
            evidence_id="insurance_policy",
            name="巨额保险单",
            description="一份价值500万的人寿保险单，受益人是张美丽。投保日期是三个月前。",
            scene=SCENE_STUDY,
            evidence_type=TYPE_DOCUMENT,
            color=GOLD
        )
        
        # 损坏的手表
        self.evidence["broken_watch"] = Evidence(
            evidence_id="broken_watch",
            name="损坏的手表",
            description="一块名贵手表，时针停在9点45分。表盘有明显的裂痕，似乎是被用力摔过。",
            scene=SCENE_BEDROOM,
            evidence_type=TYPE_PHYSICAL,
            color=GRAY
        )
        
        # 酒杯
        self.evidence["wine_glass"] = Evidence(
            evidence_id="wine_glass",
            name="半杯红酒",
            description="客厅里发现的半杯红酒，杯口有口红印。酒中似乎有淡淡的白色粉末残留。",
            scene=SCENE_LIVING_ROOM,
            evidence_type=TYPE_PHYSICAL,
            color=PURPLE
        )
        
        # 秘密日记
        self.evidence["secret_diary"] = Evidence(
            evidence_id="secret_diary",
            name="秘密日记",
            description="书房保险箱中发现的日记。最后一篇写道：'她发现了...我必须尽快处理...'",
            scene=SCENE_STUDY,
            evidence_type=TYPE_DOCUMENT,
            color=BROWN
        )
        
        # 尝试加载证据图片
        image_paths = {
            "blood_knife": "assets/evidence/knife.png",
            "love_letter": "assets/evidence/letter.png",
            "insurance_policy": "assets/evidence/policy.png",
            "broken_watch": "assets/evidence/watch.png",
            "wine_glass": "assets/evidence/glass.png",
            "secret_diary": "assets/evidence/diary.png"
        }
        
        for evidence_id, image_path in image_paths.items():
            if evidence_id in self.evidence:
                self.evidence[evidence_id].load_image(image_path)
    
    def get_evidence(self, evidence_id):
        """获取证据"""
        return self.evidence.get(evidence_id)
    
    def get_evidence_in_scene(self, scene_name):
        """获取某个场景中的所有证据"""
        return [e for e in self.evidence.values() if e.scene == scene_name and not e.collected]
    
    def get_collected_evidence(self):
        """获取已收集的证据"""
        return [e for e in self.evidence.values() if e.evidence_id in self.game.collected_evidence]
    
    def mark_collected(self, evidence_id):
        """标记证据已收集"""
        if evidence_id in self.evidence:
            self.evidence[evidence_id].collected = True
    
    def draw(self, current_scene):
        """绘制当前场景的证据"""
        scene = self.game.scenes.get_scene(current_scene)
        if not scene:
            return
        
        # 设置证据位置
        for evidence_id, pos in scene.evidence_positions.items():
            if evidence_id in self.evidence:
                self.evidence[evidence_id].set_position(pos[0], pos[1])
        
        # 绘制证据
        for evidence in self.get_evidence_in_scene(current_scene):
            evidence.draw(self.game.screen, self.game.font_medium)
    
    def handle_click(self, pos):
        """处理点击事件"""
        scene = self.game.scenes.get_scene(self.game.current_scene)
        if not scene:
            return
        
        # 检查是否点击了证据
        for evidence_id in scene.evidence_positions.keys():
            if evidence_id in self.evidence:
                evidence = self.evidence[evidence_id]
                if evidence.is_clicked(pos):
                    self.game.add_evidence(evidence_id)
                    self.mark_collected(evidence_id)
                    break

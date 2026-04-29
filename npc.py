# -*- coding: utf-8 -*-
"""NPC系统"""

import pygame
import os
from config import *

class NPC:
    """NPC类"""
    
    def __init__(self, npc_id, name, description, scene, dialogues, color):
        self.npc_id = npc_id
        self.name = name
        self.description = description
        self.scene = scene
        self.dialogues = dialogues
        self.color = color
        self.image = None
        self.rect = pygame.Rect(0, 0, 80, 120)
    
    def load_image(self, image_path):
        """加载NPC图片"""
        if os.path.exists(image_path):
            try:
                self.image = pygame.image.load(image_path).convert_alpha()
                self.image = pygame.transform.scale(self.image, (80, 120))
                self.rect = self.image.get_rect()
            except:
                self.image = None
    
    def set_position(self, x, y):
        """设置位置"""
        self.rect.centerx = x
        self.rect.centery = y
    
    def draw(self, screen, font_medium):
        """绘制NPC"""
        if self.image:
            screen.blit(self.image, self.rect)
        else:
            pygame.draw.rect(screen, self.color, self.rect)
            # 绘制简单的头像
            pygame.draw.circle(screen, self.color, (self.rect.centerx, self.rect.y + 30), 25)
        
        # 绘制名称标签
        name_text = font_medium.render(self.name, True, WHITE)
        name_rect = name_text.get_rect(centerx=self.rect.centerx, bottom=self.rect.top - 5)
        
        # 标签背景
        label_bg = pygame.Rect(name_rect.x - 10, name_rect.y - 5, 
                               name_rect.width + 20, name_rect.height + 10)
        pygame.draw.rect(screen, DARK_GRAY, label_bg)
        pygame.draw.rect(screen, GOLD, label_bg, 2)
        
        screen.blit(name_text, name_rect)
    
    def is_clicked(self, pos):
        """检查是否被点击"""
        return self.rect.collidepoint(pos)
    
    def get_dialogues(self):
        """获取对话列表"""
        return self.dialogues


class NPCManager:
    """NPC管理器"""
    
    def __init__(self, game):
        self.game = game
        self.npcs = {}
    
    def load_npcs(self):
        """加载所有NPC"""
        # 管家
        self.npcs["butler"] = NPC(
            npc_id="butler",
            name="老王",
            description="庄园的老管家，已经服务了30年",
            scene=SCENE_ENTRANCE,
            dialogues=[
                "侦探先生，欢迎来到午夜庄园。我是这里的管家老王。",
                "老爷在昨晚被发现死在书房中...现场已经被保护起来了。",
                "昨晚我最后一次见到老爷是在晚上9点，他当时在书房工作。",
                "家里有夫人、少爷、秘书，还有厨师。他们昨晚都在庄园里。",
                "侦探先生，如果您有任何问题，随时可以问我。"
            ],
            color=GRAY
        )
        
        # 夫人
        self.npcs["wife"] = NPC(
            npc_id="wife",
            name="张美丽",
            description="死者的妻子，年轻貌美的第二任夫人",
            scene=SCENE_LIVING_ROOM,
            dialogues=[
                "呜呜呜...我可怜的丈夫...他怎么会遭遇这种事...",
                "我昨晚一直在房间里休息，最近睡眠不好，吃了安眠药很早就睡了。",
                "我和我丈夫的感情...最近确实有些问题，但我绝对不会害他的！",
                "你说什么？保险单？我不知道什么保险单...",
                "请一定要找出凶手，还我丈夫一个公道！"
            ],
            color=PINK
        )
        
        # 少爷
        self.npcs["son"] = NPC(
            npc_id="son",
            name="李明",
            description="死者的儿子，正在上大学，与父亲关系紧张",
            scene=SCENE_LIVING_ROOM,
            dialogues=[
                "我爸...他确实有时候很固执，但我从没想过他会这样离开。",
                "昨晚？我在自己房间里打游戏，大概玩到凌晨两点吧。",
                "我和我爸的关系...主要是因为他反对我学艺术，想让我继承公司。",
                "什么？经济问题？我确实欠了一些债，但那又怎么样？",
                "凶手肯定不会是我，我没必要杀他。他的钱早晚都是我的。"
            ],
            color=BLUE
        )
        
        # 秘书
        self.npcs["secretary"] = NPC(
            npc_id="secretary",
            name="赵晓",
            description="死者的私人秘书，年轻有为",
            scene=SCENE_STUDY,
            dialogues=[
                "李总他...是个很好的老板。我不敢相信会发生这种事。",
                "昨晚我在8点左右就离开了庄园，当时李总还在书房工作。",
                "最近公司确实遇到了一些财务问题，但李总一直在努力解决。",
                "保险单？我...我不知道具体的细节。那是李总的私事。",
                "侦探，请一定要找出真相，不能让李总死得不明不白。"
            ],
            color=CYAN
        )
        
        # 厨师
        self.npcs["cook"] = NPC(
            npc_id="cook",
            name="陈妈",
            description="庄园的厨师，已经工作多年",
            scene=SCENE_KITCHEN,
            dialogues=[
                "老爷啊...他平时对我挺好的。怎么就走了呢...",
                "昨晚我在厨房准备今天的食材，大概10点左右就回房休息了。",
                "我看到...昨晚大概9点半，夫人从书房方向走过来。",
                "还有...少爷最近好像欠了很多钱，经常跟老爷吵架。",
                "管家昨晚看起来有些紧张，我问他怎么了，他说没什么。"
            ],
            color=ORANGE
        )
        
        # 尝试加载NPC图片
        image_paths = {
            "butler": "assets/characters/butler.png",
            "wife": "assets/characters/wife.png",
            "son": "assets/characters/son.png",
            "secretary": "assets/characters/secretary.png",
            "cook": "assets/characters/cook.png"
        }
        
        for npc_id, image_path in image_paths.items():
            if npc_id in self.npcs:
                self.npcs[npc_id].load_image(image_path)
    
    def get_npc(self, npc_id):
        """获取NPC"""
        return self.npcs.get(npc_id)
    
    def get_npcs_in_scene(self, scene_name):
        """获取某个场景中的所有NPC"""
        return [npc for npc in self.npcs.values() if npc.scene == scene_name]
    
    def draw(self, current_scene):
        """绘制当前场景的NPC"""
        scene = self.game.scenes.get_scene(current_scene)
        if not scene:
            return
        
        # 设置NPC位置
        for npc_id, pos in scene.npc_positions.items():
            if npc_id in self.npcs:
                self.npcs[npc_id].set_position(pos[0], pos[1])
        
        # 绘制NPC
        for npc in self.get_npcs_in_scene(current_scene):
            npc.draw(self.game.screen, self.game.font_medium)
    
    def handle_click(self, pos):
        """处理点击事件"""
        scene = self.game.scenes.get_scene(self.game.current_scene)
        if not scene:
            return
        
        # 检查是否点击了NPC
        for npc_id in scene.npc_positions.keys():
            if npc_id in self.npcs:
                npc = self.npcs[npc_id]
                if npc.is_clicked(pos):
                    self.game.start_dialog(npc_id)
                    break

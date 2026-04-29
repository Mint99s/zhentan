# -*- coding: utf-8 -*-
"""嫌疑人分析系统"""

import pygame
from config import *

class Suspect:
    """嫌疑人类"""
    
    def __init__(self, suspect_id, name, description, color, 
                 motive_clues, opportunity_clues, evidence_clues,
                 is_guilty=False):
        self.suspect_id = suspect_id
        self.name = name
        self.description = description
        self.color = color
        self.motive_clues = motive_clues
        self.opportunity_clues = opportunity_clues
        self.evidence_clues = evidence_clues
        self.is_guilty = is_guilty
        self.analyzed = False
    
    def get_suspicion_level(self, collected_evidence, talked_npcs):
        """计算嫌疑程度"""
        level = 0
        
        # 检查动机线索
        for clue in self.motive_clues:
            if clue in collected_evidence:
                level += 20
        
        # 检查机会线索
        for clue in self.opportunity_clues:
            if clue in collected_evidence or clue in talked_npcs:
                level += 15
        
        # 检查物证
        for clue in self.evidence_clues:
            if clue in collected_evidence:
                level += 25
        
        return min(level, 100)
    
    def get_suspicion_color(self, level):
        """根据嫌疑程度返回颜色"""
        if level >= 80:
            return RED
        elif level >= 50:
            return ORANGE
        elif level >= 20:
            return YELLOW
        else:
            return GREEN


class SuspectManager:
    """嫌疑人管理器"""
    
    def __init__(self, game):
        self.game = game
        self.suspects = {}
        self.selected_suspect = None
        self.accused_suspect = None
    
    def load_suspects(self):
        """加载所有嫌疑人"""
        # 夫人 - 真凶
        self.suspects["wife"] = Suspect(
            suspect_id="wife",
            name="张美丽",
            description="死者的第二任妻子，年轻貌美。与死者结婚仅两年。\n最近似乎与丈夫感情不和。",
            color=PINK,
            motive_clues=["insurance_policy", "love_letter", "secret_diary"],
            opportunity_clues=["butler", "cook"],
            evidence_clues=["wine_glass", "blood_knife", "broken_watch"],
            is_guilty=True
        )
        
        # 少爷
        self.suspects["son"] = Suspect(
            suspect_id="son",
            name="李明",
            description="死者的儿子，正在上大学。与父亲关系紧张，\n主要因为职业选择和经济问题。",
            color=BLUE,
            motive_clues=["secret_diary"],
            opportunity_clues=["butler"],
            evidence_clues=["broken_watch"]
        )
        
        # 秘书
        self.suspects["secretary"] = Suspect(
            suspect_id="secretary",
            name="赵晓",
            description="死者的私人秘书，年轻有为。\n负责处理死者的大部分商务和私人事务。",
            color=CYAN,
            motive_clues=["insurance_policy"],
            opportunity_clues=["butler"],
            evidence_clues=["secret_diary"]
        )
        
        # 管家
        self.suspects["butler"] = Suspect(
            suspect_id="butler",
            name="老王",
            description="庄园的老管家，已服务30年。\n对庄园的一切了如指掌。",
            color=GRAY,
            motive_clues=[],
            opportunity_clues=["cook"],
            evidence_clues=[]
        )
    
    def handle_event(self, event):
        """处理事件"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos
            
            # 检查关闭按钮
            close_rect = pygame.Rect(SCREEN_WIDTH - 60, 20, 40, 40)
            if close_rect.collidepoint(pos):
                self.game.toggle_suspects()
                return
            
            # 检查嫌疑人点击
            suspects_list = list(self.suspects.values())
            start_y = 120
            
            for i, suspect in enumerate(suspects_list):
                x = 100 + (i % 2) * 500
                y = start_y + (i // 2) * 200
                
                suspect_rect = pygame.Rect(x, y, 450, 180)
                if suspect_rect.collidepoint(pos):
                    self.selected_suspect = suspect
                    return
            
            # 检查指认按钮
            if self.selected_suspect:
                accuse_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 650, 200, 50)
                if accuse_rect.collidepoint(pos):
                    self.accuse_suspect(self.selected_suspect)
                    return
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE or event.key == pygame.K_s:
                self.game.toggle_suspects()
    
    def accuse_suspect(self, suspect):
        """指认嫌疑人"""
        self.accused_suspect = suspect
        self.game.ending_manager.start_ending(suspect)
        self.game.state = STATE_ENDING
    
    def draw(self):
        """绘制嫌疑人分析面板"""
        screen = self.game.screen
        font_medium = self.game.font_medium
        font_large = self.game.font_large
        font_small = self.game.font_small
        
        # 绘制半透明背景
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(overlay, (0, 0, 0, 200), (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        screen.blit(overlay, (0, 0))
        
        # 绘制主面板
        panel_rect = pygame.Rect(50, 50, SCREEN_WIDTH - 100, SCREEN_HEIGHT - 100)
        pygame.draw.rect(screen, DARK_GRAY, panel_rect)
        pygame.draw.rect(screen, GOLD, panel_rect, 3)
        
        # 标题
        title_text = font_large.render("嫌疑人分析", True, GOLD)
        title_rect = title_text.get_rect(centerx=panel_rect.centerx, top=panel_rect.top + 20)
        screen.blit(title_text, title_rect)
        
        # 关闭按钮
        close_rect = pygame.Rect(SCREEN_WIDTH - 60, 20, 40, 40)
        pygame.draw.rect(screen, RED, close_rect)
        close_text = font_medium.render("×", True, WHITE)
        close_text_rect = close_text.get_rect(center=close_rect.center)
        screen.blit(close_text, close_text_rect)
        
        # 提示文字
        hint_text = font_small.render("点击嫌疑人查看详细信息，收集足够证据后可指认真凶", True, LIGHT_GRAY)
        hint_rect = hint_text.get_rect(centerx=panel_rect.centerx, top=panel_rect.top + 80)
        screen.blit(hint_text, hint_rect)
        
        # 绘制嫌疑人列表
        suspects_list = list(self.suspects.values())
        start_y = 120
        
        for i, suspect in enumerate(suspects_list):
            x = 100 + (i % 2) * 500
            y = start_y + (i // 2) * 200
            
            # 计算嫌疑程度
            suspicion_level = suspect.get_suspicion_level(
                self.game.collected_evidence, 
                self.game.talked_npcs
            )
            suspicion_color = suspect.get_suspicion_color(suspicion_level)
            
            # 检查是否选中
            is_selected = self.selected_suspect == suspect
            
            # 绘制嫌疑人卡片
            card_rect = pygame.Rect(x, y, 450, 180)
            
            if is_selected:
                pygame.draw.rect(screen, (70, 70, 70), card_rect)
                pygame.draw.rect(screen, GOLD, card_rect, 3)
            else:
                pygame.draw.rect(screen, (60, 60, 60), card_rect)
                pygame.draw.rect(screen, LIGHT_GRAY, card_rect, 2)
            
            # 绘制头像区域
            avatar_rect = pygame.Rect(x + 20, y + 20, 80, 80)
            pygame.draw.rect(screen, suspect.color, avatar_rect)
            pygame.draw.circle(screen, suspect.color, (avatar_rect.centerx, avatar_rect.centery), 35)
            
            # 绘制名称
            name_text = font_large.render(suspect.name, True, WHITE)
            name_rect = name_text.get_rect(topleft=(x + 120, y + 25))
            screen.blit(name_text, name_rect)
            
            # 绘制嫌疑程度条
            bar_rect = pygame.Rect(x + 120, y + 70, 200, 20)
            pygame.draw.rect(screen, (40, 40, 40), bar_rect)
            
            fill_width = int((suspicion_level / 100) * bar_rect.width)
            fill_rect = pygame.Rect(bar_rect.x, bar_rect.y, fill_width, bar_rect.height)
            pygame.draw.rect(screen, suspicion_color, fill_rect)
            
            pygame.draw.rect(screen, WHITE, bar_rect, 1)
            
            # 嫌疑程度文字
            level_text = font_small.render(f"嫌疑程度: {suspicion_level}%", True, WHITE)
            level_rect = level_text.get_rect(topleft=(x + 330, y + 68))
            screen.blit(level_text, level_rect)
            
            # 绘制描述
            desc_lines = suspect.description.split('\n')
            for j, line in enumerate(desc_lines):
                desc_text = font_small.render(line, True, LIGHT_GRAY)
                desc_rect = desc_text.get_rect(topleft=(x + 120, y + 100 + j * 20))
                screen.blit(desc_text, desc_rect)
        
        # 绘制选中嫌疑人的详情
        if self.selected_suspect:
            self.draw_selected_details()
        
        # 绘制指认按钮（如果有足够证据）
        if self.selected_suspect and self.game.check_ending():
            accuse_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 650, 200, 50)
            pygame.draw.rect(screen, RED, accuse_rect)
            pygame.draw.rect(screen, GOLD, accuse_rect, 2)
            accuse_text = font_medium.render("指认真凶", True, WHITE)
            accuse_text_rect = accuse_text.get_rect(center=accuse_rect.center)
            screen.blit(accuse_text, accuse_text_rect)
    
    def draw_selected_details(self):
        """绘制选中嫌疑人的详情"""
        if not self.selected_suspect:
            return
        
        screen = self.game.screen
        font_medium = self.game.font_medium
        font_large = self.game.font_large
        font_small = self.game.font_small
        
        # 详情面板
        details_rect = pygame.Rect(50, 540, SCREEN_WIDTH - 100, 100)
        pygame.draw.rect(screen, (50, 50, 50), details_rect)
        pygame.draw.rect(screen, GOLD, details_rect, 2)
        
        # 详情标题
        suspect = self.selected_suspect
        details_title = font_medium.render(f"{suspect.name} - 证据关联分析", True, GOLD)
        details_title_rect = details_title.get_rect(topleft=(details_rect.left + 10, details_rect.top + 10))
        screen.blit(details_title, details_title_rect)
        
        # 检查已收集的线索
        collected = self.game.collected_evidence
        talked = self.game.talked_npcs
        
        # 动机线索
        motive_found = [c for c in suspect.motive_clues if c in collected]
        motive_text = font_small.render(f"动机线索: {len(motive_found)}/{len(suspect.motive_clues)}", True, WHITE)
        motive_rect = motive_text.get_rect(topleft=(details_rect.left + 10, details_rect.top + 45))
        screen.blit(motive_text, motive_rect)
        
        # 机会线索
        oppo_found = [c for c in suspect.opportunity_clues if c in collected or c in talked]
        oppo_text = font_small.render(f"机会线索: {len(oppo_found)}/{len(suspect.opportunity_clues)}", True, WHITE)
        oppo_rect = oppo_text.get_rect(topleft=(details_rect.left + 200, details_rect.top + 45))
        screen.blit(oppo_text, oppo_rect)
        
        # 物证线索
        evi_found = [c for c in suspect.evidence_clues if c in collected]
        evi_text = font_small.render(f"物证线索: {len(evi_found)}/{len(suspect.evidence_clues)}", True, WHITE)
        evi_rect = evi_text.get_rect(topleft=(details_rect.left + 400, details_rect.top + 45))
        screen.blit(evi_text, evi_rect)

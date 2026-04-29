# -*- coding: utf-8 -*-
"""UI系统"""

import pygame
from config import *

class UIManager:
    """UI管理器"""
    
    def __init__(self, game):
        self.game = game
        self.buttons = {}
    
    def handle_menu_event(self, event):
        """处理菜单事件"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos
            
            # 开始游戏按钮
            start_rect = pygame.Rect(SCREEN_WIDTH // 2 - 150, 400, 300, 60)
            if start_rect.collidepoint(pos):
                self.game.state = STATE_PLAYING
                return
            
            # 退出游戏按钮
            quit_rect = pygame.Rect(SCREEN_WIDTH // 2 - 150, 500, 300, 60)
            if quit_rect.collidepoint(pos):
                pygame.event.post(pygame.event.Event(pygame.QUIT))
                return
    
    def handle_playing_click(self, pos):
        """处理游戏进行中的点击"""
        # 背包按钮
        inv_rect = pygame.Rect(SCREEN_WIDTH - 220, SCREEN_HEIGHT - 80, 100, 50)
        if inv_rect.collidepoint(pos):
            self.game.toggle_inventory()
            return
        
        # 推理按钮
        reason_rect = pygame.Rect(SCREEN_WIDTH - 110, SCREEN_HEIGHT - 80, 100, 50)
        if reason_rect.collidepoint(pos):
            self.game.toggle_reasoning()
            return
        
        # 嫌疑人按钮
        suspect_rect = pygame.Rect(SCREEN_WIDTH - 330, SCREEN_HEIGHT - 80, 100, 50)
        if suspect_rect.collidepoint(pos):
            self.game.toggle_suspects()
            return
    
    def draw_menu(self):
        """绘制主菜单"""
        screen = self.game.screen
        font_medium = self.game.font_medium
        font_large = self.game.font_large
        font_title = self.game.font_title
        
        # 绘制背景
        pygame.draw.rect(screen, DARK_BLUE, (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        # 绘制背景装饰
        for i in range(20):
            x = i * 60
            pygame.draw.line(screen, (20, 20, 60), (x, 0), (x, SCREEN_HEIGHT), 1)
        
        for i in range(15):
            y = i * 60
            pygame.draw.line(screen, (20, 20, 60), (0, y), (SCREEN_WIDTH, y), 1)
        
        # 游戏标题
        title_text = font_title.render("侦探推理", True, GOLD)
        title_rect = title_text.get_rect(centerx=SCREEN_WIDTH // 2, top=150)
        screen.blit(title_text, title_rect)
        
        subtitle_text = font_large.render("午夜庄园谋杀案", True, WHITE)
        subtitle_rect = subtitle_text.get_rect(centerx=SCREEN_WIDTH // 2, top=230)
        screen.blit(subtitle_text, subtitle_rect)
        
        # 开始游戏按钮
        start_rect = pygame.Rect(SCREEN_WIDTH // 2 - 150, 400, 300, 60)
        pygame.draw.rect(screen, DARK_GRAY, start_rect)
        pygame.draw.rect(screen, GOLD, start_rect, 3)
        
        start_text = font_large.render("开始调查", True, WHITE)
        start_text_rect = start_text.get_rect(center=start_rect.center)
        screen.blit(start_text, start_text_rect)
        
        # 退出游戏按钮
        quit_rect = pygame.Rect(SCREEN_WIDTH // 2 - 150, 500, 300, 60)
        pygame.draw.rect(screen, DARK_GRAY, quit_rect)
        pygame.draw.rect(screen, LIGHT_GRAY, quit_rect, 2)
        
        quit_text = font_large.render("退出游戏", True, WHITE)
        quit_text_rect = quit_text.get_rect(center=quit_rect.center)
        screen.blit(quit_text, quit_text_rect)
        
        # 操作提示
        hint_text = font_medium.render("鼠标点击探索场景，收集线索", True, LIGHT_GRAY)
        hint_rect = hint_text.get_rect(centerx=SCREEN_WIDTH // 2, bottom=SCREEN_HEIGHT - 50)
        screen.blit(hint_text, hint_rect)
    
    def draw_playing_ui(self):
        """绘制游戏进行中的UI"""
        screen = self.game.screen
        font_medium = self.game.font_medium
        font_small = self.game.font_small
        
        # 底部UI栏
        bottom_bar = pygame.Rect(0, SCREEN_HEIGHT - 100, SCREEN_WIDTH, 100)
        pygame.draw.rect(screen, DARK_GRAY, bottom_bar)
        pygame.draw.line(screen, GOLD, (0, SCREEN_HEIGHT - 100), (SCREEN_WIDTH, SCREEN_HEIGHT - 100), 2)
        
        # 显示当前分数
        score_text = font_medium.render(f"调查进度: {self.game.score}分", True, GOLD)
        score_rect = score_text.get_rect(topleft=(20, SCREEN_HEIGHT - 80))
        screen.blit(score_text, score_rect)
        
        # 显示已收集证据数量
        evidence_text = font_small.render(f"证据: {len(self.game.collected_evidence)}/6", True, LIGHT_GRAY)
        evidence_rect = evidence_text.get_rect(topleft=(20, SCREEN_HEIGHT - 50))
        screen.blit(evidence_text, evidence_rect)
        
        # 显示已询问NPC数量
        npc_text = font_small.render(f"询问: {len(self.game.talked_npcs)}/5", True, LIGHT_GRAY)
        npc_rect = npc_text.get_rect(topleft=(150, SCREEN_HEIGHT - 50))
        screen.blit(npc_text, npc_rect)
        
        # 操作提示
        hint_text = font_small.render("I-背包 R-推理 S-嫌疑人 ESC-菜单", True, LIGHT_GRAY)
        hint_rect = hint_text.get_rect(centerx=SCREEN_WIDTH // 2, bottom=SCREEN_HEIGHT - 10)
        screen.blit(hint_text, hint_rect)
        
        # 背包按钮
        inv_rect = pygame.Rect(SCREEN_WIDTH - 220, SCREEN_HEIGHT - 80, 100, 50)
        pygame.draw.rect(screen, (60, 60, 60), inv_rect)
        pygame.draw.rect(screen, GOLD, inv_rect, 2)
        inv_text = font_medium.render("背包[I]", True, WHITE)
        inv_text_rect = inv_text.get_rect(center=inv_rect.center)
        screen.blit(inv_text, inv_text_rect)
        
        # 推理按钮
        reason_rect = pygame.Rect(SCREEN_WIDTH - 110, SCREEN_HEIGHT - 80, 100, 50)
        pygame.draw.rect(screen, (60, 60, 60), reason_rect)
        pygame.draw.rect(screen, GOLD, reason_rect, 2)
        reason_text = font_medium.render("推理[R]", True, WHITE)
        reason_text_rect = reason_text.get_rect(center=reason_rect.center)
        screen.blit(reason_text, reason_text_rect)
        
        # 嫌疑人按钮
        suspect_rect = pygame.Rect(SCREEN_WIDTH - 330, SCREEN_HEIGHT - 80, 100, 50)
        pygame.draw.rect(screen, (60, 60, 60), suspect_rect)
        pygame.draw.rect(screen, GOLD, suspect_rect, 2)
        suspect_text = font_medium.render("嫌疑人[S]", True, WHITE)
        suspect_text_rect = suspect_text.get_rect(center=suspect_rect.center)
        screen.blit(suspect_text, suspect_text_rect)
        
        # 检查是否可以进入结局
        if self.game.check_ending():
            ending_hint = font_small.render("已收集足够证据，可以指认真凶！", True, GREEN)
            ending_hint_rect = ending_hint.get_rect(centerx=SCREEN_WIDTH // 2, top=SCREEN_HEIGHT - 95)
            screen.blit(ending_hint, ending_hint_rect)
    
    def draw_dialog_box(self, speaker_name, text, is_complete):
        """绘制对话框"""
        screen = self.game.screen
        font_medium = self.game.font_medium
        font_small = self.game.font_small
        
        # 对话框
        dialog_rect = pygame.Rect(50, SCREEN_HEIGHT - 250, SCREEN_WIDTH - 100, 200)
        pygame.draw.rect(screen, DARK_GRAY, dialog_rect)
        pygame.draw.rect(screen, GOLD, dialog_rect, 3)
        
        # 说话者名称
        name_text = font_medium.render(f"【{speaker_name}】", True, GOLD)
        name_rect = name_text.get_rect(topleft=(dialog_rect.left + 20, dialog_rect.top + 20))
        screen.blit(name_text, name_rect)
        
        # 对话文本（自动换行）
        if text:
            words = text.split()
            lines = []
            current_line = ""
            
            for word in words:
                test_line = current_line + (" " if current_line else "") + word
                test_surface = font_medium.render(test_line, True, WHITE)
                if test_surface.get_width() > dialog_rect.width - 60:
                    if current_line:
                        lines.append(current_line)
                    current_line = word
                else:
                    current_line = test_line
            
            if current_line:
                lines.append(current_line)
            
            # 限制显示行数
            max_lines = 4
            display_lines = lines[-max_lines:] if len(lines) > max_lines else lines
            
            for i, line in enumerate(display_lines):
                line_text = font_medium.render(line, True, WHITE)
                line_rect = line_text.get_rect(topleft=(dialog_rect.left + 20, dialog_rect.top + 60 + i * 30))
                screen.blit(line_text, line_rect)
        
        # 继续提示
        if is_complete:
            hint_text = font_small.render("点击或按任意键继续...", True, LIGHT_GRAY)
            hint_rect = hint_text.get_rect(bottomright=(dialog_rect.right - 20, dialog_rect.bottom - 10))
            screen.blit(hint_text, hint_rect)

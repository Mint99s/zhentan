# -*- coding: utf-8 -*-
"""背包系统"""

import pygame
from config import *

class Inventory:
    """背包类"""
    
    def __init__(self, game):
        self.game = game
        self.selected_evidence = None
        self.scroll_offset = 0
        self.max_items_per_page = 12
        self.details_visible = False
    
    def handle_event(self, event):
        """处理事件"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos
            
            # 检查关闭按钮
            close_rect = pygame.Rect(SCREEN_WIDTH - 60, 20, 40, 40)
            if close_rect.collidepoint(pos):
                self.game.toggle_inventory()
                return
            
            # 检查证据点击
            collected = self.game.evidence_manager.get_collected_evidence()
            items_per_row = 4
            start_y = 120
            
            for i, evidence in enumerate(collected):
                row = i // items_per_row
                col = i % items_per_row
                x = 100 + col * 250
                y = start_y + row * 120
                
                item_rect = pygame.Rect(x, y, 200, 100)
                if item_rect.collidepoint(pos):
                    self.selected_evidence = evidence
                    self.details_visible = True
                    return
            
            # 点击其他位置取消选择
            self.details_visible = False
            self.selected_evidence = None
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE or event.key == pygame.K_i:
                self.game.toggle_inventory()
    
    def draw(self):
        """绘制背包"""
        screen = self.game.screen
        font_medium = self.game.font_medium
        font_large = self.game.font_large
        font_small = self.game.font_small
        
        # 绘制半透明背景
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(overlay, (0, 0, 0, 200), (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        screen.blit(overlay, (0, 0))
        
        # 绘制背包面板
        panel_rect = pygame.Rect(50, 50, SCREEN_WIDTH - 100, SCREEN_HEIGHT - 100)
        pygame.draw.rect(screen, DARK_GRAY, panel_rect)
        pygame.draw.rect(screen, GOLD, panel_rect, 3)
        
        # 绘制标题
        title_text = font_large.render("证据背包", True, GOLD)
        title_rect = title_text.get_rect(centerx=panel_rect.centerx, top=panel_rect.top + 20)
        screen.blit(title_text, title_rect)
        
        # 绘制关闭按钮
        close_rect = pygame.Rect(SCREEN_WIDTH - 60, 20, 40, 40)
        pygame.draw.rect(screen, RED, close_rect)
        close_text = font_medium.render("×", True, WHITE)
        close_text_rect = close_text.get_rect(center=close_rect.center)
        screen.blit(close_text, close_text_rect)
        
        # 获取已收集的证据
        collected = self.game.evidence_manager.get_collected_evidence()
        
        if not collected:
            # 显示空提示
            empty_text = font_medium.render("暂无收集的证据，请探索场景寻找线索。", True, LIGHT_GRAY)
            empty_rect = empty_text.get_rect(center=panel_rect.center)
            screen.blit(empty_text, empty_rect)
        else:
            # 绘制证据列表
            items_per_row = 4
            start_y = 120
            
            for i, evidence in enumerate(collected):
                row = i // items_per_row
                col = i % items_per_row
                x = 100 + col * 250
                y = start_y + row * 120
                
                # 绘制证据项背景
                item_rect = pygame.Rect(x, y, 200, 100)
                pygame.draw.rect(screen, (80, 80, 80), item_rect)
                pygame.draw.rect(screen, GOLD, item_rect, 2)
                
                # 绘制证据图片/图标
                if evidence.image:
                    icon_rect = evidence.image.get_rect(topleft=(x + 10, y + 10))
                    screen.blit(evidence.image, icon_rect)
                else:
                    icon_rect = pygame.Rect(x + 10, y + 10, 60, 60)
                    pygame.draw.rect(screen, evidence.color, icon_rect)
                
                # 绘制证据名称
                name_text = font_medium.render(evidence.name, True, WHITE)
                name_rect = name_text.get_rect(topleft=(x + 80, y + 20))
                screen.blit(name_text, name_rect)
                
                # 绘制证据类型
                type_text = font_small.render(f"类型: {evidence.get_type_name()}", True, LIGHT_GRAY)
                type_rect = type_text.get_rect(topleft=(x + 80, y + 50))
                screen.blit(type_text, type_rect)
            
            # 绘制详情面板
            if self.details_visible and self.selected_evidence:
                self.draw_details()
    
    def draw_details(self):
        """绘制证据详情"""
        if not self.selected_evidence:
            return
        
        screen = self.game.screen
        font_medium = self.game.font_medium
        font_large = self.game.font_large
        font_small = self.game.font_small
        
        # 详情面板位置
        details_rect = pygame.Rect(SCREEN_WIDTH // 2 - 300, SCREEN_HEIGHT // 2 - 200, 600, 400)
        pygame.draw.rect(screen, DARK_GRAY, details_rect)
        pygame.draw.rect(screen, GOLD, details_rect, 3)
        
        # 标题
        title_text = font_large.render("证据详情", True, GOLD)
        title_rect = title_text.get_rect(centerx=details_rect.centerx, top=details_rect.top + 20)
        screen.blit(title_text, title_rect)
        
        # 证据图片
        if self.selected_evidence.image:
            scaled_image = pygame.transform.scale(self.selected_evidence.image, (120, 120))
            image_rect = scaled_image.get_rect(topleft=(details_rect.left + 30, details_rect.top + 80))
            screen.blit(scaled_image, image_rect)
        else:
            image_rect = pygame.Rect(details_rect.left + 30, details_rect.top + 80, 120, 120)
            pygame.draw.rect(screen, self.selected_evidence.color, image_rect)
        
        # 证据名称
        name_text = font_large.render(self.selected_evidence.name, True, WHITE)
        name_rect = name_text.get_rect(topleft=(details_rect.left + 170, details_rect.top + 80))
        screen.blit(name_text, name_rect)
        
        # 证据类型
        type_text = font_medium.render(f"类型: {self.selected_evidence.get_type_name()}", True, LIGHT_GRAY)
        type_rect = type_text.get_rect(topleft=(details_rect.left + 170, details_rect.top + 130))
        screen.blit(type_text, type_rect)
        
        # 证据描述
        desc_title = font_medium.render("描述:", True, GOLD)
        desc_title_rect = desc_title.get_rect(topleft=(details_rect.left + 30, details_rect.top + 220))
        screen.blit(desc_title, desc_title_rect)
        
        # 多行描述文本
        words = self.selected_evidence.description.split()
        lines = []
        current_line = ""
        
        for word in words:
            test_line = current_line + (" " if current_line else "") + word
            test_surface = font_small.render(test_line, True, WHITE)
            if test_surface.get_width() > 540:
                if current_line:
                    lines.append(current_line)
                current_line = word
            else:
                current_line = test_line
        
        if current_line:
            lines.append(current_line)
        
        for i, line in enumerate(lines):
            line_text = font_small.render(line, True, WHITE)
            line_rect = line_text.get_rect(topleft=(details_rect.left + 30, details_rect.top + 260 + i * 25))
            screen.blit(line_text, line_rect)
        
        # 关闭提示
        hint_text = font_small.render("点击其他位置关闭详情", True, LIGHT_GRAY)
        hint_rect = hint_text.get_rect(centerx=details_rect.centerx, bottom=details_rect.bottom - 10)
        screen.blit(hint_text, hint_rect)

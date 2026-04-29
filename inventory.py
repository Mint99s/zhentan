# -*- coding: utf-8 -*-
"""背包系统 - 写实风格"""

import pygame
from config import *
from ui import draw_panel, draw_gradient_rect, draw_decorative_border


class Inventory:
    """背包类"""
    
    def __init__(self, game):
        self.game = game
        self.selected_evidence = None
        self.scroll_offset = 0
        self.max_items_per_page = 12
        self.details_visible = False
        self.mouse_pos = (0, 0)
    
    def update_mouse_pos(self, pos):
        """更新鼠标位置"""
        self.mouse_pos = pos
    
    def handle_event(self, event):
        """处理事件"""
        if event.type == pygame.MOUSEMOTION:
            self.update_mouse_pos(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos
            
            close_rect = pygame.Rect(SCREEN_WIDTH - 60, 20, 40, 40)
            if close_rect.collidepoint(pos):
                self.game.toggle_inventory()
                return
            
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
            
            self.details_visible = False
            self.selected_evidence = None
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE or event.key == pygame.K_i:
                self.game.toggle_inventory()
    
    def draw(self):
        """绘制背包 - 写实风格"""
        screen = self.game.screen
        font_medium = self.game.font_medium
        font_large = self.game.font_large
        font_small = self.game.font_small
        
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(overlay, (0, 0, 0, OVERLAY_ALPHA), (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        screen.blit(overlay, (0, 0))
        
        panel_rect = pygame.Rect(50, 50, SCREEN_WIDTH - 100, SCREEN_HEIGHT - 100)
        
        inner_rect = panel_rect.inflate(-6, -6)
        draw_gradient_rect(screen, inner_rect, (35, 30, 25), (25, 20, 15), vertical=True)
        
        title_bg_rect = pygame.Rect(panel_rect.x, panel_rect.y, panel_rect.width, 50)
        draw_gradient_rect(screen, title_bg_rect, MAHOGANY, DARK_BROWN, vertical=True)
        pygame.draw.line(screen, BRASS, (panel_rect.x, panel_rect.y + 50), 
                        (panel_rect.x + panel_rect.width, panel_rect.y + 50), 2)
        
        title_text = font_large.render("证据背包", True, TEXT_HIGHLIGHT)
        title_rect = title_text.get_rect(center=title_bg_rect.center)
        screen.blit(title_text, title_rect)
        
        draw_decorative_border(screen, panel_rect, BRASS)
        
        close_rect = pygame.Rect(SCREEN_WIDTH - 60, 25, 40, 40)
        draw_gradient_rect(screen, close_rect, WINE_RED, BURGUNDY, vertical=True)
        pygame.draw.rect(screen, BRASS, close_rect, 1)
        close_text = font_medium.render("×", True, TEXT_NORMAL)
        close_text_rect = close_text.get_rect(center=close_rect.center)
        screen.blit(close_text, close_text_rect)
        
        collected = self.game.evidence_manager.get_collected_evidence()
        
        if not collected:
            empty_text = font_medium.render("暂无收集的证据，请探索场景寻找线索。", True, TEXT_DARK)
            empty_rect = empty_text.get_rect(center=panel_rect.center)
            
            empty_bg = pygame.Rect(empty_rect.x - 30, empty_rect.y - 15, 
                                   empty_rect.width + 60, empty_rect.height + 30)
            draw_gradient_rect(screen, empty_bg, (40, 35, 30), (30, 25, 20), vertical=True)
            pygame.draw.rect(screen, BRASS, empty_bg, 1)
            
            screen.blit(empty_text, empty_rect)
        else:
            items_per_row = 4
            start_y = 120
            
            for i, evidence in enumerate(collected):
                row = i // items_per_row
                col = i % items_per_row
                x = 100 + col * 250
                y = start_y + row * 120
                
                item_rect = pygame.Rect(x, y, 200, 100)
                
                is_hover = item_rect.collidepoint(self.mouse_pos)
                is_selected = self.selected_evidence == evidence
                
                if is_selected:
                    draw_gradient_rect(screen, item_rect, (80, 70, 50), (60, 50, 40), vertical=True)
                    pygame.draw.rect(screen, GOLD, item_rect, 2)
                elif is_hover:
                    draw_gradient_rect(screen, item_rect, (60, 55, 50), (45, 40, 35), vertical=True)
                    pygame.draw.rect(screen, BRASS, item_rect, 2)
                else:
                    draw_gradient_rect(screen, item_rect, (50, 45, 40), (35, 30, 25), vertical=True)
                    pygame.draw.rect(screen, BUTTON_BORDER, item_rect, 1)
                
                inner_item_rect = item_rect.inflate(-3, -3)
                pygame.draw.rect(screen, (20, 15, 10), inner_item_rect, 1)
                
                if evidence.image:
                    icon_rect = evidence.image.get_rect(topleft=(x + 15, y + 20))
                    screen.blit(evidence.image, icon_rect)
                else:
                    icon_rect = pygame.Rect(x + 15, y + 20, 60, 60)
                    draw_gradient_rect(screen, icon_rect, evidence.color, 
                                      tuple(max(0, c - 30) for c in evidence.color), vertical=True)
                    pygame.draw.rect(screen, BRASS, icon_rect, 1)
                
                name_text = font_medium.render(evidence.name, True, TEXT_NORMAL)
                name_rect = name_text.get_rect(topleft=(x + 90, y + 25))
                screen.blit(name_text, name_rect)
                
                type_text = font_small.render(f"类型: {evidence.get_type_name()}", True, TEXT_DARK)
                type_rect = type_text.get_rect(topleft=(x + 90, y + 55))
                screen.blit(type_text, type_rect)
            
            if self.details_visible and self.selected_evidence:
                self.draw_details()
    
    def draw_details(self):
        """绘制证据详情 - 写实风格"""
        if not self.selected_evidence:
            return
        
        screen = self.game.screen
        font_medium = self.game.font_medium
        font_large = self.game.font_large
        font_small = self.game.font_small
        
        details_rect = pygame.Rect(SCREEN_WIDTH // 2 - 300, SCREEN_HEIGHT // 2 - 200, 600, 400)
        
        inner_rect = details_rect.inflate(-4, -4)
        draw_gradient_rect(screen, inner_rect, (40, 35, 30), (30, 25, 20), vertical=True)
        
        title_bg_rect = pygame.Rect(details_rect.x, details_rect.y, details_rect.width, 45)
        draw_gradient_rect(screen, title_bg_rect, MAHOGANY, DARK_BROWN, vertical=True)
        pygame.draw.line(screen, BRASS, (details_rect.x, details_rect.y + 45), 
                        (details_rect.x + details_rect.width, details_rect.y + 45), 2)
        
        title_text = font_large.render("证据详情", True, TEXT_HIGHLIGHT)
        title_rect = title_text.get_rect(center=title_bg_rect.center)
        screen.blit(title_text, title_rect)
        
        draw_decorative_border(screen, details_rect, BRASS)
        
        image_bg_rect = pygame.Rect(details_rect.left + 25, details_rect.top + 65, 130, 130)
        draw_gradient_rect(screen, image_bg_rect, (50, 45, 40), (35, 30, 25), vertical=True)
        pygame.draw.rect(screen, BRASS, image_bg_rect, 1)
        
        if self.selected_evidence.image:
            scaled_image = pygame.transform.scale(self.selected_evidence.image, (100, 100))
            image_rect = scaled_image.get_rect(center=image_bg_rect.center)
            screen.blit(scaled_image, image_rect)
        else:
            icon_rect = pygame.Rect(image_bg_rect.centerx - 40, image_bg_rect.centery - 40, 80, 80)
            draw_gradient_rect(screen, icon_rect, self.selected_evidence.color,
                              tuple(max(0, c - 30) for c in self.selected_evidence.color), vertical=True)
            pygame.draw.rect(screen, BRASS, icon_rect, 1)
        
        name_bg_rect = pygame.Rect(details_rect.left + 170, details_rect.top + 65, 400, 40)
        draw_gradient_rect(screen, name_bg_rect, (60, 50, 40), (45, 35, 30), vertical=True)
        pygame.draw.rect(screen, BRASS, name_bg_rect, 1)
        
        name_text = font_large.render(self.selected_evidence.name, True, TEXT_HIGHLIGHT)
        name_rect = name_text.get_rect(center=name_bg_rect.center)
        screen.blit(name_text, name_rect)
        
        type_bg_rect = pygame.Rect(details_rect.left + 170, details_rect.top + 115, 400, 35)
        pygame.draw.rect(screen, (45, 40, 35), type_bg_rect)
        pygame.draw.rect(screen, BUTTON_BORDER, type_bg_rect, 1)
        
        type_text = font_medium.render(f"类型: {self.selected_evidence.get_type_name()}", True, TEXT_NORMAL)
        type_rect = type_text.get_rect(center=type_bg_rect.center)
        screen.blit(type_text, type_rect)
        
        desc_title_bg = pygame.Rect(details_rect.left + 25, details_rect.top + 210, 550, 35)
        draw_gradient_rect(screen, desc_title_bg, (50, 45, 40), (40, 35, 30), vertical=True)
        pygame.draw.rect(screen, BRASS, desc_title_bg, 1)
        
        desc_title = font_medium.render("描述", True, TEXT_HIGHLIGHT)
        desc_title_rect = desc_title.get_rect(x=desc_title_bg.x + 15, centery=desc_title_bg.centery)
        screen.blit(desc_title, desc_title_rect)
        
        desc_area_rect = pygame.Rect(details_rect.left + 25, details_rect.top + 255, 550, 100)
        pygame.draw.rect(screen, (35, 30, 25), desc_area_rect)
        pygame.draw.rect(screen, BUTTON_BORDER, desc_area_rect, 1)
        
        words = self.selected_evidence.description.split()
        lines = []
        current_line = ""
        
        for word in words:
            test_line = current_line + (" " if current_line else "") + word
            test_surface = font_small.render(test_line, True, WHITE)
            if test_surface.get_width() > 520:
                if current_line:
                    lines.append(current_line)
                current_line = word
            else:
                current_line = test_line
        
        if current_line:
            lines.append(current_line)
        
        for i, line in enumerate(lines):
            if i >= 4:
                break
            line_text = font_small.render(line, True, TEXT_NORMAL)
            line_rect = line_text.get_rect(topleft=(desc_area_rect.x + 10, desc_area_rect.y + 10 + i * 22))
            screen.blit(line_text, line_rect)
        
        hint_text = font_small.render("点击其他位置关闭详情", True, TEXT_DARK)
        hint_rect = hint_text.get_rect(centerx=details_rect.centerx, bottom=details_rect.bottom - 8)
        screen.blit(hint_text, hint_rect)

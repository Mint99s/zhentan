# -*- coding: utf-8 -*-
"""结局系统"""

import pygame
from config import *

class EndingManager:
    """结局管理器"""
    
    def __init__(self, game):
        self.game = game
        self.current_ending = None
        self.ending_index = 0
        self.text_display_index = 0
        self.text_complete = False
        self.conclusion_score = 0
        self.conclusion_rating = ""
        self.showing_score = False
    
    def determine_ending(self, accused_suspect):
        """根据指认的嫌疑人确定结局"""
        if not accused_suspect:
            return "bad"
        
        # 检查是否指认了真凶（夫人）
        if accused_suspect.suspect_id == "wife" and accused_suspect.is_guilty:
            # 检查证据收集情况
            required_evidence = ["insurance_policy", "love_letter", "secret_diary", 
                                "wine_glass", "blood_knife", "broken_watch"]
            evidence_count = sum(1 for e in required_evidence if e in self.game.collected_evidence)
            
            required_npcs = ["butler", "wife", "son", "secretary", "cook"]
            npc_count = sum(1 for n in required_npcs if n in self.game.talked_npcs)
            
            if evidence_count >= 6 and npc_count >= 5:
                return "perfect"
            elif evidence_count >= 4 and npc_count >= 3:
                return "good"
            else:
                return "normal"
        else:
            # 指认错误
            return "bad"
    
    def get_ending_text(self, ending_type, accused_suspect):
        """获取结局文本"""
        endings = {
            "perfect": {
                "title": "完美结案",
                "texts": [
                    "在您出色的调查下，案件真相大白！",
                    f"张美丽承认了自己的罪行。她与情人合谋，为了骗取{500}万保险金而杀害了丈夫。",
                    "那晚，她在酒中下药迷昏丈夫，然后用刀刺死了他。",
                    "损坏的手表记录下了准确的作案时间，而她的情书则暴露了她的动机。",
                    "在铁证面前，张美丽无从抵赖，最终被绳之以法。",
                    "您的调查无懈可击，所有证据都指向真凶。这是一次完美的结案！"
                ],
                "score_bonus": 100
            },
            "good": {
                "title": "成功破案",
                "texts": [
                    "您成功破获了这起谋杀案！",
                    f"张美丽是真凶。她为了骗取{500}万保险金而杀害了丈夫。",
                    "虽然您没有收集到所有证据，但关键线索已经足够指向真凶。",
                    "在您的推理面前，张美丽的防线崩溃了，最终承认了罪行。",
                    "案件顺利解决，正义得到了伸张。"
                ],
                "score_bonus": 70
            },
            "normal": {
                "title": "勉强破案",
                "texts": [
                    "您最终破获了案件，但过程有些惊险...",
                    f"张美丽确实是凶手。然而，由于证据不够充分，",
                    "她在审讯中几乎逃脱了制裁。",
                    "幸运的是，在最后关头，她的心理防线崩溃，坦白了一切。",
                    "这次破案有些侥幸。下次调查请更加细致一些。"
                ],
                "score_bonus": 40
            },
            "bad": {
                "title": "错误的判决",
                "texts": [
                    "您指认了错误的嫌疑人...",
                    f"{accused_suspect.name if accused_suspect else '某人'}被误判有罪，投入了监狱。",
                    "然而，真正的凶手张美丽却逍遥法外。",
                    "几个月后，类似的案件再次发生...",
                    "您的错误判断导致了无辜者蒙冤，真凶逃脱。",
                    "作为侦探，这是一次不可原谅的失败。"
                ],
                "score_bonus": 0
            }
        }
        
        return endings.get(ending_type, endings["bad"])
    
    def calculate_final_score(self, ending_type):
        """计算最终分数"""
        base_score = self.game.score
        
        ending_bonus = {
            "perfect": 100,
            "good": 70,
            "normal": 40,
            "bad": 0
        }.get(ending_type, 0)
        
        # 证据收集奖励
        evidence_bonus = len(self.game.collected_evidence) * 5
        
        # NPC询问奖励
        npc_bonus = len(self.game.talked_npcs) * 3
        
        final_score = base_score + ending_bonus + evidence_bonus + npc_bonus
        
        # 确定评级
        if final_score >= 200:
            rating = "S级 - 传奇侦探"
        elif final_score >= 150:
            rating = "A级 - 优秀侦探"
        elif final_score >= 100:
            rating = "B级 - 合格侦探"
        elif final_score >= 50:
            rating = "C级 - 新手侦探"
        else:
            rating = "D级 - 失败的侦探"
        
        return final_score, rating
    
    def handle_event(self, event):
        """处理结局事件"""
        if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
            if self.text_complete:
                self.next_ending_text()
            else:
                self.show_full_text()
    
    def handle_conclusion_event(self, event):
        """处理结案评分事件"""
        if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
            # 返回主菜单
            self.game.state = STATE_MENU
            self.reset()
    
    def next_ending_text(self):
        """下一段结局文本"""
        if self.current_ending:
            self.ending_index += 1
            
            if self.ending_index >= len(self.current_ending["texts"]):
                # 结局显示完毕，显示评分
                self.showing_score = True
                self.game.state = STATE_CONCLUSION
            else:
                self.text_display_index = 0
                self.text_complete = False
    
    def show_full_text(self):
        """显示完整文本"""
        if self.current_ending and self.ending_index < len(self.current_ending["texts"]):
            self.text_complete = True
    
    def start_ending(self, accused_suspect):
        """开始结局"""
        ending_type = self.determine_ending(accused_suspect)
        self.current_ending = self.get_ending_text(ending_type, accused_suspect)
        self.conclusion_score, self.conclusion_rating = self.calculate_final_score(ending_type)
        self.ending_index = 0
        self.text_display_index = 0
        self.text_complete = False
        self.showing_score = False
    
    def reset(self):
        """重置结局状态"""
        self.current_ending = None
        self.ending_index = 0
        self.text_display_index = 0
        self.text_complete = False
        self.showing_score = False
        
        # 重置游戏进度（但保留分数显示用）
        # 实际上这里应该创建新游戏，但为了简单，我们返回主菜单
    
    def update(self):
        """更新结局文本显示"""
        if self.current_ending and not self.text_complete:
            if self.ending_index < len(self.current_ending["texts"]):
                full_text = self.current_ending["texts"][self.ending_index]
                if self.text_display_index < len(full_text):
                    self.text_display_index += 2
                else:
                    self.text_complete = True
    
    def draw(self):
        """绘制结局"""
        screen = self.game.screen
        font_medium = self.game.font_medium
        font_large = self.game.font_large
        font_title = self.game.font_title
        
        # 更新文本显示
        self.update()
        
        # 黑色背景
        pygame.draw.rect(screen, BLACK, (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        if not self.current_ending:
            return
        
        # 绘制标题
        title_text = font_title.render(self.current_ending["title"], True, GOLD)
        title_rect = title_text.get_rect(centerx=SCREEN_WIDTH // 2, top=100)
        screen.blit(title_text, title_rect)
        
        # 绘制分隔线
        pygame.draw.line(screen, GOLD, (200, 180), (SCREEN_WIDTH - 200, 180), 2)
        
        # 绘制当前文本
        if self.ending_index < len(self.current_ending["texts"]):
            full_text = self.current_ending["texts"][self.ending_index]
            display_text = full_text[:self.text_display_index]
            
            # 自动换行
            words = display_text.split()
            lines = []
            current_line = ""
            
            for word in words:
                test_line = current_line + (" " if current_line else "") + word
                test_surface = font_medium.render(test_line, True, WHITE)
                if test_surface.get_width() > SCREEN_WIDTH - 200:
                    if current_line:
                        lines.append(current_line)
                    current_line = word
                else:
                    current_line = test_line
            
            if current_line:
                lines.append(current_line)
            
            # 绘制文本
            start_y = 250
            for i, line in enumerate(lines):
                line_text = font_medium.render(line, True, WHITE)
                line_rect = line_text.get_rect(centerx=SCREEN_WIDTH // 2, top=start_y + i * 40)
                screen.blit(line_text, line_rect)
        
        # 继续提示
        if self.text_complete:
            hint_text = font_medium.render("点击或按任意键继续...", True, LIGHT_GRAY)
            hint_rect = hint_text.get_rect(centerx=SCREEN_WIDTH // 2, bottom=SCREEN_HEIGHT - 50)
            screen.blit(hint_text, hint_rect)
    
    def draw_conclusion(self):
        """绘制结案评分"""
        screen = self.game.screen
        font_medium = self.game.font_medium
        font_large = self.game.font_large
        font_title = self.game.font_title
        
        # 黑色背景
        pygame.draw.rect(screen, BLACK, (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        # 标题
        title_text = font_title.render("结案报告", True, GOLD)
        title_rect = title_text.get_rect(centerx=SCREEN_WIDTH // 2, top=80)
        screen.blit(title_text, title_rect)
        
        # 分隔线
        pygame.draw.line(screen, GOLD, (200, 160), (SCREEN_WIDTH - 200, 160), 2)
        
        # 评分详情
        start_y = 200
        
        # 基础分数
        base_text = font_medium.render(f"基础调查分: {self.game.score}", True, WHITE)
        base_rect = base_text.get_rect(centerx=SCREEN_WIDTH // 2, top=start_y)
        screen.blit(base_text, base_rect)
        
        # 证据收集
        evidence_text = font_medium.render(f"证据收集奖励: {len(self.game.collected_evidence) * 5}", True, WHITE)
        evidence_rect = evidence_text.get_rect(centerx=SCREEN_WIDTH // 2, top=start_y + 50)
        screen.blit(evidence_text, evidence_rect)
        
        # NPC询问
        npc_text = font_medium.render(f"NPC询问奖励: {len(self.game.talked_npcs) * 3}", True, WHITE)
        npc_rect = npc_text.get_rect(centerx=SCREEN_WIDTH // 2, top=start_y + 100)
        screen.blit(npc_text, npc_rect)
        
        # 分隔线
        pygame.draw.line(screen, LIGHT_GRAY, (SCREEN_WIDTH // 2 - 150, start_y + 160), 
                        (SCREEN_WIDTH // 2 + 150, start_y + 160), 1)
        
        # 最终分数
        final_text = font_large.render(f"最终得分: {self.conclusion_score}", True, GOLD)
        final_rect = final_text.get_rect(centerx=SCREEN_WIDTH // 2, top=start_y + 180)
        screen.blit(final_text, final_rect)
        
        # 评级
        rating_text = font_title.render(self.conclusion_rating, True, GOLD)
        rating_rect = rating_text.get_rect(centerx=SCREEN_WIDTH // 2, top=start_y + 250)
        screen.blit(rating_text, rating_rect)
        
        # 统计信息
        stats_y = start_y + 350
        stats_text = font_medium.render("--- 调查统计 ---", True, LIGHT_GRAY)
        stats_rect = stats_text.get_rect(centerx=SCREEN_WIDTH // 2, top=stats_y)
        screen.blit(stats_text, stats_rect)
        
        e_count = len(self.game.collected_evidence)
        e_text = font_medium.render(f"收集证据: {e_count}/6", True, WHITE)
        e_rect = e_text.get_rect(centerx=SCREEN_WIDTH // 2, top=stats_y + 40)
        screen.blit(e_text, e_rect)
        
        n_count = len(self.game.talked_npcs)
        n_text = font_medium.render(f"询问人员: {n_count}/5", True, WHITE)
        n_rect = n_text.get_rect(centerx=SCREEN_WIDTH // 2, top=stats_y + 80)
        screen.blit(n_text, n_rect)
        
        # 返回提示
        hint_text = font_medium.render("点击或按任意键返回主菜单", True, LIGHT_GRAY)
        hint_rect = hint_text.get_rect(centerx=SCREEN_WIDTH // 2, bottom=SCREEN_HEIGHT - 50)
        screen.blit(hint_text, hint_rect)

from manim import *

class MainScene(Scene):
    def construct(self):
        # 1. 配置参数
        grid_width = 11.5
        grid_height = 6.5 # 稍微压扁一点，给上下留出更多文字空间
        num_rows, num_cols = 3, 4
        cell_width = grid_width / (num_cols + 2)
        cell_height = grid_height / (num_rows + 2)
        
        costs = [[3, 11, 3, 10], [1, 9, 2, 8], [7, 4, 10, 5]]
        supply_init = [7, 4, 9]
        demand_init = [3, 6, 5, 6]
        row_labels_text = ["A", "B", "C"]
        col_labels_text = ["1", "2", "3", "4"]

        # 2. 创建网格
        grid = VGroup()
        for i in range(num_rows + 2):
            grid.add(Line([-grid_width/2, grid_height/2 - i*cell_height, 0], 
                          [grid_width/2, grid_height/2 - i*cell_height, 0]))
        for j in range(num_cols + 2):
            grid.add(Line([-grid_width/2 + j*cell_width, grid_height/2, 0], 
                          [-grid_width/2 + j*cell_width, -grid_height/2, 0]))
        
        # 将表格稍微上移，给底部的详细解释留出空间
        grid.set_stroke(WHITE, width=2).shift(UP * 0.2)

        # 3. 创建标签 (使用相对 grid 的坐标)
        def get_cell_pos(r, c): 
            return grid.get_corner(UL) + np.array([(c + 0.5) * cell_width, -(r + 0.5) * cell_height, 0])

        cost_labels = VGroup(*[
            Text(str(costs[i][j]), font_size=26).move_to(get_cell_pos(i+1, j+1))
            for i in range(num_rows) for j in range(num_cols)
        ])
        
        row_labels = VGroup(*[Text(row_labels_text[i], font_size=30, color=BLUE).move_to(get_cell_pos(i+1, 0)) for i in range(num_rows)])
        col_labels = VGroup(*[Text(col_labels_text[j], font_size=30, color=GREEN).move_to(get_cell_pos(0, j+1)) for j in range(num_cols)])
        
        supply_tracker = [Text(str(s), font_size=28, color=BLUE).move_to(get_cell_pos(i+1, num_cols+1)) for i, s in enumerate(supply_init)]
        demand_tracker = [Text(str(d), font_size=28, color=GREEN).move_to(get_cell_pos(num_rows+1, j+1)) for j, d in enumerate(demand_init)]
        
        supply_labels = VGroup(*supply_tracker)
        demand_labels = VGroup(*demand_tracker)

        supply_header = Text("产量", font_size=26, color=BLUE).move_to(get_cell_pos(0, num_cols+1))
        demand_header = Text("销量", font_size=26, color=GREEN).move_to(get_cell_pos(num_rows+1, 0))

        # 4. 标题与说明文字
        title = Text("运输问题 - 最小元素法", font_size=38, color=YELLOW).to_edge(UP, buff=0.3)
        guide_text = Text("步骤说明将显示在这里", font_size=30, color=LIGHT_GRAY).to_edge(UP, buff=0.3)

        # 5. Shot 1: 初始化
        self.play(Write(title))
        self.play(
            Create(grid),
            FadeIn(cost_labels, row_labels, col_labels, supply_labels, demand_labels),
            Write(supply_header), Write(demand_header),
            run_time=2
        )
        self.wait(1)
        # 隐去标题，淡入引导语
        self.play(ReplacementTransform(title, guide_text))
        
        all_allocs = VGroup()
        all_strikes = VGroup()
        current_step_desc = None

        # 6. 核心迭代函数
        def run_iteration(row, col, alloc, new_sup, new_dem, logic_note, math_note):
            nonlocal current_step_desc, guide_text
            
            pos = get_cell_pos(row+1, col+1)
            
            # 更新顶部动作文本
            new_guide = Text(logic_note, font_size=32, color=YELLOW).to_edge(UP, buff=0.3)
            
            # 更新底部影响文本 (解释划去谁，剩下多少)
            step_desc = Text(math_note, font_size=28, color=WHITE).next_to(grid, DOWN, buff=0.4)

            highlight = RoundedRectangle(width=cell_width-0.2, height=cell_height-0.2, stroke_color=YELLOW).move_to(pos)
            
            animations = [ReplacementTransform(guide_text, new_guide), Create(highlight)]
            if current_step_desc:
                animations.append(ReplacementTransform(current_step_desc, step_desc))
            else:
                animations.append(Write(step_desc))
            
            self.play(*animations)
            guide_text = new_guide
            current_step_desc = step_desc

            # 填写分配数值
            alloc_marker = Text(str(alloc), font_size=24, color=YELLOW).move_to(pos + np.array([cell_width/4, cell_height/4, 0]))
            all_allocs.add(alloc_marker)
            self.play(Write(alloc_marker))

            # --- 更新产量 (Supply) 并展示影响 ---
            if new_sup == 0:
                zero_sup = Text("0", font_size=28, color=RED).move_to(supply_tracker[row].get_center())
                strike_y = get_cell_pos(row+1, 0)[1]
                strike = Line([grid.get_left()[0]+cell_width, strike_y, 0], [grid.get_right()[0]-cell_width, strike_y, 0], color=RED, stroke_width=6)
                self.play(Transform(supply_tracker[row], zero_sup), run_time=0.6)
                self.play(Create(strike), FadeOut(supply_tracker[row]), run_time=0.6)
                all_strikes.add(strike)
            else:
                new_sup_obj = Text(str(new_sup), font_size=28, color=BLUE).move_to(supply_tracker[row].get_center())
                self.play(Transform(supply_tracker[row], new_sup_obj))
                supply_tracker[row] = new_sup_obj

            # --- 更新销量 (Demand) 并展示影响 ---
            if new_dem == 0:
                zero_dem = Text("0", font_size=28, color=RED).move_to(demand_tracker[col].get_center())
                strike_x = get_cell_pos(0, col+1)[0]
                strike = Line([strike_x, grid.get_top()[1]-cell_height, 0], [strike_x, grid.get_bottom()[1]+cell_height, 0], color=RED, stroke_width=6)
                self.play(Transform(demand_tracker[col], zero_dem), run_time=0.6)
                self.play(Create(strike), FadeOut(demand_tracker[col]), run_time=0.6)
                all_strikes.add(strike)
            else:
                new_dem_obj = Text(str(new_dem), font_size=28, color=GREEN).move_to(demand_tracker[col].get_center())
                self.play(Transform(demand_tracker[col], new_dem_obj))
                demand_tracker[col] = new_dem_obj

            self.play(FadeOut(highlight))
            self.wait(0.5)

        # 7. 迭代数据：加入明确的影响说明
        # 格式: (行, 列, 分配量, 新产量, 新销量, 顶部的动作说明, 底部的具体影响说明)
        iters = [
            (1, 0, 3, 1, 0, "1. 找最小成本 1 (B1格) -> 分配 min(4, 3) = 3", "影响: 第 1 列销量已满足(划去)，行 B 剩余产量变为 4 - 3 = 1"),
            (1, 2, 1, 0, 4, "2. 找剩余最小成本 2 (B3格) -> 分配 min(1, 5) = 1", "影响: 行 B 产量已耗尽(划去)，第 3 列剩余销量变为 5 - 1 = 4"),
            (0, 2, 4, 3, 0, "3. 找剩余最小成本 3 (A3格) -> 分配 min(7, 4) = 4", "影响: 第 3 列销量已满足(划去)，行 A 剩余产量变为 7 - 4 = 3"),
            (2, 1, 6, 3, 0, "4. 找剩余最小成本 4 (C2格) -> 分配 min(9, 6) = 6", "影响: 第 2 列销量已满足(划去)，行 C 剩余产量变为 9 - 6 = 3"),
            (2, 3, 3, 0, 3, "5. 找剩余最小成本 5 (C4格) -> 分配 min(3, 6) = 3", "影响: 行 C 产量已耗尽(划去)，第 4 列剩余销量变为 6 - 3 = 3"),
            (0, 3, 3, 0, 0, "6. 最后剩余 A4 格 -> 分配 3", "影响: 产量 3 与需求 3 同时清零，全部分配完毕")
        ]

        for it in iters:
            run_iteration(*it)

        # 8. 总结
        self.play(FadeOut(guide_text), FadeOut(current_step_desc))
        final_logic = Text("所有产销需求已平衡分配完毕", font_size=36, color=GREEN).to_edge(UP, buff=0.3)
        formula = Text("总运费 Z = 1×3 + 2×1 + 3×4 + 4×6 + 5×3 + 10×3 = 86", font_size=30, color=YELLOW).next_to(grid, DOWN, buff=0.5)
        
        self.play(Write(final_logic))
        self.play(Write(formula))
        self.wait(4)
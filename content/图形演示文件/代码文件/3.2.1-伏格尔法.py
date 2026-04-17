from manim import *
from manim import Scene

class MainScene(Scene):
    def construct(self):
        # 1. 配置参数
        grid_width = 10.0
        grid_height = 5.2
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
            grid.add(Line(
                [-grid_width/2, grid_height/2 - i*cell_height, 0],
                [grid_width/2, grid_height/2 - i*cell_height, 0]
            ))
        for j in range(num_cols + 2):
            grid.add(Line(
                [-grid_width/2 + j*cell_width, grid_height/2, 0],
                [-grid_width/2 + j*cell_width, -grid_height/2, 0]
            ))
        grid.set_stroke(WHITE, width=2).shift(UP * 0.4 + LEFT * 0.5)
        
        # 3. 创建标签 (基于 grid 定位)
        def get_cell_pos(r, c):
            return grid.get_corner(UL) + np.array([(c + 0.5) * cell_width, -(r + 0.5) * cell_height, 0])
        
        cost_labels = VGroup(*[
            Text(str(costs[i][j]), font_size=26).move_to(get_cell_pos(i+1, j+1))
            for i in range(num_rows) for j in range(num_cols)
        ])
        
        row_labels = VGroup(*[
            Text(row_labels_text[i], font_size=28, color=BLUE).move_to(get_cell_pos(i+1, 0))
            for i in range(num_rows)
        ])
        
        col_labels = VGroup(*[
            Text(col_labels_text[j], font_size=28, color=GREEN).move_to(get_cell_pos(0, j+1))
            for j in range(num_cols)
        ])
        
        supply_tracker = [
            Text(str(s), font_size=28, color=BLUE).move_to(get_cell_pos(i+1, num_cols+1))
            for i, s in enumerate(supply_init)
        ]
        demand_tracker = [
            Text(str(d), font_size=28, color=GREEN).move_to(get_cell_pos(num_rows+1, j+1))
            for j, d in enumerate(demand_init)
        ]
        
        supply_labels = VGroup(*supply_tracker)
        demand_labels = VGroup(*demand_tracker)
        
        supply_header = Text("产量", font_size=24, color=BLUE).move_to(get_cell_pos(0, num_cols+1))
        demand_header = Text("销量", font_size=24, color=GREEN).move_to(get_cell_pos(num_rows+1, 0))
        
        # 4. 标题与说明文字
        title = Text("运输问题 - 伏格尔法 (VAM)", font_size=38, color=YELLOW).to_edge(UP, buff=0.2)
        guide_text = Text("步骤说明将显示在这里", font_size=28, color=LIGHT_GRAY).to_edge(UP, buff=0.2)
        
        # Shot 1: 初始化 Tableau
        self.play(Write(title))
        self.play(
            Create(grid),
            FadeIn(cost_labels, row_labels, col_labels, supply_labels, demand_labels),
            Write(supply_header),
            Write(demand_header),
            run_time=2
        )
        self.wait(1)
        
        # Shot 2: Title to Guide Transition
        self.play(ReplacementTransform(title, guide_text))
        
        all_allocs = VGroup()
        all_strikes = VGroup()
        current_step_desc = None
        
        # 6. 核心迭代函数
        def run_iteration(row, col, alloc, new_sup, new_dem, guide_note, math_note, row_pens=None, col_pens=None, max_pen=None):
            nonlocal current_step_desc, guide_text
            
            # A. 更新顶部指导文本
            new_guide = Text(guide_note, font_size=28, color=YELLOW).to_edge(UP, buff=0.2)
            self.play(ReplacementTransform(guide_text, new_guide))
            guide_text = new_guide
            
            penalties_group = VGroup()
            
            # B. 动态显示行/列差额
            if row_pens is not None and col_pens is not None:
                for i, p in enumerate(row_pens):
                    if p != '-':
                        pos = get_cell_pos(i+1, num_cols+1) + RIGHT * cell_width * 0.9
                        txt = Text(f"差:{p}", font_size=22, color=ORANGE).move_to(pos)
                        penalties_group.add(txt)
                        if max_pen == ('row', i):
                            penalties_group.add(SurroundingRectangle(txt, color=RED, buff=0.1, stroke_width=3))
                
                for j, p in enumerate(col_pens):
                    if p != '-':
                        pos = get_cell_pos(num_rows+1, j+1) + DOWN * cell_height * 0.7
                        txt = Text(f"差:{p}", font_size=22, color=ORANGE).move_to(pos)
                        penalties_group.add(txt)
                        if max_pen == ('col', j):
                            penalties_group.add(SurroundingRectangle(txt, color=RED, buff=0.1, stroke_width=3))
                
                self.play(FadeIn(penalties_group), run_time=1)
                self.wait(1)
            
            # C. 单元格分配与底部文字更新
            pos = get_cell_pos(row+1, col+1)
            step_desc = Text(math_note, font_size=26, color=WHITE).next_to(grid, DOWN, buff=1.2)
            highlight = RoundedRectangle(
                width=cell_width-0.2,
                height=cell_height-0.2,
                stroke_color=YELLOW
            ).move_to(pos)
            
            animations = [Create(highlight)]
            if current_step_desc:
                animations.append(ReplacementTransform(current_step_desc, step_desc))
            else:
                animations.append(Write(step_desc))
            
            self.play(*animations)
            current_step_desc = step_desc
            
            alloc_marker = Text(
                str(alloc),
                font_size=24,
                color=YELLOW
            ).move_to(pos + np.array([cell_width/4, cell_height/4, 0]))
            all_allocs.add(alloc_marker)
            self.play(Write(alloc_marker))
            
            # D. 更新产量销量及删除线
            if new_sup == 0:
                zero_sup = Text("0", font_size=28, color=RED).move_to(supply_tracker[row].get_center())
                strike_y = get_cell_pos(row+1, 0)[1]
                strike = Line(
                    [grid.get_left()[0]+cell_width, strike_y, 0],
                    [grid.get_right()[0]-cell_width, strike_y, 0],
                    color=RED,
                    stroke_width=6
                )
                self.play(Transform(supply_tracker[row], zero_sup), run_time=0.6)
                self.play(Create(strike), FadeOut(supply_tracker[row]), run_time=0.6)
                all_strikes.add(strike)
            else:
                new_sup_obj = Text(str(new_sup), font_size=28, color=BLUE).move_to(supply_tracker[row].get_center())
                self.play(Transform(supply_tracker[row], new_sup_obj))
                supply_tracker[row] = new_sup_obj
            
            if new_dem == 0:
                zero_dem = Text("0", font_size=28, color=RED).move_to(demand_tracker[col].get_center())
                strike_x = get_cell_pos(0, col+1)[0]
                strike = Line(
                    [strike_x, grid.get_top()[1]-cell_height, 0],
                    [strike_x, grid.get_bottom()[1]+cell_height, 0],
                    color=RED,
                    stroke_width=6
                )
                self.play(Transform(demand_tracker[col], zero_dem), run_time=0.6)
                self.play(Create(strike), FadeOut(demand_tracker[col]), run_time=0.6)
                all_strikes.add(strike)
            else:
                new_dem_obj = Text(str(new_dem), font_size=28, color=GREEN).move_to(demand_tracker[col].get_center())
                self.play(Transform(demand_tracker[col], new_dem_obj))
                demand_tracker[col] = new_dem_obj
            
            self.play(FadeOut(highlight), FadeOut(penalties_group))
            self.wait(0.5)
        
        # 迭代数据
        iters = [
            (1, 1, 6, 3, 0, "1. 计算行列次小与最小成本差额。最大差额为列 2(5)，在该列选最小成本 C2(4)", "影响：第 2 列销量满，划去；行 C 剩余产量变为 9 - 6 = 3", [0, 1, 1], [2, 5, 1, 3], ('col', 1)),
            (2, 3, 3, 0, 3, "2. 更新差额。最大差额变为列 4(3)，在该列选最小成本 C4(5)", "影响：行 C 产量耗尽，划去；第 4 列剩余销量变为 6 - 3 = 3", [0, 1, 2], [2, '-', 1, 3], ('col', 3)),
            (1, 0, 3, 1, 0, "3. 更新差额。列 1 与列 4 差同为 2，任选列 1，选最小成本 B1(1)", "影响：第 1 列销量满，划去；行 B 剩余产量变为 4 - 3 = 1", [0, 1, '-'], [2, '-', 1, 2], ('col', 0)),
            (0, 2, 5, 2, 0, "4. 更新差额。最大差额为行 A(7)，选该行最小成本 A3(3)", "影响：第 3 列销量满，划去；行 A 剩余产量变为 7 - 5 = 2", [7, 6, '-'], ['-', '-', 1, 2], ('row', 0)),
            (1, 3, 1, 0, 2, "5. 仅剩第 4 列，无需算差额。直接按列内最小成本分配，选 B4(8)", "影响：行 B 产量耗尽，划去；第 4 列剩余销量变为 3 - 1 = 2", None, None, None),
            (0, 3, 2, 0, 0, "6. 最后剩余唯一单元格 A4，分配所有剩余数值", "影响：产量 2 与需求 2 同时清零，全部分配完毕", None, None, None)
        ]
        
        # Shot 3-7: 执行迭代
        for it in iters:
            run_iteration(*it)
        
        # Shot 8: 最终总结与成本公式
        self.play(FadeOut(guide_text), FadeOut(current_step_desc))
        
        final_logic = Text(
            "伏格尔法分配完毕 (通常能得到更优解)",
            font_size=36,
            color=GREEN
        ).to_edge(UP, buff=0.2)
        
        formula = Text(
            "总运费 Z = 1×3 + 3×5 + 4×6 + 5×3 + 8×1 + 10×2 = 85\n(注：伏格尔法得出 85，优于最小元素法的 86)",
            font_size=28,
            color=YELLOW
        ).next_to(grid, DOWN, buff=0.8)
        
        self.play(Write(final_logic))
        self.play(Write(formula))
        self.wait(4)
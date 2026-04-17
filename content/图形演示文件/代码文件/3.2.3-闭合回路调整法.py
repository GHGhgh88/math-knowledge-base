from manim import *
from manim import Scene

class MainScene(Scene):
    def construct(self):
        # 配置参数
        grid_width = 11.0
        grid_height = 6.0
        num_rows, num_cols = 3, 4
        cell_width = grid_width / (num_cols + 2)
        cell_height = grid_height / (num_rows + 2)
        
        costs = [[3, 11, 3, 10], [1, 9, 2, 8], [7, 4, 10, 5]]
        supply_init = [7, 4, 9]
        demand_init = [3, 6, 5, 6]
        initial_allocs = {(1, 0): 3, (1, 2): 1, (0, 2): 4, (2, 1): 6, (2, 3): 3, (0, 3): 3}
        row_labels_text = ["A", "B", "C"]
        col_labels_text = ["1", "2", "3", "4"]
        
        # 创建网格
        grid = VGroup()
        for i in range(num_rows + 3):
            grid.add(Line([-grid_width/2, grid_height/2 - i*cell_height, 0], 
                         [grid_width/2, grid_height/2 - i*cell_height, 0]))
        for j in range(num_cols + 3):
            grid.add(Line([-grid_width/2 + j*cell_width, grid_height/2, 0], 
                         [-grid_width/2 + j*cell_width, -grid_height/2, 0]))
        grid.set_stroke(WHITE, width=2).shift(UP * 0.2)
        
        # 获取单元格位置
        def get_cell_pos(r, c):
            return grid.get_corner(UL) + np.array([(c + 0.5) * cell_width, -(r + 0.5) * cell_height, 0])
        
        # 成本标签
        cost_labels = VGroup(*[
            Text(str(costs[i][j]), font_size=26).move_to(get_cell_pos(i+1, j+1))
            for i in range(num_rows) for j in range(num_cols)
        ])
        
        # 行列标签
        row_labels = VGroup(*[
            Text(row_labels_text[i], font_size=28, color=BLUE).move_to(get_cell_pos(i+1, 0))
            for i in range(num_rows)
        ])
        col_labels = VGroup(*[
            Text(col_labels_text[j], font_size=28, color=GREEN).move_to(get_cell_pos(0, j+1))
            for j in range(num_cols)
        ])
        
        # 产量销量标签
        supply_labels = VGroup(*[
            Text(str(s), font_size=28, color=BLUE).move_to(get_cell_pos(i+1, num_cols+1))
            for i, s in enumerate(supply_init)
        ])
        demand_labels = VGroup(*[
            Text(str(d), font_size=28, color=GREEN).move_to(get_cell_pos(num_rows+1, j+1))
            for j, d in enumerate(demand_init)
        ])
        
        # 表头
        supply_header = Text("产量", font_size=26, color=BLUE).move_to(get_cell_pos(0, num_cols+1))
        demand_header = Text("销量", font_size=26, color=GREEN).move_to(get_cell_pos(num_rows+1, 0))
        
        all_static_text = VGroup(cost_labels, row_labels, col_labels, supply_labels, demand_labels, supply_header, demand_header)
        
        # 标题
        title = Text("运输问题 - 闭回路调整法", font_size=38, color=YELLOW).to_edge(UP, buff=0.2)
        
        # Shot 1: 初始化
        guide_text_initial = Text("当前为最小元素法初始解 (Z=86)", font_size=28, color=LIGHT_GRAY).to_edge(UP, buff=0.2)
        desc_text_initial = Text("初始调配方案已确定", font_size=26, color=WHITE).next_to(grid, DOWN, buff=0.4)
        
        self.play(Write(title))
        self.play(Create(grid), FadeIn(all_static_text), run_time=1.5)
        
        # 初始分配
        alloc_objs = {}
        for (r, c), val in initial_allocs.items():
            pos = get_cell_pos(r+1, c+1) + np.array([cell_width/4, cell_height/4, 0])
            txt = Text(str(val), font_size=24, color=YELLOW).move_to(pos)
            alloc_objs[(r, c)] = txt
            self.play(Write(txt), run_time=0.15)
        
        self.play(ReplacementTransform(title, guide_text_initial), Write(desc_text_initial))
        self.wait(1)
        
        # Shot 2: 定位目标单元格
        guide_text_identify = Text("1. 经计算发现空格 B4 的检验数为 -1，说明在此增加分配能降本", font_size=28, color=YELLOW).to_edge(UP, buff=0.2)
        desc_text_identify = Text("目标：调整非基变量 B4，寻找其闭回路", font_size=26, color=WHITE).next_to(grid, DOWN, buff=0.4)
        
        target_pos = get_cell_pos(2, 4)
        highlight_box = RoundedRectangle(width=cell_width-0.2, height=cell_height-0.2, stroke_color=RED, stroke_width=4).move_to(target_pos)
        
        self.play(ReplacementTransform(guide_text_initial, guide_text_identify), 
                  ReplacementTransform(desc_text_initial, desc_text_identify), 
                  Create(highlight_box))
        self.wait(1.5)
        
        # Shot 3: 构建闭回路
        guide_text_loop = Text("2. 绘制闭回路 (拐点必须是有分配量的基变量单元格)", font_size=28, color=YELLOW).to_edge(UP, buff=0.2)
        
        p_B4 = get_cell_pos(2, 4)
        p_A4 = get_cell_pos(1, 4)
        p_A3 = get_cell_pos(1, 3)
        p_B3 = get_cell_pos(2, 3)
        
        loop_arrows = VGroup(
            Arrow(p_B4, p_A4, buff=0.35, color=ORANGE, stroke_width=5),
            Arrow(p_A4, p_A3, buff=0.35, color=ORANGE, stroke_width=5),
            Arrow(p_A3, p_B3, buff=0.35, color=ORANGE, stroke_width=5),
            Arrow(p_B3, p_B4, buff=0.35, color=ORANGE, stroke_width=5)
        )
        
        def get_sign_pos(p):
            return p + np.array([cell_width/3, -cell_height/3.5, 0])
        
        sign_symbols = VGroup(
            Text("+", font_size=36, color=GREEN).move_to(get_sign_pos(p_B4)),
            Text("-", font_size=40, color=RED).move_to(get_sign_pos(p_A4)),
            Text("+", font_size=36, color=GREEN).move_to(get_sign_pos(p_A3)),
            Text("-", font_size=40, color=RED).move_to(get_sign_pos(p_B3))
        )
        
        self.play(ReplacementTransform(guide_text_identify, guide_text_loop))
        self.play(Create(loop_arrows), run_time=2)
        self.play(Write(sign_symbols))
        self.wait(1.5)
        
        # Shot 4: 计算 Theta
        guide_text_theta = Text("3. 确定调整量 θ (取标有负号 '-' 的单元格分配量的最小值)", font_size=28, color=YELLOW).to_edge(UP, buff=0.2)
        desc_text_theta = Text("θ = min(A4, B3) = min(3, 1) = 1", font_size=28, color=GREEN).next_to(grid, DOWN, buff=0.4)
        
        self.play(ReplacementTransform(guide_text_loop, guide_text_theta), 
                  ReplacementTransform(desc_text_identify, desc_text_theta))
        self.wait(2)
        
        # Shot 5: 执行调整
        guide_text_adjust = Text("4. 沿闭回路执行调整 (+θ, -θ)", font_size=28, color=YELLOW).to_edge(UP, buff=0.2)
        desc_text_adjust = Text("B4(+1), A4(-1), A3(+1), B3(-1)", font_size=28, color=WHITE).next_to(grid, DOWN, buff=0.4)
        
        self.play(ReplacementTransform(guide_text_theta, guide_text_adjust), 
                  ReplacementTransform(desc_text_theta, desc_text_adjust))
        
        # 新数值
        new_B4_val = Text("1", font_size=24, color=YELLOW).move_to(get_cell_pos(2, 4) + np.array([cell_width/4, cell_height/4, 0]))
        new_A4_val = Text("2", font_size=24, color=YELLOW).move_to(alloc_objs[(0, 3)].get_center())
        new_A3_val = Text("5", font_size=24, color=YELLOW).move_to(alloc_objs[(0, 2)].get_center())
        
        self.play(
            Write(new_B4_val),
            Transform(alloc_objs[(0, 3)], new_A4_val),
            Transform(alloc_objs[(0, 2)], new_A3_val),
            FadeOut(alloc_objs[(1, 2)], shift=UP),
            run_time=1.5
        )
        self.wait(1)
        
        # Shot 6: 最终验证
        guide_text_final = Text("一次闭回路调整完成！各行各列产销总量仍保持完美平衡。", font_size=30, color=GREEN).to_edge(UP, buff=0.2)
        desc_text_final = Text("新总运费 Z = 1×3 + 3×5 + 4×6 + 5×3 + 8×1 + 10×2 = 85\n(与伏格尔法最优解一致)", font_size=28, color=YELLOW).next_to(grid, DOWN, buff=0.4)
        
        self.play(FadeOut(highlight_box), FadeOut(loop_arrows), FadeOut(sign_symbols))
        self.play(ReplacementTransform(guide_text_adjust, guide_text_final), 
                  ReplacementTransform(desc_text_adjust, desc_text_final))
        self.wait(4)
import numpy as np
from manim import *
from manim_scripts.engraving import *
from functools import partial

#settings for video
config.pixel_width = 1080
config.pixel_height = 1920

TEXT_COLOR = WHITE
HC_R = BS381.POST_OFFICE_RED
HC_G = BS381.OLIVE_GREEN
HC_B = BS381.STRONG_BLUE
HC_P = BS381.DARK_VIOLET

bp_background = ManimColor.from_hex("#072138")
vs_grey = ManimColor.from_hex("#121314")
vs_orange = ManimColor.from_hex("#FFA63F")
vs_purple = ManimColor.from_hex("#D29AC2")
vs_blue = ManimColor.from_hex("#3E9CD6")
vs_green = ManimColor.from_hex("#4EBA79")
vs_white = ManimColor.from_hex("#C9D1D9")
vs_yellow = ManimColor.from_hex("#DCDCAA")
vs_gold = ManimColor.from_hex("#FFB30E")

class BaseScene(Scene):
    def clear_scene(self,clear_time = 1,exclude = []):
        for mobj in self.mobjects:
            mobj.clear_updaters()
        self.play(
            *[FadeOut(mob,run_time = clear_time)for mob in self.mobjects if mob not in exclude]
            # All mobjects in the screen are saved in self.mobjects
        )
class example(BaseScene):
    
    def construct(self):
        #init scene
        self.camera.background_color=bp_background
        bg_img = ImageMobject(r"E:\D&DWork\Universal Assets\Graphics\herald_coloured.png",z_index = -1).set_opacity(0.05)
        self.add(bg_img)
        
        self.camera.background_opacity = 1.
        Text.set_default(color = vs_white)
        Tex.set_default(color = vs_white)
        MathTex.set_default(color = vs_white)

        b = battery(ORIGIN+4*LEFT,2,width = 0.6)
        r = resistor(ORIGIN,2,width = 0.6,middle_lw=1.5).next_to(b,RIGHT,buff = 1)

        c1 = connecting_conduit(b,r)

        g1 = and_gate(r.get_end()+RIGHT)
        
        
        ci = cantrip_source(ORIGIN).next_to(b,2*UP)
        bu = switch(ci.get_end()+RIGHT)
        con_ci_bu = connecting_conduit(ci,bu)
        con_bu_and = connecting_conduit(bu,g1.input_A)
        c2 = connecting_conduit(r,g1.input_B)

        cast = caster(g1.get_end()+RIGHT)
        con_and_cast = connecting_conduit(g1,cast)
        end = connector_ends([b,cast])
        self.play(Write(b),Write(r),
                  Write(cast),Write(c1),
                  Write(g1),Write(ci),Write(bu),
                  Write(con_ci_bu),
                  Write(con_bu_and),
                  Write(c2),
                  Write(end),
                  Write(con_and_cast))
        self.wait(1)

        
        g2 = and_gate_engraved(r.get_end()+RIGHT)
        con_bu_and2 = connecting_conduit(bu,g2.input_A)
        c22 = connecting_conduit(r,g2.input_B)

        con_and_cast2 = connecting_conduit(g2,cast)
        end2 = connector_ends([b,cast])
        self.play(ReplacementTransform(g1,g2),
                  ReplacementTransform(con_bu_and,con_bu_and2),
                  ReplacementTransform(c2,c22),
                  ReplacementTransform(end,end2),
                  ReplacementTransform(con_and_cast,con_and_cast2))
        self.wait(1)

        self.play(bu.toggle())

        self.wait(1)

        self.play(bu.toggle())
        self.wait(1)
        self.clear_scene(exclude=[bg_img])

class python_basics(BaseScene):
    def construct(self):
        #init scene
        self.camera.background_color=bp_background
        bg_img = ImageMobject(r"E:\D&DWork\Universal Assets\Graphics\herald_coloured.png",z_index = -1).set_opacity(0.05)
        self.add(bg_img)

        box_w = 15
        py_box = RoundedRectangle(color = vs_white,height = box_w,width=(1/golden_ratio)*box_w,fill_color = vs_grey,fill_opacity = 1.0)

        py_label = Tex("python",font_size = 50,color = vs_yellow).next_to(py_box,UP,buff = 0.1).shift(3*LEFT)
        self.play(Write(py_box),Write(py_label))
        self.wait(1)


        #code_tex = Tex(r'class ball\\ \;self.\_\_init\_\_(mass)\\ \;\;self.mass = mass')

        ball_tex = Tex(r'Ball',font_size = 70,color = vs_blue).next_to(py_box.get_critical_point(LEFT+UP),DOWN+RIGHT,buff = 1.0)
        mass_tex = Tex(r"$\circledcirc$ Ball.mass",font_size = 60,color = vs_purple).next_to(ball_tex,DOWN,aligned_edge = LEFT).shift(0.5*RIGHT)
        radius_tex = Tex(r"$\circledcirc$ Ball.radius",font_size = 60,color = vs_purple).next_to(mass_tex,DOWN,aligned_edge=LEFT)
        self.play(Write(ball_tex))
        self.wait(1)
        self.play(Write(mass_tex))
        self.play(Write(radius_tex))
        self.wait(1)

        planet_tex = Tex(r'Planet(Ball)',font_size = 70,color = vs_blue).next_to(ball_tex,DOWN,aligned_edge=LEFT,buff = 3.0)
        self.play(Write(planet_tex))
        self.wait(1)

        temp_tex = Tex(r'$\circleddash$ Planet.atmosphere',font_size = 60,color = vs_purple).next_to(planet_tex,DOWN,aligned_edge=LEFT).shift(0.5*RIGHT)
        mass2_tex = Tex(r"$\circledcirc$ Planet.mass",font_size = 60,color = vs_purple).next_to(temp_tex,DOWN,aligned_edge = LEFT)
        radius2_tex = Tex(r"$\circledcirc$ Planet.radius",font_size = 60,color = vs_purple).next_to(mass2_tex,DOWN,aligned_edge=LEFT)
        self.play(Write(temp_tex))
        self.play(Write(mass2_tex),Write(radius2_tex))
        self.wait(1)

        Star_tex = Tex(r'Star(Ball)',font_size = 70,color = vs_blue).next_to(planet_tex,DOWN,aligned_edge=LEFT,buff = 3.0)

        tem3_tex = Tex(r'$\circleddash$ Star.temperature',font_size = 60,color = vs_purple).next_to(Star_tex,DOWN,aligned_edge=LEFT).shift(0.5*RIGHT)
        mass3_tex = Tex(r"$\circledcirc$ Star.mass",font_size = 60,color = vs_purple).next_to(tem3_tex,DOWN,aligned_edge = LEFT)
        radius3_tex = Tex(r"$\circledcirc$ Star.radius",font_size = 60,color = vs_purple).next_to(mass3_tex,DOWN,aligned_edge=LEFT)
        self.play(Write(Star_tex),Write(tem3_tex),Write(mass3_tex),Write(radius3_tex))
        self.wait(1)

        self.clear_scene(exclude=[bg_img])

class component_explain(BaseScene):
    def construct(self):
        #init scene
        self.camera.background_color=bp_background
        bg_img = ImageMobject(r"E:\D&DWork\Universal Assets\Graphics\herald_coloured.png",z_index = -1).set_opacity(0.05)
        self.add(bg_img)

        box_w = 5
        py_box = RoundedRectangle(color = vs_white,height = 2*box_w,width=(golden_ratio)*box_w,fill_color = vs_grey,fill_opacity = 1.0).shift(4*DOWN)
        but = button(ORIGIN+2*UP+box_w/2*LEFT,width = box_w,buff = 0.2)
        py_label = Tex("python",font_size = 50,color = vs_yellow).next_to(py_box,UP,buff = 0.1).shift(3*LEFT)
        self.play(Write(py_box),Write(py_label))
        self.wait(1)

        self.play(Write(but))
        self.wait(1)


        ball_tex = Tex(r'Button(Component)',font_size = 70,color = vs_blue).next_to(py_box.get_critical_point(LEFT+UP),DOWN+RIGHT,buff = 1.0)
        start_tex = Tex("$\circledcirc$ Button.start",font_size = 60,color = vs_purple).next_to(ball_tex,DOWN,aligned_edge = LEFT).shift(0.5*RIGHT)
        end_tex = Tex("$\circledcirc$Button.end",font_size = 60,color = vs_green).next_to(start_tex,DOWN,aligned_edge=LEFT)
        width_tex = Tex(r"$\circledcirc$ Button.comp\_width",font_size = 60,color = vs_orange).next_to(end_tex,DOWN,aligned_edge=LEFT)
        height_tex = Tex(r"$\circledcirc$ Button.comp\_height",font_size = 60,color = vs_gold).next_to(width_tex,DOWN,aligned_edge=LEFT)
        
        width_bar = DoubleArrow(but.get_critical_point(LEFT),but.get_critical_point(RIGHT),color = vs_orange,buff = 0.0).next_to(but,UP)
        height_bar = DoubleArrow(but.get_critical_point(UP),but.get_critical_point(DOWN),color = vs_gold,buff = 0.0).next_to(but,LEFT)
        self.play(Write(ball_tex))
        self.wait(1)
        
        self.play(but.start_dot.animate.scale(3))
        self.play(Write(start_tex),FadeToColor(but.start_dot,start_tex.color))
        self.wait(1)
        self.play(but.end_dot.animate.scale(3))
        self.play(Write(end_tex),FadeToColor(but.end_dot,end_tex.color))
        self.wait(1)
        self.play(Write(width_tex),Write(width_bar))
        self.play(Write(height_tex),Write(height_bar))
        self.wait(1)

        l1_tex = Tex(r"$\circleddash$ Button.line1",font_size = 60,color = HC_R).next_to(height_tex,DOWN,aligned_edge=LEFT)
        l2_tex = Tex(r"$\circleddash$ Button.line2",font_size = 60,color = GREEN).next_to(l1_tex,DOWN,aligned_edge=LEFT)
        l3_tex = Tex(r"$\circleddash$ Button.line3",font_size = 60,color = HC_B).next_to(l2_tex,DOWN,aligned_edge=LEFT)
        toggle_tex = Tex(r"$\circleddash$ Button.toggle()",font_size = 60,color = GREEN).next_to(l3_tex,DOWN,aligned_edge=LEFT)
        self.play(FadeToColor(but[2],color = HC_R),FadeToColor(but.end_dot,vs_white),FadeToColor(but.start_dot,vs_white),
                  FadeOut(width_bar,height_bar),FadeToColor(width_tex,vs_white),FadeToColor(height_tex,vs_white),
                FadeToColor(start_tex,vs_white),FadeToColor(end_tex,vs_white),
                Write(l1_tex))
        self.play(FadeToColor(but[3],GREEN),Write(l2_tex))
        self.play(FadeToColor(but[4],HC_B),Write(l3_tex))
        self.wait(1)
        
        self.play(Write(toggle_tex))
        self.wait(1)
        self.play(FadeToColor(toggle_tex,WHITE),run_time = 0.5)
        self.play(FadeToColor(toggle_tex,GREEN),run_time = 0.5)
        self.play(but.toggle())
        self.wait(1)
        self.play(FadeToColor(toggle_tex,WHITE),run_time = 0.5)
        self.play(FadeToColor(toggle_tex,GREEN),run_time = 0.5)
        self.play(but.toggle())
        self.wait(1)
        self.clear_scene(exclude=[bg_img])
        
class component_summary(BaseScene):
    def construct(self):
        #init scene
        self.camera.background_color=bp_background
        bg_img = ImageMobject(r"E:\D&DWork\Universal Assets\Graphics\herald_coloured.png",z_index = -1).set_opacity(0.05)
        self.add(bg_img)

        title = Tex("Components",font_size = 100).move_to(ORIGIN+8*UP+2*LEFT)
        but = button(title.get_critical_point(DOWN+LEFT)+3*DOWN)
        swi = switch(but.get_end()+RIGHT)
        cap = capacitor(but.get_critical_point(DOWN+LEFT)+3*DOWN,level =1)
        bat = battery(cap.get_end()+RIGHT,level = 1)
        cas = caster(bat.get_end()+RIGHT)
        scas = scc_caster(cas.get_end()+RIGHT)

        ind = inductor(cap.get_critical_point(DOWN+LEFT)+3*DOWN,level = 2)
        res = resistor(ind.get_end() + RIGHT,level = 2)

        ang = and_gate(ind.get_critical_point(DOWN+LEFT)+3*DOWN)
        nog = not_gate(ang.get_end() + RIGHT)

        components = [but,swi,cap,bat,cas,scas,ind,res,ang,nog,
        ]
        self.play(Write(title))
        for c in components:
            self.play(Write(c))
        self.wait(1)
        
        self.clear_scene(exclude=[bg_img])

        
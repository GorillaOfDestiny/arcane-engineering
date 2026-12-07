import numpy as np
from manim import *
from ArcaneEngineering import *

#settings for video
config.pixel_width = 1080
config.pixel_height = 1920

TEXT_COLOR = WHITE
HC_R = BS381.POST_OFFICE_RED
HC_G = BS381.OLIVE_GREEN
HC_B = BS381.STRONG_BLUE
HC_P = BS381.DARK_VIOLET




class example(Scene):
    def construct(self):
        #init scene
        self.camera.background_color="#072138"
        bg_img = ImageMobject(r"E:\D&DWork\Universal Assets\Graphics\herald_coloured.png",z_index = -1).set_opacity(0.05)
        self.add(bg_img)
        
        self.camera.background_opacity = 1.
        Text.set_default(color = TEXT_COLOR)
        Tex.set_default(color = TEXT_COLOR)
        MathTex.set_default(color = TEXT_COLOR)

        b = Battery(ORIGIN+4*LEFT,2,width = 0.6)
        r = Resistor(ORIGIN,2,width = 0.6,middle_lw=1.5).next_to(b,RIGHT,buff = 1)

        c1 = Conduit(b,r)

        g1 = AND(r.get_end()+RIGHT)
        ng1 = NOTe(ORIGIN+2*DOWN)
        pj1 = PreferredJunction(ng1.end_dot.get_center()+0.5*RIGHT,width = 3)
        not_to_pj = Conduit(ng1,pj1.input_dot)

        self.play(Write(ng1),Write(pj1),Write(not_to_pj))
        self.wait(1)
        ci = CantripSource(ORIGIN).next_to(b,2*UP)
        bu = Switch(ci.get_end()+RIGHT)
        con_ci_bu = Conduit(ci,bu)
        con_bu_and = Conduit(bu,g1.input_A)
        c2 = Conduit(r,g1.input_B)

        cast = Caster(g1.get_end()+RIGHT)
        con_and_cast = Conduit(g1,cast)
        end = ConnectorEnds([b,cast])
        self.play(Write(b),Write(r),
                  Write(cast),Write(c1),
                  Write(g1),Write(ci),Write(bu),
                  Write(con_ci_bu),
                  Write(con_bu_and),
                  Write(c2),
                  Write(end),
                  Write(con_and_cast))
        self.wait(1)

        
        g2 = ANDe(r.get_end()+RIGHT)
        con_bu_and2 = Conduit(bu,g2.input_A)
        c22 = Conduit(r,g2.input_B)

        con_and_cast2 = Conduit(g2,cast)
        end2 = ConnectorEnds([b,cast])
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
class AE_101(Scene):
    def construct(self):
        #init scene
        self.camera.background_color="#072138"
        bg_img = ImageMobject(r"E:\D&DWork\Universal Assets\Graphics\herald_coloured.png",z_index = -1).set_opacity(0.05)
        self.add(bg_img)
        
        self.camera.background_opacity = 1.
        Text.set_default(color = TEXT_COLOR)
        Tex.set_default(color = TEXT_COLOR)
        MathTex.set_default(color = TEXT_COLOR)

        # bi = battery(ORIGIN+4*LEFT,level=1)
        
        # but = button(bi.get_end() + 0.5*RIGHT,width=2,buff = 0.25)
        # casti = caster(but.get_end()+0.5*RIGHT)
        # casti_tex = Text("Magic Missile",font = "Dwarf ish",font_size=60).next_to(casti,DOWN)
        # w1 = connecting_conduit(bi,but)
        # w2 = connecting_conduit(but,casti)
        # w3 = connector_ends([bi,casti])


        # self.play(Write(bi))
        # self.play(Write(w1))
        # self.play(Write(but))
        # self.play(Write(w2))
        # self.play(Write(casti),Write(casti_tex))
        # self.play(Write(w3))
        # self.wait(1)
        b = battery(ORIGIN+4*LEFT,2,width = 0.6)
        r = resistor(ORIGIN,4,width = 0.6,middle_lw=1.5).next_to(b,RIGHT,buff = 1)

        c1 = connecting_conduit(b,r)

        g1 = and_gate(r.get_end()+RIGHT)

        ci = cantrip_source(ORIGIN).next_to(b,2*UP)
        bu = button(ci.get_end()+RIGHT)
        con_ci_bu = connecting_conduit(ci,bu)
        con_bu_and = connecting_conduit(bu,g1.input_A)
        c2 = connecting_conduit(r,g1.input_B)

        cast = caster(g1.get_end()+RIGHT)
        cast_tex = Text("Heat Metal",font="dwarf ish",font_size = 60).next_to(cast,DOWN)
        con_and_cast = connecting_conduit(g1,cast)
        end = connector_ends([b,cast])
        #self.play(FadeOut(bi,but,casti,w1,w2,w3,casti_tex))
        self.play(Write(b),Write(r),
                    Write(cast),Write(c1),Write(cast_tex),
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
        
        title = Text("Arcane Engineering 101",font_size = 78,font = "Times New Roman").move_to(ORIGIN+9*UP)
        title_e = Text("Arcane Engineering 101",font = 'Elf-ish',font_size = 78/2).next_to(title,DOWN,aligned_edge=LEFT)
        title_slash = Text("/",font_size = 78/2).next_to(title_e)
        title_d = Text("Arcane Eninerring one oh one",font='dwarf ish',font_size = 78/2).next_to(title_slash)

        self.play(Write(title),run_time = 3)
        subtitle = VGroup(title_e,title_slash,title_d)
        self.play(Write(subtitle),run_time = 1)
        self.wait(1)
        


        self.play(ReplacementTransform(g1,g2),
                            ReplacementTransform(con_bu_and,con_bu_and2),
                            ReplacementTransform(c2,c22),
                            ReplacementTransform(end,end2),
                            ReplacementTransform(con_and_cast,con_and_cast2))
        self.wait(1)

        self.play(FadeOut(b,r,end2,con_and_cast2,g2,c22,
                                  con_bu_and2,
                                  c1,cast_tex,ci,bu,cast,
                                  con_ci_bu,title,title_e,title_d,title_slash))
        self.wait(1)

        electron_example = Dot(ORIGIN+0.25*LEFT)
        electron_label = MathTex("e^{-}").next_to(electron_example,UP)
        electron_label.add_updater(lambda mobj:mobj.next_to(electron_example,UP))
        electron_full = Tex("Electron").move_to(ORIGIN+2*LEFT+2*DOWN)
        electron_arrow = Arrow(electron_full,electron_example)
        self.play(Write(electron_example),Write(electron_label))
        self.play(Write(electron_full),Write(electron_arrow))
        self.wait(1)

        electron2_example = Dot(ORIGIN+0.25*RIGHT)
        electron2_label = MathTex("e^{-}").next_to(electron_example,UP)
        electron2_label.add_updater(lambda mobj:mobj.next_to(electron2_example,UP))

        self.play(Unwrite(electron_full),Unwrite(electron_arrow),
                  Write(electron2_example),Write(electron2_label))
        self.wait(1)
        coulombs_law = MathTex(r'F = k\frac{|q_1 q_2|}{r^2}')
        r_indicator = DoubleArrow(electron_example,electron2_example)
        r_indicator.add_updater(lambda mobj: mobj.become(
            DoubleArrow(electron_example,electron2_example)
        ))
        r_tex = MathTex(r'r').next_to(r_indicator,DOWN)
        
        self.play(Write(coulombs_law.next_to(r_indicator,UP,buff = 2)),Write(r_indicator),Write(r_tex))
        self.wait(1)
        self.play(electron_example.animate.shift(LEFT),electron2_example.animate.shift(RIGHT))
        self.wait(1)
        r_indicator.clear_updaters()
        self.play(FadeOut(coulombs_law,r_indicator,r_tex))
        self.wait(1)

        bline_1 = Line(ORIGIN+3*LEFT+2*DOWN,ORIGIN+3*LEFT+2*UP)
        bline_2 = Line(ORIGIN+1*DOWN,ORIGIN+1*UP).next_to(bline_1)
        negative_indicator = MathTex("-").next_to(bline_2,UP+RIGHT)
        positive_indicator = MathTex("+").next_to(bline_1,UP+LEFT)
        circuit_battery = VGroup(bline_1,bline_2,negative_indicator,positive_indicator)
        self.play(Write(circuit_battery))
        self.wait(1)

        self.play(electron_example.animate.shift(4*RIGHT),electron2_example.animate.shift(4*RIGHT))
        electron_label.clear_updaters()
        electron2_label.clear_updaters()
        self.play(FadeOut(electron_example,electron2_example,electron_label,electron2_label,
                          circuit_battery))

        tom_speculation = Tex("Magic = Energy in Magic Field")
        self.play(Write(tom_speculation))
        self.wait(1)

        scc_example = Dot(ORIGIN+0.25*LEFT)
        scc_label = Tex("s").next_to(scc_example,UP)
        scc_label.add_updater(lambda mobj:mobj.next_to(scc_example,UP))
        scc_full = Tex("Spell Charge Carrier").move_to(ORIGIN+2*LEFT+2*DOWN)
        scc_arrow = Arrow(scc_full.get_center(),scc_example)
        self.play(FadeOut(tom_speculation))
        self.play(Write(scc_example),Write(scc_label))
        self.play(Write(scc_full),Write(scc_arrow))
        self.wait(1)
        self.play(FadeOut(scc_full,scc_arrow),scc_example.animate.shift(2*LEFT))
        times_n = MathTex(r"\times N  = ").next_to(scc_example)
        spell_slot = Tex("1 Spell Slot $(N >> 0)$").next_to(times_n)
        self.play(Write(times_n),Write(spell_slot))
        self.wait(1)

        cond_line = Line(3*LEFT,3*RIGHT)
        cond_start = Dot(cond_line.get_critical_point(LEFT))
        cond_end = Dot(cond_line.get_critical_point(RIGHT))

        cond_label = Tex("Conduit/Wire").next_to(cond_line,UP)
        cond_desc = Tex("Carries Spell Charge Carriers").next_to(cond_line,DOWN,buff= 1)
        conduit = VGroup(cond_line,cond_start,cond_end,cond_label,cond_desc)
        scc_label.clear_updaters()
        scc_writing = VGroup(scc_example,scc_label,times_n,spell_slot)          
        self.play(ReplacementTransform(scc_writing,conduit))
        self.wait(1)

        self.play(conduit.animate.scale(0.75))
        self.play(conduit.animate.move_to(ORIGIN+7*UP+4*LEFT))
        self.wait(1)

        cap = capacitor(ORIGIN+LEFT,level = 2,width = 2)
        cap_title = Tex("Capacitor").next_to(cap,UP)
        cap_desc = Tex("Holds one spell slot").next_to(cap,DOWN,buff = 1)

        self.play(Write(cap))
        self.play(Write(cap_title))
        self.play(Write(cap_desc))
        self.wait(1)
        numberal_around = SurroundingRectangle(cap[-3])
        numeral_tex = Tex(r"Level Indicator \\(non essential)",
                          color = numberal_around.color,font_size = 50).next_to(numberal_around,RIGHT,buff = 1.5)
        self.play(Write(numberal_around),Write(numeral_tex))
        self.wait(1)
        capg = VGroup(cap,cap_title,cap_desc)
        self.play(FadeOut(numberal_around,numeral_tex),capg.animate.scale(0.75))
        self.play(capg.animate.next_to(conduit,RIGHT))
        self.wait(1)

        bat = battery(ORIGIN+LEFT,level=2,width=2)
        bat_title = Tex("Battery").next_to(bat,UP)
        bat_desc = Tex("Combined Spell Slots").next_to(bat,DOWN,buff = 1)
        batg = VGroup(bat,bat_title,bat_desc)
        self.play(Write(batg))
        self.wait(1)

        self.play(batg.animate.scale(0.75))
        self.play(batg.animate.next_to(capg))
        self.wait(1)

        cas = caster(ORIGIN+LEFT,width = 2)
        cas_title = Tex("Caster").next_to(cas,UP)
        spell_name = Text("Spell Name",font_size = 75,font = "dwarf ish").next_to(cas,DOWN)
        cas_dex = Tex("Casts set spell").next_to(spell_name,DOWN,buff=2)
        casg = VGroup(cas,cas_title,spell_name,cas_dex)
        self.play(Write(casg))
        self.wait(1)

        sn_box = SurroundingRectangle(spell_name)
        sn_desc = Tex(r"Spell Name",color = sn_box.color).next_to(sn_box)
        self.play(Write(sn_box),Write(sn_desc))
        self.wait(1)

        self.play(FadeOut(sn_box,sn_desc,casg,batg,capg,conduit))

        bi = battery(ORIGIN+4*LEFT,level=1)
        
        but = button(bi.get_end() + 0.5*RIGHT,width=2,buff = 0.25)
        casti = caster(but.get_end()+0.5*RIGHT)
        casti_tex = Text("Magic Missile",font = "Dwarf ish",font_size=60).next_to(casti,DOWN)
        w1 = connecting_conduit(bi,but)
        w2 = connecting_conduit(but,casti)
        w3 = connector_ends([bi,casti])

        
        self.play(Write(bi))
        self.play(Write(w1))
        self.play(Write(w2))
        self.play(Write(casti),Write(casti_tex))
        self.play(Write(w3))
        self.play(FadeToColor(w3,YELLOW))
        self.wait(1)
        self.play(FadeToColor(w3,WHITE))
        self.wait(1)
        but.set_color(YELLOW)
        self.play(Write(but))
        self.wait(1)
        self.play(FadeToColor(but,WHITE))
        self.wait(1)
        mm_wand = VGroup(bi,but,casti,casti_tex,w1,w2,w3)
        mm_highlight = SurroundingRectangle(mm_wand)
        mm_title = Tex("Magic Missile Wand").next_to(mm_highlight,UP)
        mm_titlee = Text("Magic Missile Wand",font_size = 40,font = "Elf-ish").next_to(mm_highlight,DOWN,aligned_edge = LEFT)
        mm_titled = Text("Magic Missile Wand",font_size = 50,font = "dwarf ish").next_to(mm_highlight,DOWN,aligned_edge = RIGHT)
        mm_highlight_g = VGroup(mm_highlight,mm_title,mm_titlee,mm_titled)
        self.play(Write(mm_highlight_g))
        self.wait(1)
        self.play(FadeOut(mm_highlight_g))
        self.play(FadeOut(mm_wand))
        self.wait(1)

class AE_101_AND(Scene):
    def construct(self):
            #init scene
            self.camera.background_color="#072138"
            bg_img = ImageMobject(r"E:\D&DWork\Universal Assets\Graphics\herald_coloured.png",z_index = -1).set_opacity(0.05)
            self.add(bg_img)
            
            self.camera.background_opacity = 1.
            Text.set_default(color = TEXT_COLOR)
            Tex.set_default(color = TEXT_COLOR)
            MathTex.set_default(color = TEXT_COLOR)

            # make the scary orb
            

            bat = Battery(ORIGIN+5.5*LEFT,3,width = 0.5)
            int_detector = Detector(bat.get_start() + 3*UP,label = r"Intelligence\\Detector",width=0.6)

            and_g = AND(bat.get_end() + 1*RIGHT)
            int_to_and = Conduit(int_detector,and_g.input_A)
            bat_to_and = Conduit(bat,and_g.input_B)

            ind = Inductor(and_g.get_end() + 1*RIGHT,3)
            cas = Caster(ind.get_end() + RIGHT,width = 0.7)
            cas_lab = Tex("Fear").next_to(cas,UP)

            and_to_ind = Conduit(and_g,ind)
            ind_to_cas = Conduit(ind,cas)

            ends = ConnectorEnds([bat,cas])

            self.play(Write(bat))
            self.play(Write(bat_to_and))
            self.play(Write(and_g))
            self.play(Write(int_detector))
            self.play(Write(int_to_and))
            self.play(Write(and_to_ind))
            self.play(Write(ind))
            self.play(Write(ind_to_cas))
            self.play(Write(cas),Write(cas_lab))
            self.play(Write(ends))
            circuit = VGroup(bat,and_g,int_detector,ind,cas,ends,and_to_ind,ind_to_cas,int_to_and,bat_to_and,cas_lab)
            title = Tex("The Scary Orb",font_size = 100).next_to(circuit,UP)
            self.play(Write(title))
            self.wait(1)
            self.play(FadeOut(*[c for c in circuit if c is not and_g]),
                      FadeOut(title))
            self.play(and_g.animate.scale(2))
            self.play(and_g.animate.shift(2*UP+2*RIGHT))
            self.wait(1)

            A_lab = Tex("A").next_to(and_g.input_A,LEFT)
            B_lab = Tex("B").next_to(and_g.input_B,LEFT)
            self.play(Write(A_lab))
            self.play(Write(B_lab))
            self.wait(1)
            AND_table = Table(
                    [
                    ["0","0","0"],
                    ["0","1","0"],
                    ["1","0","0"],
                    ["1","1","1"]
                    ],
                    col_labels = [Text("A", color = WHITE), Text("B", color = WHITE), Text("O", color = WHITE)],
                    include_outer_lines = False,
                ).next_to(and_g,DOWN).shift(DOWN)

            electric_lab = Tex("Electric").next_to(AND_table,UP)

            AND_table_arcane =Table(
                    [
                    ["-","-","-"],
                    ["-","B","-"],
                    ["0","-","-"],
                    ["0","B","B"]
                    ],
                    col_labels = [Text("A", color = WHITE), Text("B", color = WHITE), Text("O", color = WHITE)],
                    include_outer_lines = False,
                ).move_to(AND_table)

            arcane_lab = Tex("Arcane").next_to(AND_table_arcane,UP)
            self.play(Create(AND_table),Write(electric_lab), run_time = 1)
            self.wait(1)
            inner_and_con = Conduit(and_g.input_B,and_g.end_dot)
            inner_exhaust = CantripExhaust(and_g.input_A.get_center(),width=0.5)
            self.play(ReplacementTransform(AND_table,AND_table_arcane), 
                      ReplacementTransform(electric_lab,arcane_lab),
                      Write(inner_and_con),
                      Write(inner_exhaust),run_time = 1)
            self.wait(1)

            self.play(FadeOut(and_g,inner_and_con,inner_exhaust,arcane_lab,A_lab,B_lab))

            ande = ANDe(ORIGIN,width = 6).next_to(arcane_lab,UP)

            ande_arrow = Arrow(ande[2].get_start(),ande[2].get_end(),color = HC_R)
            A_lab.next_to(ande.input_A,LEFT)
            B_lab.next_to(ande.input_B,LEFT)
            self.play(Write(ande),Write(A_lab),Write(B_lab))

            
            self.wait(1)
            self.play(Write(ande_arrow),run_time = 1)
            self.wait(1)
            self.play(Write(ande_arrow),run_time = 1)
            self.wait(1)
            self.play(Write(ande_arrow),run_time = 1)
            self.wait(1)

            self.play(FadeOut(ande,ande_arrow,A_lab,B_lab,AND_table_arcane))
            self.wait(1)
            pat_tex = Tex(r"Support me on Patreon! \\(if you like/are able to)").move_to(ORIGIN+8*UP)
            GoldenRuleTitle = Tex("The Golden Rule",font_size = 100).next_to(pat_tex,DOWN,buff = 3)
            GoldenRule = Tex(r"``Unstable circuitry should only ever \\ be tested outdoors or in  \\ the alchemy department.''").next_to(GoldenRuleTitle,DOWN)
            self.play(Write(pat_tex))
            self.wait(1)
            self.play(Write(GoldenRuleTitle))
            self.play(Write(GoldenRule))
            self.wait(1)
            self.play(FadeOut(GoldenRule,GoldenRuleTitle))

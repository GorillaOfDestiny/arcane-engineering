import numpy as np
from manim import *
from functools import partial

#settings for video
config.pixel_width = 1080
config.pixel_height = 1920

TEXT_COLOR = WHITE
HC_R = BS381.POST_OFFICE_RED
HC_G = BS381.OLIVE_GREEN
HC_B = BS381.STRONG_BLUE
HC_P = BS381.DARK_VIOLET

golden_ratio = (1+np.sqrt(5))/2
numeral_dict = {"0":"0",
                "1":"I",
                "2":"II",
                "3":"III",
                "4":"IV",
                "5":"V",
                "6":"VI",
                "7":"VII",
                "8":"VIII",
                "9":"IX"}

class component(VGroup):
    def __init__(self,start,width = 1,color = WHITE,**kwargs):
        super().__init__(**kwargs)
        
        self.start = start
        self.end = start + width*RIGHT
        self.comp_height = width*golden_ratio #can't just be height or width bc that
        self.comp_width = width #           messes with default manim params
        self.color = color

    def get_start(self):
        self.start = self.start_dot.get_center()
        return(self.start)
    def get_end(self):
        self.end = self.end_dot.get_center()
        return(self.end)


class capacitor(component):
    def __init__(self,start,level,width = 1,color = WHITE, **kwargs):
        super().__init__(start,width,color,**kwargs)
        self.comp_height = golden_ratio*width
        rect = Rectangle(color=self.color,height = self.comp_height,width = self.comp_width,z_index = 1,fill_opacity = 0.2).move_to(start,aligned_edge=LEFT)
        self.add(rect)
        numeral = Tex(numeral_dict[str(level)],color = self.color).next_to(rect,UP)
        self.add(numeral)
        
        self.start_dot = Dot(self.start,color = self.color)
        self.end_dot = Dot(self.end,color = self.color)
        self.add(self.start_dot)
        self.add(self.end_dot)

class battery(component):
    def __init__(self,start,level,width = 1,color = WHITE,n_capacitors = 3, **kwargs):
        super().__init__(start,width,color,**kwargs)
        self.comp_height = golden_ratio*width
        rect_start = start
        for n in range(n_capacitors):
            rect = Rectangle(color=self.color,height = self.comp_height,
                             width = self.comp_width,z_index = 1,
                             fill_opacity = 0.2).move_to(rect_start,aligned_edge=LEFT)
            rect_start = rect.get_critical_point(RIGHT)
            self.add(rect)
        self.end = start + n_capacitors*width*RIGHT
        
        numeral = Tex(numeral_dict[str(level)],color = self.color).next_to(self,UP)
        self.add(numeral)

        self.start_dot = Dot(self.start,color = self.color)
        self.end_dot = Dot(self.end,color = self.color)
        self.add(self.start_dot)
        self.add(self.end_dot)

class caster(component):
    def __init__(self,start,width = 1,color = WHITE,vertical = False, **kwargs):
        super().__init__(start,width,color,**kwargs)
        self.comp_height = golden_ratio*width
        rhombus = Polygon(
            [0, self.comp_height/2, 0],   
            [self.comp_width/2, 0, 0],   
            [0, -self.comp_height/2, 0],  
            [-self.comp_width/2, 0, 0],  
            color=self.color,
            fill_opacity=0.2
        ).move_to(start,aligned_edge=LEFT)
        self.add(rhombus)
        if vertical:
            self.start = rhombus.get_critical_point(UP)
            self.end = rhombus.get_critical_point(DOWN)
        else:
            self.start = rhombus.get_critical_point(LEFT)
            self.end = rhombus.get_critical_point(RIGHT)

        self.start_dot = Dot(self.start,color = self.color)
        self.end_dot = Dot(self.end,color = self.color)
        self.add(self.start_dot)
        self.add(self.end_dot)


class scc_caster(component):
    def __init__(self,start,width = 1,color = WHITE,vertical = False, **kwargs):
        super().__init__(start,width,color,**kwargs)
        self.comp_height = golden_ratio*width
        rhombus = Polygon(
            [0, self.comp_height/2, 0],   
            [self.comp_width/2, 0, 0],   
            [0, -self.comp_height/2, 0],  
            [-self.comp_width/2, 0, 0],  
            color=self.color,
            fill_opacity=0.2
        ).move_to(start,aligned_edge=LEFT)
        self.add(rhombus)
        if vertical:
            self.start = rhombus.get_critical_point(UP)
            self.end = rhombus.get_critical_point(DOWN)
        else:
            self.start = rhombus.get_critical_point(LEFT)
            self.end = rhombus.get_critical_point(RIGHT)

        line1 = Line(self.start+DOWN*self.comp_height/2,self.start+UP*self.comp_height/2)
        line2 = Line(self.end+DOWN*self.comp_height/2,self.end+UP*self.comp_height/2)
        self.add(line1,line2)
        self.start_dot = Dot(self.start,color = self.color)
        self.end_dot = Dot(self.end,color = self.color)
        self.add(self.start_dot)
        self.add(self.end_dot)

class connecting_conduit(component):
    def __init__(self,comp1:component,comp2:component,start=ORIGIN,width = 1,color = WHITE, **kwargs):
        #going to be overriding most of this honestly
        super().__init__(start,width,color,**kwargs)
        if isinstance(comp1,Dot):
            self.start = comp1.get_center()
        elif isinstance(comp1,component):
            self.start = comp1.get_end()

        if isinstance(comp2,Dot):
            self.end = comp2.get_center()
        elif isinstance(comp2,component):
            self.end = comp2.get_start()
        

        #horizontal line
        if self.start[1] == self.end[1]:
            
            l = Line(self.start,self.end,color = self.color)
            self.add(l)
        #bent conduit line
        else:
            self.midpoint = (self.start + self.end)/2

            l1 = Line(self.start,(self.midpoint[0],self.start[1],self.start[2]),color = self.color)
            l2 = Line((self.midpoint[0],self.start[1],self.start[2]),
                      (self.midpoint[0],self.end[1],self.end[2]),color = self.color)
            l3 = Line((self.midpoint[0],self.end[1],self.end[2]),
                      self.end,color = self.color)
            self.add(l1,l2,l3)



class preferred_junction(component):
    def __init__(self,start=ORIGIN,width = 1,color = WHITE, output_B_f = 0.5,flip = False, **kwargs):
        #going to be overriding most of this honestly
        super().__init__(start,width,color,**kwargs)
        self.input_dot = Dot(self.start,color = self.color)
        self.output_A = Dot(self.start+self.comp_width*RIGHT,color = self.color)

        arrow_length_f = 0.45
        arrow_tip_length = 1
        
        if flip:
            self.output_B = Dot(self.start+RIGHT*self.comp_width/2+UP*self.comp_height*output_B_f)
            arrow = Arrow(ORIGIN,ORIGIN+arrow_length_f*self.comp_width*RIGHT)
        else:
            self.output_B = Dot(self.start+RIGHT*self.comp_width/2+DOWN*self.comp_height*output_B_f)
            arrow = Arrow(ORIGIN,ORIGIN+arrow_length_f*self.comp_width*RIGHT)

        lia = Line(self.input_dot,self.output_A)
        lib = Line(self.input_dot.get_center()+RIGHT*self.comp_width/2,self.output_B)
        arrow.next_to(lia,UP)
        self.add(self.input_dot,self.output_A,self.output_B,arrow,lia,lib)


class resistor(component):
    def __init__(self,start,level,width = 1,color = WHITE,middle_lw = 1, **kwargs):
        super().__init__(start,width,color,**kwargs)

        left_line = Line(self.start - self.comp_height*UP/2,self.start+self.comp_height*UP/2,color = self.color)
        right_line = Line(self.end - self.comp_height*UP/2,self.end + self.comp_height*UP/2,color = self.color)
        res_line = Line(self.start - self.comp_height*UP/2,
                        self.end + self.comp_height*UP/2,color = self.color).set_stroke(width = middle_lw)
        self.start_dot = Dot(self.start,color = self.color)
        self.end_dot = Dot(self.end,color = self.color)
        

        self.add(left_line,right_line,res_line,self.start_dot,self.end_dot)
        numeral = Tex(numeral_dict[str(level)],color = self.color).next_to(self,UP)
        self.add(numeral)

class connector_ends(component):
    def __init__(self,comp_list:list[component],start=ORIGIN,width = 1,color = WHITE,buff = 1,connector_r = 0.1, **kwargs):
        super().__init__(start,width,color,**kwargs)
        self.start = comp_list[0].get_start()
        self.end = comp_list[-1].get_end()

        #output
        c1 = Circle(connector_r,color = self.color).move_to(self.end + RIGHT*buff)
        

        #back to input
        c2 = Circle(connector_r,color = self.color).move_to(self.start + LEFT*buff)

        l2 = Line(self.start,c2,color = self.color)
        l1 = Line(c1,self.end,color = self.color)
        self.add(c1,c2,l1,l2)


class inductor(component):
    def __init__(self,start,level,width = 2,color = WHITE,middle_lw = 1, **kwargs):
        #sorry, the code for this one getrs a bit scrappy
        super().__init__(start,width,color,**kwargs)
        self.comp_height = self.comp_width
        self.comp_width = golden_ratio*self.comp_height
        self.end = self.start + self.comp_width*RIGHT
        max_turns = 3 #sqrt(9)
        spiral_f = 0.6
        inductor_r = (self.comp_width*spiral_f)/2
        lead_length = ((1-spiral_f)*self.comp_width)/2
        turns = np.sqrt(level)
        total_segments = turns * 4
        full_segments = int(np.floor(total_segments))
        remainder = total_segments - full_segments

        outer_side = inductor_r * np.sqrt(2)
        step = (outer_side * 0.85) / (2 * max_turns)
        step_dirs = [
                    normalize(UP + RIGHT),  # Top-right edge
                    normalize(DOWN + RIGHT),  # Bottom-right edge
                    normalize(DOWN + LEFT),  # Bottom-left edge
                    normalize(UP + LEFT),  # Top-left edge
                ]
        spiral_start = start + lead_length*RIGHT
        spiral_points = [spiral_start.copy()]
        current_pos = spiral_start.copy()

        total_segments = turns * 4
        full_segments = int(np.floor(total_segments))
        remainder = total_segments - full_segments

        def get_inward_length(i):
            shrink_factor = (i + 1) // 2
            return max(0.0, outer_side - shrink_factor * step)

        #for every segment, get its length, step in the directions, and 
        # add the points
        for i in range(full_segments):
            length = get_inward_length(i)
            current_pos = current_pos + step_dirs[i % 4] * length
            spiral_points.append(current_pos.copy())
        #add in the last bit unless it's super small
        if remainder > 1e-3:
            length = get_inward_length(full_segments) * remainder
            current_pos = current_pos + step_dirs[full_segments % 4] * length
            spiral_points.append(current_pos.copy())
        spiral = VMobject(stroke_color = self.color)
        spiral.set_points_as_corners(spiral_points)

        in_line = Line(start,spiral_start,color = self.color)
        self.start_dot = Dot(start,color = self.color)

        inside_dot = Dot(current_pos,color = self.color)
        self.end_dot = Dot(self.end,color = self.color)
        in_to_out_dot = Dot(self.end-0.9*lead_length*RIGHT,color = self.color)
        out_line = Line(in_to_out_dot,self.end_dot,color = self.color)
        
        self.add(in_line,self.start_dot,inside_dot,self.end_dot,in_to_out_dot,out_line,
                 spiral)
        numeral = Tex(numeral_dict[str(level)],color = self.color).next_to(self,UP)
        self.add(numeral)

class cantrip_source(component):
    def __init__(self,end,width = 1,color = WHITE, **kwargs):
        super().__init__(end,width,color,**kwargs)
        self.end_dot = Dot(self.end,color = self.color)

        up_source = self.end+self.comp_width*LEFT+UP*self.comp_height/2
        down_source = self.end+self.comp_width*LEFT+DOWN*self.comp_height/2
        l1 = Line(up_source,self.end_dot,color = self.color)
        l2 = Line(down_source,self.end_dot,color = self.color)
        self.add(self.end_dot,l1,l2)

class cantrip_exhaust(component):
    def __init__(self,start,width = 1,color = WHITE, **kwargs):
        super().__init__(start,width,color,**kwargs)
        self.start_dot = Dot(self.start,color = self.color)

        up_source = self.start+self.comp_width*RIGHT+UP*self.comp_height/2
        down_source = self.start+self.comp_width*RIGHT+DOWN*self.comp_height/2
        l1 = Line(up_source,self.start_dot,color = self.color)
        l2 = Line(down_source,self.start_dot,color = self.color)
        self.add(self.start_dot,l1,l2)

#source of logic_gate shapes: https://github.com/danielctwu/Manim-animation/blob/main/LogicGates.py
class and_gate(component):
    def __init__(self,start,width = 1,color = WHITE, **kwargs):
        super().__init__(start,width,color,**kwargs)
        and_uphor  = Line(start = [0,self.comp_height/2,0], end = [-self.comp_width/2,self.comp_height/2,0],color = self.color)
        and_lowhor = Line(start = [0,-self.comp_height/2,0], end = [-self.comp_width/2,-self.comp_height/2, 0],color = self.color)
        and_ver    = Line(start = [-self.comp_width/2,self.comp_height/2,0], end = [-self.comp_width/2,-self.comp_height/2,0],color = self.color)
        and_arc    = Arc(radius = self.comp_height/2, start_angle = -PI/2 , angle = PI,color = self.color)
        AND_gate = VGroup(and_uphor, and_lowhor, and_ver, and_arc).move_to(self.start,aligned_edge = LEFT)

        self.input_A = Dot(self.start+UP*self.comp_height/4,color = self.color)
        self.input_B = Dot(self.start+DOWN*self.comp_height/4,color = self.color)
        self.end_dot = Dot(and_arc.get_critical_point(RIGHT),color = self.color)
        self.add(AND_gate,self.input_A,self.input_B,self.end_dot)

class not_gate(component):
    def __init__(self,start,width = 1,color = WHITE, **kwargs):
        super().__init__(start,width,color,**kwargs)
        not_tri = Polygon([width - np.sqrt(3*width),width,0],[width - np.sqrt(3*width),-width,0],[1,0,0], color = self.color)
        not_cir = Circle(radius = width/10, color = self.color).move_to(not_tri.get_critical_point(RIGHT),aligned_edge=LEFT)
        #not_text = Text("NOT").shift(DOWN*2)
        NOT_gate = VGroup(not_tri, not_cir).move_to(self.start,aligned_edge=LEFT)
        
        self.input_A = Dot(self.start,color = self.color)
        #self.input_B = Dot(self.start+DOWN*self.comp_height/4,color = self.color)
        self.end_dot = Dot(NOT_gate.get_critical_point(RIGHT),color = self.color).move_to(not_cir.get_critical_point(RIGHT),aligned_edge = LEFT)
        self.add(NOT_gate,self.input_A,self.end_dot)

class and_gate_engraved(component):
    def __init__(self,start,width = 2,color = WHITE, **kwargs):
        super().__init__(start,width,color,**kwargs)
        self.comp_height = (1/golden_ratio)*self.comp_width
        self.input_A = Dot(self.start+UP*self.comp_height,color = self.color)
        self.input_B = Dot(self.start,color = self.color)
        self.end_dot = Dot(self.start + self.comp_width*RIGHT)
        scc_c = scc_caster(self.start + RIGHT*self.comp_width/2,color = self.color,width = self.comp_width/3)
        cb = connecting_conduit(self.input_B,scc_c,color = self.color)
        co = connecting_conduit(scc_c,self.end_dot,color = self.color)
        scc_c_top_input = Dot(scc_c.get_critical_point(UP))
        ca1 = Line(self.input_A,(scc_c_top_input.get_center()[0],self.input_A.get_center()[1],0),color = self.color)
        ca2 = Line(ca1.get_critical_point(RIGHT),scc_c_top_input,color = self.color)
        ca_a_input = Dot(ca2.get_critical_point(DOWN),color = self.color)
        self.add(self.input_A,self.input_B,scc_c,cb,ca1,ca2,co,
                 ca_a_input,self.end_dot)

class not_gate_engraved(component):
    def __init__(self,start,width = 2,color = WHITE, **kwargs):
        super().__init__(start,width,color,**kwargs)
        

        input_can_f = 0.3
        pj_f = 0.4
        cast_f = 0.3
        output_can_f = 0.3
        output_wire_f = 0.1
        self.input_A = Dot(self.start,color = self.color)
        
        cantrip_in = cantrip_source(self.input_A.get_center()+self.comp_height*DOWN/3-input_can_f*self.comp_width,
                                    width = input_can_f*self.comp_width,
                                    color = self.color)
        pj = preferred_junction(cantrip_in.end_dot.get_center(),width = pj_f*self.comp_width,color = self.color,
                                output_B_f=1.0)

        cast = scc_caster(pj.output_A.get_center(),width=self.comp_width*cast_f,
                                  color = self.color)
        c_a_to_cast_1 = Line(self.input_A,
                             (cast.get_critical_point(UP)[0],self.input_A.get_center()[1],0))
        c_a_to_cast_2 = Line((cast.get_critical_point(UP)[0],self.input_A.get_center()[1],0),
                             cast.get_critical_point(UP))
        c_a_to_cast = VGroup(c_a_to_cast_1,c_a_to_cast_2)

        cantrip_out = cantrip_exhaust(cast.get_end()+output_wire_f*self.comp_width*RIGHT,
                                      width = output_can_f*self.comp_width,
                                      color = self.color)
        self.end_dot = Dot(((cast.get_end()+output_wire_f*self.comp_width*RIGHT)[0],
                           pj.output_B.get_center()[1],0),
                           color = self.color)
        c_out_line = Line(cast.get_end(),cantrip_out.get_start(),color = self.color)
        out_line = Line(pj.output_B,self.end_dot)
        #
        self.add(self.input_A,cantrip_in,pj,cantrip_out,cast,c_a_to_cast,self.end_dot,out_line,c_out_line)


class button(component):
    def __init__(self,start,width = 1,color = WHITE, buff = 0.5,**kwargs):
        super().__init__(start,width,color,**kwargs)
        self.start_dot = Dot(self.start,color = self.color)
        self.end_dot = Dot(self.start + self.comp_width*RIGHT,color = self.color)
        self.buff = buff
        break_one = 0.2*self.start + 0.8*self.end
        break_two = 0.2*self.end + 0.8*self.start

        self.l1 = Line(self.start_dot,break_two)
        self.l2 = Line(break_two+buff*self.comp_width*UP,break_one+buff*self.comp_width*UP,color = self.color)
        self.l3 = Line(break_one,self.end_dot,color = self.color)
        self.add(self.start_dot,self.end_dot,self.l1,self.l2,self.l3)
    def toggle(self):
        if self.l2.get_center()[1] == self.l1.get_center()[1]:
            anim = self.l2.animate.shift(self.buff*self.comp_width*UP)
        else:
            anim = self.l2.animate.shift(self.buff*self.comp_width*DOWN)
        return(anim)

class switch(component):
    def __init__(self,start,width = 1,color = WHITE, buff = 0.5,**kwargs):
            super().__init__(start,width,color,**kwargs)
            self.start_dot = Dot(self.start,color = self.color)
            self.end_dot = Dot(self.start + self.comp_width*RIGHT,color = self.color)
            self.buff = buff
            break_one = 0.2*self.start + 0.8*self.end
            break_two = 0.2*self.end + 0.8*self.start
            self.y_switch = ValueTracker(buff)
            self.l1 = Line(self.start_dot,break_two)
            self.l2 = Line(break_two,
                           break_one+self.y_switch.get_value()*self.comp_width*UP,
                           color = self.color)
            self.l2.add_updater(lambda mobj: mobj.become(
                Line(break_two,
                    break_one+self.y_switch.get_value()*self.comp_width*UP,
                    color = self.color)
            ))
            self.l3 = Line(break_one,self.end_dot,color = self.color)
            self.add(self.start_dot,self.end_dot,self.l1,self.l2,self.l3)
    def toggle(self):
        if self.l2.get_center()[1] == self.l1.get_center()[1]:
            #down
            
            anim = self.y_switch.animate.set_value(self.buff)
        else:
            #up
            anim = self.y_switch.animate.set_value(0)
        
        return(anim)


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

        b = battery(ORIGIN+4*LEFT,2,width = 0.6)
        r = resistor(ORIGIN,2,width = 0.6,middle_lw=1.5).next_to(b,RIGHT,buff = 1)

        c1 = connecting_conduit(b,r)

        g1 = and_gate(r.get_end()+RIGHT)
        ng1 = not_gate_engraved(ORIGIN+2*DOWN)
        pj1 = preferred_junction(ng1.end_dot.get_center()+0.5*RIGHT,width = 3)
        not_to_pj = connecting_conduit(ng1,pj1.input_dot)

        self.play(Write(ng1),Write(pj1),Write(not_to_pj))
        self.wait(1)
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

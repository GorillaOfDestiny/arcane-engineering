from manim import *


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

class Component(VGroup):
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


class Capacitor(Component):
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

class Battery(Component):
    def __init__(self,start,level,width = 1,color = WHITE,n_Capacitors = 3, **kwargs):
        super().__init__(start,width,color,**kwargs)
        self.comp_height = golden_ratio*width
        rect_start = start
        for n in range(n_Capacitors):
            rect = Rectangle(color=self.color,height = self.comp_height,
                             width = self.comp_width,z_index = 1,
                             fill_opacity = 0.2).move_to(rect_start,aligned_edge=LEFT)
            rect_start = rect.get_critical_point(RIGHT)
            self.add(rect)
        self.end = start + n_Capacitors*width*RIGHT
        
        numeral = Tex(numeral_dict[str(level)],color = self.color).next_to(self,UP)
        self.add(numeral)

        self.start_dot = Dot(self.start,color = self.color)
        self.end_dot = Dot(self.end,color = self.color)
        self.add(self.start_dot)
        self.add(self.end_dot)

class Caster(Component):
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

class SCaster(Component):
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

class Conduit(Component):
    def __init__(self,comp1:Component,comp2:Component,start=ORIGIN,width = 1,color = WHITE, **kwargs):
        #going to be overriding most of this honestly
        super().__init__(start,width,color,**kwargs)
        if isinstance(comp1,Dot):
            self.start = comp1.get_center()
        elif isinstance(comp1,Component):
            self.start = comp1.get_end()

        if isinstance(comp2,Dot):
            self.end = comp2.get_center()
        elif isinstance(comp2,Component):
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

class PreferredJunction(Component):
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

class Resistor(Component):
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

class ConnectorEnds(Component):
    def __init__(self,comp_list:list[Component],start=ORIGIN,width = 1,color = WHITE,buff = 1,connector_r = 0.1, **kwargs):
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

class Inductor(Component):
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

class CantripSource(Component):
    def __init__(self,end,width = 1,color = WHITE, **kwargs):
        super().__init__(end,width,color,**kwargs)
        self.end_dot = Dot(self.end,color = self.color)

        up_source = self.end+self.comp_width*LEFT+UP*self.comp_height/2
        down_source = self.end+self.comp_width*LEFT+DOWN*self.comp_height/2
        l1 = Line(up_source,self.end_dot,color = self.color)
        l2 = Line(down_source,self.end_dot,color = self.color)
        self.add(self.end_dot,l1,l2)

class CantripExhaust(Component):
    def __init__(self,start,width = 1,color = WHITE, **kwargs):
        super().__init__(start,width,color,**kwargs)
        self.start_dot = Dot(self.start,color = self.color)

        up_source = self.start+self.comp_width*RIGHT+UP*self.comp_height/2
        down_source = self.start+self.comp_width*RIGHT+DOWN*self.comp_height/2
        l1 = Line(up_source,self.start_dot,color = self.color)
        l2 = Line(down_source,self.start_dot,color = self.color)
        self.add(self.start_dot,l1,l2)

#source of logic_gate shapes: https://github.com/danielctwu/Manim-animation/blob/main/LogicGates.py
class AND(Component):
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

class NOT(Component):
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

class ANDe(Component):
    def __init__(self,start,width = 2,color = WHITE, **kwargs):
        super().__init__(start,width,color,**kwargs)
        self.comp_height = (1/golden_ratio)*self.comp_width
        self.input_A = Dot(self.start+UP*self.comp_height,color = self.color)
        self.input_B = Dot(self.start,color = self.color)
        self.end_dot = Dot(self.start + self.comp_width*RIGHT)
        scc_c = SCaster(self.start + RIGHT*self.comp_width/2,color = self.color,width = self.comp_width/3)
        cb = Conduit(self.input_B,scc_c,color = self.color)
        co = Conduit(scc_c,self.end_dot,color = self.color)
        scc_c_top_input = Dot(scc_c.get_critical_point(UP))
        ca1 = Line(self.input_A,(scc_c_top_input.get_center()[0],self.input_A.get_center()[1],0),color = self.color)
        ca2 = Line(ca1.get_critical_point(RIGHT),scc_c_top_input,color = self.color)
        ca_a_input = Dot(ca2.get_critical_point(DOWN),color = self.color)
        
        #exhaust = CantripExhaust(scc_c.get_critical_point(DOWN),width = self.comp_width/4).rotate(-PI/2)
        self.add(self.input_A,self.input_B,scc_c,cb,ca1,ca2,co,
                 ca_a_input,self.end_dot)

class NOTe(Component):
    def __init__(self,start,width = 2,color = WHITE, **kwargs):
        super().__init__(start,width,color,**kwargs)
        

        input_can_f = 0.3
        pj_f = 0.4
        cast_f = 0.3
        output_can_f = 0.3
        output_wire_f = 0.1
        self.input_A = Dot(self.start,color = self.color)
        
        cantrip_in = CantripSource(self.input_A.get_center()+self.comp_height*DOWN/3-input_can_f*self.comp_width,
                                    width = input_can_f*self.comp_width,
                                    color = self.color)
        pj = PreferredJunction(cantrip_in.end_dot.get_center(),width = pj_f*self.comp_width,color = self.color,
                                output_B_f=1.0)

        cast = SCaster(pj.output_A.get_center(),width=self.comp_width*cast_f,
                                  color = self.color)
        c_a_to_cast_1 = Line(self.input_A,
                             (cast.get_critical_point(UP)[0],self.input_A.get_center()[1],0))
        c_a_to_cast_2 = Line((cast.get_critical_point(UP)[0],self.input_A.get_center()[1],0),
                             cast.get_critical_point(UP))
        c_a_to_cast = VGroup(c_a_to_cast_1,c_a_to_cast_2)

        cantrip_out = CantripExhaust(cast.get_end()+output_wire_f*self.comp_width*RIGHT,
                                      width = output_can_f*self.comp_width,
                                      color = self.color)
        self.end_dot = Dot(((cast.get_end()+output_wire_f*self.comp_width*RIGHT)[0],
                           pj.output_B.get_center()[1],0),
                           color = self.color)
        c_out_line = Line(cast.get_end(),cantrip_out.get_start(),color = self.color)
        out_line = Line(pj.output_B,self.end_dot)
        #
        self.add(self.input_A,cantrip_in,pj,cantrip_out,cast,c_a_to_cast,self.end_dot,out_line,c_out_line)

class Button(Component):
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

class Switch(Component):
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

class Detector(Component):
    def __init__(self,start,width = 1,color = WHITE, label = "Detector",buff = 0.5,**kwargs):
        super().__init__(start,width,color,**kwargs)
        self.start_dot = Dot(self.start,color = self.color)
        self.end_dot = Dot(self.start,color = self.color)
        detector_circle = Circle(radius = width,color = self.color).move_to(self.start_dot,aligned_edge=LEFT)
        self.end_dot.move_to(detector_circle.get_critical_point(RIGHT))
        label_tex = Tex(label).next_to(detector_circle,UP)
        self.add(detector_circle,self.end_dot,label_tex)